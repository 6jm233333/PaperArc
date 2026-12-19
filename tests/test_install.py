import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts" / "install.py"
NAMES = sorted(p.name for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())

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

if __name__ == "__main__":
    unittest.main()
