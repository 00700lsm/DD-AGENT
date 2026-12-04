import tempfile
import unittest
from pathlib import Path

from ddagent.bootstrap import initialize, read_manifest, verify
from ddagent.cli import main


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.project = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_setup_and_evidence_links(self):
        req = self.project / "requirements.md"
        req.write_text("# 업무 정의\n담당자가 사업을 등록한다.\n", encoding="utf-8")
        result = initialize(self.project, [req])
        self.assertEqual(result["source_count"], 1)
        self.assertEqual(read_manifest(self.project)["sources"][0]["id"], "SRC-001")
        self.assertTrue((self.project / "docs/dd/00-business-context.md").exists())
        self.assertTrue((self.project / "docs/dd/01-behavior.md").exists())
        self.assertTrue((self.project / ".agents/skills/dd-business-discovery/SKILL.md").exists())
        self.assertTrue((self.project / ".claude/skills/dd-business-discovery/SKILL.md").exists())
        self.assertEqual(verify(self.project), [])

    def test_idempotent_and_preserves_human_edits(self):
        req = self.project / "requirements.txt"
        req.write_text("사용자 시나리오\n", encoding="utf-8")
        initialize(self.project, [req])
        doc = self.project / "docs/dd/00-business-context.md"
        doc.write_text("사람이 수정한 업무 정의", encoding="utf-8")
        initialize(self.project, [req])
        self.assertEqual(doc.read_text(encoding="utf-8"), "사람이 수정한 업무 정의")
        self.assertEqual(len(read_manifest(self.project)["sources"]), 1)
        self.assertEqual(verify(self.project), [])

    def test_detects_snapshot_tampering(self):
        req = self.project / "requirements.md"
        req.write_text("업무", encoding="utf-8")
        initialize(self.project, [req])
        (self.project / ".dd-agent/sources/SRC-001.txt").write_text("변조", encoding="utf-8")
        self.assertTrue(any("변경" in err for err in verify(self.project)))

    def test_existing_agent_instructions_retained(self):
        agents = self.project / "AGENTS.md"
        agents.write_text("# Existing rules\nKEEP THIS\n", encoding="utf-8")
        initialize(self.project, [])
        self.assertIn("KEEP THIS", agents.read_text(encoding="utf-8"))
        initialize(self.project, [])
        self.assertEqual(agents.read_text(encoding="utf-8").count("<!-- dd-agent:begin -->"), 1)

    def test_unsupported_document_rejected(self):
        source = self.project / "secret.bin"
        source.write_bytes(b"\x01\x02")
        with self.assertRaises(ValueError):
            initialize(self.project, [source])

    def test_cli_first_time(self):
        self.assertEqual(main(["init", "--project", str(self.project)]), 0)
        self.assertEqual(main(["check", "--project", str(self.project)]), 0)
        self.assertEqual(main(["status", "--project", str(self.project)]), 0)


if __name__ == "__main__":
    unittest.main()
