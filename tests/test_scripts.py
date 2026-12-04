import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class ScriptTests(unittest.TestCase):
    def run_script(self, script, *args):
        return subprocess.run(
            [PYTHON, str(ROOT / "scripts" / script), *map(str, args)],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )

    def test_install_verify_and_uninstall(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "skills"
            installed = target / "paseo-rapid-agent-team"
            result = self.run_script("install.py", "--source", ROOT, "--target", target)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((installed / "SKILL.md").is_file())
            self.assertTrue((installed / ".paseo-rapid-agent-team.manifest.json").is_file())
            result = self.run_script("verify.py", "--target", target)
            self.assertEqual(result.returncode, 0, result.stderr)
            result = self.run_script("uninstall.py", "--target", target)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(installed.exists())

    def test_install_requires_force_for_existing_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "skills"
            first = self.run_script("install.py", "--source", ROOT, "--target", target)
            self.assertEqual(first.returncode, 0, first.stderr)
            second = self.run_script("install.py", "--source", ROOT, "--target", target)
            self.assertEqual(second.returncode, 2)
            forced = self.run_script("install.py", "--source", ROOT, "--target", target, "--force")
            self.assertEqual(forced.returncode, 0, forced.stderr)
            self.assertTrue(list(target.glob("paseo-rapid-agent-team.backup-*")))

    def test_uninstall_refuses_directory_without_manifest(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "skills"
            skill_dir = target / "paseo-rapid-agent-team"
            skill_dir.mkdir(parents=True)
            (skill_dir / "user-file.txt").write_text("keep")
            result = self.run_script("uninstall.py", "--target", target)
            self.assertEqual(result.returncode, 2)
            self.assertTrue((skill_dir / "user-file.txt").exists())

    def test_source_verify_does_not_require_manifest(self):
        result = self.run_script("verify.py", "--source", ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_manifest_has_only_allowlisted_files(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "skills"
            result = self.run_script("install.py", "--source", ROOT, "--target", target)
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((target / "paseo-rapid-agent-team" / ".paseo-rapid-agent-team.manifest.json").read_text())
            self.assertEqual(set(manifest["files"]), {"SKILL.md", "team.config.json", "README.md", "docs/ARCHITECTURE.md", "docs/INSTALL.md"})


if __name__ == "__main__":
    unittest.main()
