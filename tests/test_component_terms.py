"""Verify isolated acceptance persistence, real screen actions and packaged inclusion."""

import json
import os
from pathlib import Path
import re
import runpy
import shutil
from tempfile import TemporaryDirectory
import tkinter as tk
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from audioscribe import component_terms as terms
from audioscribe import component_terms_ui as ui

ROOT = Path(__file__).resolve().parents[1]


class AcceptanceSandbox(unittest.TestCase):
    """Keep real preferences and acceptance completely outside all automated checks."""

    def setUp(self):
        """Redirect LOCALAPPDATA before constructing paths or writing records."""
        temporary = TemporaryDirectory(prefix="AudioScribe terms ")
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        environment = patch.dict(os.environ, {"LOCALAPPDATA": str(self.folder)})
        environment.start()
        self.addCleanup(environment.stop)
        self.digest = terms.agreement_digest(terms.agreement_bytes())


class AcceptanceTests(AcceptanceSandbox):
    """Check acceptance records without ever loading or modifying real preferences."""

    def test_acceptance_persists_separately_without_preferences(self):
        """A subsequent read recognizes only the current digest; preferences stay untouched."""
        preferences = terms.acceptance_path().with_name("settings.json")
        preferences.parent.mkdir(parents=True)
        preferences.write_bytes(b'private preference sentinel')
        self.assertFalse(terms.has_accepted(self.digest))
        terms.save_acceptance(self.digest)
        self.assertTrue(terms.has_accepted(self.digest))
        self.assertEqual(json.loads(terms.acceptance_path().read_bytes()), {"agreement_sha256": self.digest})
        self.assertEqual(preferences.read_bytes(), b'private preference sentinel')

    def test_changed_agreement_requires_new_consent(self):
        """Any change to the canonical bytes invalidates the saved digest."""
        terms.save_acceptance(self.digest)
        changed = terms.agreement_digest(terms.agreement_bytes() + b"changed")
        self.assertFalse(terms.has_accepted(changed))

    def test_invalid_records_are_not_repaired_by_loading(self):
        """Malformed JSON, wrong shapes/types and outdated digests remain unaccepted."""
        path = terms.acceptance_path()
        path.parent.mkdir(parents=True)
        for value in [b'{', b'null', b'[]', b'"yes"', b'{}', b'\xff',
                      b'{"agreement_sha256":true}', b'{"agreement_sha256":"old"}']:
            with self.subTest(value=value):
                path.write_bytes(value)
                self.assertFalse(terms.has_accepted(self.digest))
                self.assertEqual(path.read_bytes(), value)

    def test_unreadable_acceptance_requires_screen(self):
        """Permission errors are not interpreted as prior agreement."""
        with patch.object(Path, "read_text", side_effect=PermissionError("denied")):
            self.assertFalse(terms.has_accepted(self.digest))

    def test_atomic_failure_preserves_previous_record(self):
        """A failed replace raises and preserves the previous digest without temporary debris."""
        terms.save_acceptance(self.digest)
        before = terms.acceptance_path().read_bytes()
        with patch.object(terms.os, "replace", side_effect=PermissionError("denied")):
            with self.assertRaises(OSError):
                terms.save_acceptance("a" * 64)
        self.assertEqual(terms.acceptance_path().read_bytes(), before)
        self.assertEqual(list(terms.acceptance_path().parent.glob(".component-terms-*")), [])

    def test_flush_failure_is_reported_without_acceptance(self):
        """A failed durable write cannot record acceptance."""
        with patch.object(terms.os, "fsync", side_effect=OSError("disk error")):
            with self.assertRaises(OSError):
                terms.save_acceptance(self.digest)
        self.assertFalse(terms.has_accepted(self.digest))

    def test_invalid_digest_cannot_be_saved(self):
        """Reject malformed caller input before touching disk."""
        with self.assertRaises(ValueError):
            terms.save_acceptance("yes")
        self.assertFalse(terms.acceptance_path().exists())

    def test_resources_are_module_relative(self):
        """Source/frozen resources resolve independently of the process working directory."""
        with patch.object(terms, "__file__", str(self.folder / "bundle/audioscribe/component_terms.py")):
            self.assertEqual(terms.resource_directory(), self.folder / "bundle/audioscribe/resources")


class AgreementScreenTests(AcceptanceSandbox):
    """Exercise real widgets and their registered commands with hidden temporary dialogs."""

    def setUp(self):
        """Create Tk without mapping the application or using real preferences."""
        super().setUp()
        self.root = tk.Tk()
        self.root.withdraw()
        self.addCleanup(self.root.destroy)
        original = tk.Toplevel

        def hidden(*args, **kwargs):
            """Retain actual Tk callback wiring while hiding automated dialogs."""
            window = original(*args, **kwargs)
            window.withdraw()
            return window

        toplevel = patch.object(ui.tk, "Toplevel", side_effect=hidden)
        toplevel.start()
        self.addCleanup(toplevel.stop)

    def screen(self):
        """Construct the actual gate without constructing the main application."""
        return ui.AgreementWindow(self.root, terms.agreement_bytes())

    def test_agree_action_saves_and_closes(self):
        """The real agree button records consent only after a successful save."""
        screen = self.screen()
        self.assertEqual(screen.text.get("1.0", "end-1c"), terms.agreement_bytes().decode("utf-8"))
        self.assertEqual(screen.text.cget("state"), "disabled")
        self.assertEqual(screen.text._text_context_menu.actions, ("Copy", "Select all"))
        screen.agree_button.invoke()
        self.assertTrue(screen.accepted)
        self.assertTrue(terms.has_accepted(self.digest))
        self.assertFalse(screen.window.winfo_exists())

    def test_exit_close_and_escape_do_not_accept(self):
        """Exercise the real button, WM callback and Escape binding, not a fake helper."""
        for action in ("button", "close", "escape"):
            screen = self.screen()
            if action == "button":
                screen.exit_button.invoke()
            elif action == "close":
                screen.window.tk.call(screen.window.protocol("WM_DELETE_WINDOW"))
            else:
                callback = re.search(r"\[([^\s]+)", screen.window.bind("<Escape>")).group(1)
                screen.window.tk.call(callback)
            self.assertFalse(screen.accepted)
            self.assertFalse(terms.acceptance_path().exists())

    def test_reading_original_notices_never_accepts(self):
        """The actual notice button opens local text and no record is created."""
        screen = self.screen()
        screen.notices_button.invoke()
        reader = screen.window._original_notices
        self.assertIn("original third-party notices", reader.text.get("1.0", "end").lower())
        self.assertFalse(screen.accepted)
        self.assertFalse(terms.acceptance_path().exists())

    def test_every_notice_selection_displays_the_complete_local_document(self):
        """Readable choices load full original text offline without changing prior acceptance."""
        terms.save_acceptance(self.digest)
        before = terms.acceptance_path().read_bytes()
        reader = ui.open_original_notices(self.root)
        self.assertEqual(reader.window.title(), "Third-party licences")
        self.assertEqual(reader.introduction.cget("text"), ui.NOTICES_INTRODUCTION)
        self.assertEqual(reader.text._text_context_menu.actions, ("Copy", "Select all"))
        self.assertFalse(hasattr(reader.chooser, "_text_context_menu"))
        labels = reader.chooser.cget("values")
        self.assertEqual(len(labels), len(reader.files))
        self.assertEqual(len(labels), len(set(labels)))
        self.assertIn("Python 3.14.5 - Original Windows Microsoft runtime notice", labels)
        for index, path in enumerate(reader.files):
            with self.subTest(document=path.name):
                self.assertNotEqual(labels[index], path.relative_to(terms.resource_directory() / "notices").as_posix())
                reader.chooser.current(index)
                reader.chooser.event_generate("<<ComboboxSelected>>")
                self.root.update()
                self.assertEqual(reader.text.get("1.0", "end-1c"), path.read_bytes().decode("utf-8"))
                self.assertEqual(reader.text.cget("state"), "disabled")
        self.assertEqual(terms.acceptance_path().read_bytes(), before)

    def test_refined_explanation_keeps_the_adopted_text_unchanged(self):
        """Only surrounding UI wording changes; no consent migration or agreement edits occur."""
        before = terms.agreement_bytes()
        screen = self.screen()
        self.assertEqual(screen.attribution.cget("text"), (
            "These terms were prepared for AudioScribe and apply only to the "
            "included Microsoft components. They are not an agreement issued by Microsoft."))
        self.assertEqual(screen.notices_button.cget("text"), "Third-party licences")
        self.assertEqual(screen.text.get("1.0", "end-1c"), before.decode("utf-8"))
        self.assertIn("US $5", screen.text.get("1.0", "end-1c"))
        self.assertEqual(terms.agreement_bytes(), before)
        self.assertFalse(terms.acceptance_path().exists())

    def test_save_failure_keeps_gate_open_with_notice(self):
        """Failed persistence cannot permit startup or claim that agreement was saved."""
        screen = self.screen()
        with patch.object(terms, "save_acceptance", side_effect=OSError("denied")):
            screen.agree_button.invoke()
        self.assertFalse(screen.accepted)
        self.assertTrue(screen.window.winfo_exists())
        self.assertIn("not saved", screen.message.cget("text"))
        self.assertFalse(terms.acceptance_path().exists())


class PackagedStartupTests(unittest.TestCase):
    """Verify the gate sits before application creation only in frozen Windows startup."""

    def test_source_entry_stays_unchanged(self):
        """Source GUI delegates directly without Tk gate creation or acceptance reads."""
        with patch.object(ui.sys, "frozen", False, create=True), patch.object(ui.gui, "main") as source, \
                patch.object(ui.tk, "Tk") as root, patch.object(terms, "has_accepted") as accepted:
            ui.main()
        source.assert_called_once_with()
        root.assert_not_called()
        accepted.assert_not_called()

    def test_missing_packaged_agreement_cannot_start_main_window(self):
        """An incomplete package offers only an exit, never implicit agreement."""
        with patch.object(ui.sys, "frozen", True, create=True), patch.object(ui.sys, "platform", "win32"), \
                patch.object(ui.gui, "register_private_fonts"), patch.object(ui.tk, "Tk"), \
                patch.object(terms, "agreement_bytes", side_effect=FileNotFoundError()), \
                patch.object(ui, "configure_window"), patch.object(ui.ttk, "Label"), \
                patch.object(ui.ttk, "Button"), patch.object(ui.gui, "AudioScribeWindow") as application:
            ui.main()
        application.assert_not_called()

    def test_packaged_decline_stops_before_application(self):
        """The normal application is constructed only for saved or newly saved consent."""
        for saved, clicked in [(False, False), (False, True), (True, False)]:
            with self.subTest(saved=saved, clicked=clicked), \
                    patch.object(ui.sys, "frozen", True, create=True), patch.object(ui.sys, "platform", "win32"), \
                    patch.object(ui.gui, "register_private_fonts"), patch.object(ui.tk, "Tk") as root, \
                    patch.object(ui, "AgreementWindow", return_value=SimpleNamespace(accepted=clicked, window=Mock())) as gate, \
                    patch.object(terms, "has_accepted", return_value=saved), \
                    patch.object(ui.gui, "AudioScribeWindow") as application:
                ui.main()
                self.assertEqual(application.call_count, int(saved or clicked))
                self.assertEqual(gate.call_count, int(not saved))
                if not (saved or clicked):
                    root.return_value.mainloop.assert_not_called()
                else:
                    self.assertEqual(root.return_value.bind_all.call_args.args[0], "<F1>")

    def test_spec_includes_canonical_terms_and_originals_without_acceptance(self):
        """Inspect the actual candidate spec using inert PyInstaller constructors."""
        with TemporaryDirectory(dir=ROOT / "packaging/vendor") as folder:
            analysis = SimpleNamespace(pure=[], scripts=[], binaries=[], datas=[])
            constructors = {n: Mock() for n in ("Analysis", "PYZ", "EXE", "COLLECT")}
            constructors["Analysis"].return_value = analysis
            with patch.dict(os.environ, {"AUDIOSCRIBE_CANDIDATE_WORKSPACE": folder}):
                runpy.run_path(str(ROOT / "packaging/AudioScribe-app-only.spec"),
                              init_globals={"SPECPATH": str(ROOT / "packaging"), **constructors})
            datas = constructors["Analysis"].call_args.kwargs["datas"]
            for suffix in ("component-terms", "notices"):
                self.assertIn((str(ROOT / "audioscribe/resources" / suffix), "audioscribe/resources/" + suffix), datas)
            files = list((ROOT / "audioscribe/resources").rglob("*"))
            self.assertFalse(any(p.name in ("component-terms.json", "settings.json") for p in files))
            for item in json.loads((ROOT / "audioscribe/resources/notices/provenance.json").read_bytes())["original_documents"]:
                path = ROOT / "audioscribe/resources/notices" / item["path"]
                self.assertEqual(terms.agreement_digest(path.read_bytes()), item["sha256"])

    def test_build_checks_reject_missing_notices_and_changed_agreement(self):
        """Required originals, approved agreement bytes and no personal records are build inputs."""
        check = runpy.run_path(str(ROOT / "packaging/component_resources.py"))["check_resources"]
        with TemporaryDirectory() as folder:
            resources = Path(folder) / "resources"
            shutil.copytree(ROOT / "audioscribe/resources/component-terms", resources / "component-terms")
            shutil.copytree(ROOT / "audioscribe/resources/notices", resources / "notices")
            self.assertEqual(check(resources), terms.agreement_digest(terms.agreement_bytes()))
            agreement = resources / "component-terms/microsoft-components.txt"
            original = agreement.read_bytes()
            agreement.write_bytes(original + b"unreviewed")
            with self.assertRaisesRegex(ValueError, "Canonical"):
                check(resources)
            agreement.write_bytes(original)
            notice = resources / "notices/python/Windows-CRT-NOTICE-3.14.5.txt"
            notice.unlink()
            with self.assertRaisesRegex(ValueError, "notice"):
                check(resources)
