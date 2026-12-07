"""Exercise the GitHub direct runner with a local ZIP fixture, no network."""
import io
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from run import extract_package


class GitHubRunnerTests(unittest.TestCase):
    def setUp(self):
        self.source_root = Path(__file__).resolve().parents[1]

    def archive(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as package:
            for path in (self.source_root / "ddagent").rglob("*"):
                if path.is_file() and path.suffix in (".py", ".md", ".json"):
                    relative = path.relative_to(self.source_root).as_posix()
                    package.write(path, "DD-AGENT-main/" + relative)
        return buffer.getvalue()

    def test_runner_initializes_named_project_without_install(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_zip = root / "source.zip"
            source_zip.write_bytes(self.archive())
            project = root / "CustomerPortal"
            python_code = (
                "import sys; from pathlib import Path; import run; "
                "raise SystemExit(run.main(['init',sys.argv[2],'--ai','cursor'],"
                "archive_bytes=Path(sys.argv[1]).read_bytes()))"
            )
            test = subprocess.run(
                [sys.executable, "-c", python_code, str(source_zip), str(project)],
                cwd=self.source_root, capture_output=True, text=True, check=False,
            )
            self.assertEqual(test.returncode, 0, test.stdout + test.stderr)
            self.assertTrue((project / "docs/dd/model.json").is_file())
            self.assertTrue((project / "docs/dd/06-design.md").is_file())
            self.assertTrue((project / "docs/dd/07-implementation-plan.md").is_file())
            self.assertTrue((project / ".cursor/skills/dd/SKILL.md").is_file())
            self.assertTrue((project / ".cursor/skills/dd/flow/verify.md").is_file())
            self.assertTrue((project / ".cursor/skills/dd/methods/edd/method.json").is_file())
            self.assertTrue((project / ".cursor/skills/dd/methods/des/method.json").is_file())
            self.assertFalse((project / "ddagent").exists())

    def test_malicious_zip_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            buffer = io.BytesIO()
            with zipfile.ZipFile(buffer, "w") as package:
                package.writestr("DD-AGENT-main/ddagent/../evil.py", "malicious")
            with self.assertRaises(ValueError):
                extract_package(buffer.getvalue(), Path(directory))
            self.assertFalse((Path(directory) / "evil.py").exists())

    def test_invalid_or_missing_package_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(zipfile.BadZipFile):
                extract_package(b"invalid zip", Path(directory))
            buffer = io.BytesIO()
            with zipfile.ZipFile(buffer, "w") as package:
                package.writestr("README.md", "no package")
            with self.assertRaises(ValueError):
                extract_package(buffer.getvalue(), Path(directory))


if __name__ == "__main__":
    unittest.main()
