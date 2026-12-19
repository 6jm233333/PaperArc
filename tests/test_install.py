import subprocess
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts" / "install.py"
NAMES = sorted(["paperarc", "paperarc-discovery", "paperarc-argument", "paperarc-proof",
                "paperarc-evidence", "paperarc-narrative", "paperarc-visuals",
                "paperarc-typeset", "paperarc-submit"])

class InstallTests(unittest.TestCase):
    def run_installer(self, *args, check=True):
        return subprocess.run([sys.executable, str(INSTALL), *map(str, args)],
                              capture_output=True, text=True, check=check)

    def test_list(self):
        self.assertEqual(self.run_installer("--list").stdout.splitlines(), NAMES)

    def test_complete(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "skills"
            self.run_installer("--dest", dest)
            self.assertEqual(sorted(p.name for p in dest.iterdir()), NAMES)
            for n in NAMES:
                for src in (ROOT / "skills" / n).rglob("*"):
                    if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                        self.assertEqual(src.read_bytes(), (dest / n / src.relative_to(ROOT / "skills" / n)).read_bytes())
            original = (dest / "paperarc" / "SKILL.md").read_bytes()
            self.assertNotEqual(self.run_installer("--dest", dest, check=False).returncode, 0)
            self.assertEqual(original, (dest / "paperarc" / "SKILL.md").read_bytes())

    def test_single_skill(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "skills"
            self.run_installer("--dest", dest, "--only", "paperarc-proof")
            self.assertEqual([p.name for p in dest.iterdir()], ["paperarc-proof"])

    def test_coordinator_requires_all(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "skills"
            result = self.run_installer("--dest", dest, "--only", "paperarc", check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(dest.exists())

    def test_incomplete_repository_fails_before_copy(self):
        with tempfile.TemporaryDirectory() as t:
            package = Path(t) / "source"
            (package / "scripts").mkdir(parents=True)
            shutil.copyfile(INSTALL, package / "scripts" / "install.py")
            shutil.copytree(ROOT / "skills", package / "skills")
            shutil.rmtree(package / "skills" / "paperarc-proof")
            dest = Path(t) / "installation"
            result = subprocess.run([sys.executable, str(package / "scripts" / "install.py"),
                                     "--dest", str(dest)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("paperarc-proof", result.stderr)
            self.assertFalse(dest.exists())

    def test_validator_rejects_partial_collection(self):
        with tempfile.TemporaryDirectory() as t:
            package = Path(t) / "source"
            (package / "scripts").mkdir(parents=True)
            shutil.copyfile(ROOT / "scripts" / "validate.py", package / "scripts" / "validate.py")
            shutil.copytree(ROOT / "skills", package / "skills")
            shutil.rmtree(package / "skills" / "paperarc-proof")
            result = subprocess.run([sys.executable, str(package / "scripts" / "validate.py")],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("paperarc-proof", result.stderr)

if __name__ == "__main__":
    unittest.main()
