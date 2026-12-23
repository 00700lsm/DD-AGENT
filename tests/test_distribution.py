"""Exercise the documented ZIP/source checkout entry point without installing a tool."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class DistributionTests(unittest.TestCase):
    def test_python_module_init_from_downloaded_source(self):
        source_root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as work_dir:
            target = Path(work_dir) / "CustomerPortal"
            env = {**os.environ, "PYTHONPATH": str(source_root)}
            initialize = subprocess.run(
                [sys.executable, "-m", "ddagent", "init", str(target), "--ai", "cursor"],
                cwd=source_root,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(initialize.returncode, 0, initialize.stdout + initialize.stderr)
            self.assertTrue((target / "docs/dd/model.json").is_file())
            self.assertTrue((target / ".cursor/skills/dd/SKILL.md").is_file())
            self.assertTrue((target / ".cursor/skills/dd/methods/tdd/method.json").is_file())
            self.assertTrue((target / ".cursor/skills/dd/methods/method.schema.json").is_file())
            self.assertFalse((target / ".claude/skills/dd/SKILL.md").exists())
            self.assertFalse((target / "ddagent").exists())

            result = subprocess.run(
                [sys.executable, "-m", "ddagent", "check", "--project", str(target)],
                cwd=source_root,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("PASS:", result.stdout)

    def test_cli_version_flag(self):
        source_root = Path(__file__).resolve().parents[1]
        env = {**os.environ, "PYTHONPATH": str(source_root)}
        res = subprocess.run(
            [sys.executable, "-m", "ddagent", "--version"],
            cwd=source_root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        expected = (source_root / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(res.stdout.strip(), f"dd-agent {expected}")


if __name__ == "__main__":
    unittest.main()
