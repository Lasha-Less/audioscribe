"""Exercise the candidate's exact destination filtering without building binaries."""

from pathlib import Path
import runpy
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
import os
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
POLICY = runpy.run_path(str(ROOT / "packaging/app_only_candidate.py"))


class AppOnlyCandidateTests(unittest.TestCase):
    """Keep optional logo exclusions narrow and required runtime resources intact."""

    def test_exact_eps_paths_and_pinned_ucrt_only(self):
        """Exclude all pinned names but preserve lookalikes and other directories."""
        drop = ["_tk_data/images/logo.eps", "_TK_DATA\\IMAGES\\PWRDLOGO.EPS"]
        drop += ["nested/" + name.upper() for name in POLICY["ucrt_names"]()]
        keep = ["elsewhere/logo.eps", "_tk_data/images/other.eps", "logo.eps",
                "_tk_data/images/logo.gif", "_tk_data/mkpsenc.tcl", "_tk_data/icons.tcl",
                "VCRUNTIME140.dll", "VCRUNTIME140_1.dll", "api-ms-win-core-other.dll",
                "audioscribe/resources/fonts/Inter-Regular.ttf", "licenses/app-only/python/LICENSE.txt"]
        for destination in drop:
            self.assertTrue(POLICY["excluded"](destination), destination)
        for destination in keep:
            self.assertFalse(POLICY["excluded"](destination), destination)

    def test_both_analysis_tables_audited_without_changing_input(self):
        """Run the actual shared assembly policy against mixed binary/data fixtures."""
        before = [("_tk_data/images/logo.eps", "original", "DATA"), ("vcruntime140.dll", "vc", "BINARY")]
        analysis = SimpleNamespace(binaries=list(before), datas=list(before))
        audit = POLICY["filter_analysis"](analysis)
        for field in ("binaries", "datas"):
            self.assertEqual(getattr(analysis, field), [before[1]])
            self.assertEqual(audit[field]["removed"], [before[0]])
            self.assertEqual(audit[field]["before"], before)

    def test_spec_filters_before_assembly_and_keeps_fonts_notices(self):
        """Execute the candidate spec with inert constructors, not PyInstaller."""
        with TemporaryDirectory(dir=ROOT / "packaging/vendor") as folder:
            analysis = SimpleNamespace(pure=[], scripts=[], binaries=[], datas=[
                ("_tk_data/images/pwrdLogo.eps", "source", "DATA"),
                ("_tk_data/tk.tcl", "source", "DATA")])
            constructors = {name: Mock() for name in ("Analysis", "PYZ", "EXE", "COLLECT")}
            constructors["Analysis"].return_value = analysis
            with patch.dict(os.environ, {"AUDIOSCRIBE_CANDIDATE_WORKSPACE": folder}):
                runpy.run_path(str(ROOT / "packaging/AudioScribe-app-only-candidate.spec"),
                              init_globals={"SPECPATH": str(ROOT / "packaging"), **constructors})
            self.assertEqual(len(analysis.datas), 1)
            self.assertEqual(constructors["COLLECT"].call_args.args[2], analysis.datas)
            data = constructors["Analysis"].call_args.kwargs["datas"]
            self.assertEqual(len(data), 3)
            self.assertIn("licenses/app-only", [row[1] for row in data])
            self.assertFalse(constructors["EXE"].call_args.kwargs["console"])
