"""Exercise Git checkout conversion for byte-pinned resources without touching this index."""

import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("git"), "Git is required for the checkout regression")
class CheckoutIntegrityTests(unittest.TestCase):
    """Keep original LF/CRLF bytes stable under a Windows-style Git checkout."""

    def test_autocrlf_preserves_original_resources_and_metadata(self):
        """Stage pending-style files in a private index, then check out a tree without a commit."""
        with TemporaryDirectory(prefix="AudioScribe checkout ") as temporary:
            base = Path(temporary)
            source, checkout, repository = base / "source", base / "checkout", base / "snapshot.git"
            source.mkdir()
            checkout.mkdir()
            (source / ".gitattributes").write_bytes((ROOT / ".gitattributes").read_bytes())
            fixtures = {
                "audioscribe/resources/component-terms/microsoft-components.txt": (
                    ROOT / "audioscribe/resources/component-terms/microsoft-components.txt").read_bytes(),
                "audioscribe/resources/notices/pyinstaller/COPYING-6.22.3.txt": (
                    ROOT / "audioscribe/resources/notices/pyinstaller/COPYING-6.22.3.txt").read_bytes(),
                "audioscribe/resources/notices/crlf-fixture.txt": b"inert original-byte fixture\r\n",
                "packaging/notices/app-only/lf-fixture.txt": b"inert LF fixture\n",
                "packaging/lf-fixture.json": b'{"fixture": "LF metadata"}\n',
                "packaging/application-licence.json": (ROOT / "packaging/application-licence.json").read_bytes(),
                "packaging/nested/crlf-fixture.json": b'{"fixture": "CRLF metadata"}\r\n',
            }
            for name, contents in fixtures.items():
                path = source / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(contents)
            environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}

            def git(worktree, *arguments):
                """Use only the disposable Git directory and an explicit conversion setting."""
                return subprocess.run(
                    ["git", "-c", "core.autocrlf=true", "--git-dir", str(repository),
                     "--work-tree", str(worktree), *arguments],
                    env=environment, check=True, capture_output=True, text=True,
                    encoding="utf-8", errors="replace").stdout.strip()

            subprocess.run(["git", "init", "--bare", str(repository)], env=environment,
                           check=True, capture_output=True)
            git(source, "add", "--", ".gitattributes", *fixtures)
            tree = git(source, "write-tree")
            git(checkout, "read-tree", tree)
            git(checkout, "checkout-index", "--all", "--index")
            for name, contents in fixtures.items():
                with self.subTest(path=name):
                    self.assertEqual((checkout / name).read_bytes(), contents)
            self.assertEqual(git(checkout, "diff-files", "--name-only"), "")
            self.assertEqual(git(checkout, "write-tree"), tree)


if __name__ == "__main__":
    unittest.main()
