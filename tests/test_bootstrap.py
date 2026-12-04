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
        self.assertTrue((self.project / ".agents/skills/dd/SKILL.md").exists())
        self.assertTrue((self.project / ".claude/skills/dd/SKILL.md").exists())
        self.assertIn("korean-humanizer/instruction.md", (self.project / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn("handoffs", (self.project / "AGENTS.md").read_text(encoding="utf-8"))
        skill = (self.project / ".agents/skills/dd/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Stage routing", skill)
        self.assertIn("references/start.md", skill)
        self.assertIn("references/next.md", skill)
        self.assertIn("Automatic routing (best effort)", skill)
        self.assertIn("requirements file is **optional**", skill)
        next_doc = (self.project / ".agents/skills/dd/references/next.md").read_text(encoding="utf-8")
        self.assertIn("No writes", next_doc)
        start_doc = (self.project / ".agents/skills/dd/references/start.md").read_text(encoding="utf-8")
        self.assertIn("No requirement document and no project direction?", start_doc)
        self.assertIn("A requirements file is optional", (self.project / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertIn("Write agent-to-agent instructions", skill)
        self.assertTrue((self.project / ".agents/skills/dd/references/verify.md").is_file())
        self.assertTrue((self.project / ".cursor/skills/dd/references/edd.md").is_file())
        self.assertEqual(verify(self.project), [])

    def test_skill_router_uses_one_entrypoint_and_stage_references(self):
        initialize(self.project, [])
        import re
        skill = (self.project / ".agents/skills/dd/SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill, r"(?m)^name: dd$")
        self.assertIn("argument-hint:", skill)
        self.assertNotIn("/dd business", skill)
        self.assertIn("/dd start", skill)
        for stage in ("start", "next", "bdd", "sdd", "ddd", "verify", "edd"):
            for host in (".agents", ".claude", ".cursor"):
                self.assertTrue((self.project / host / "skills" / "dd" / "references" / (stage + ".md")).is_file())
        verify_text = (self.project / ".agents/skills/dd/references/verify.md").read_text(encoding="utf-8")
        edd_text = (self.project / ".agents/skills/dd/references/edd.md").read_text(encoding="utf-8")
        self.assertIn("Does the implementation satisfy", verify_text)
        self.assertIn("development approach", edd_text)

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

    def test_named_project_created_without_harness_clone(self):
        root = self.project / "CustomerPortal"
        source = self.project / "brief.md"
        source.write_text("고객이 주문 내역을 확인한다.", encoding="utf-8")
        self.assertEqual(main(["init", str(root), "--requirements", str(source)]), 0)
        self.assertTrue((root / "README.md").is_file())
        self.assertTrue((root / "docs/dd/index.md").is_file())
        self.assertTrue((root / ".agents/skills/dd/SKILL.md").is_file())
        self.assertFalse((root / "ddagent").exists())
        self.assertIn("# CustomerPortal", (root / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(read_manifest(root)["sources"][0]["id"], "SRC-001")
        self.assertEqual(main(["check", "--project", str(root)]), 0)

    def test_here_is_idempotent_and_preserves_project(self):
        existing = self.project / "existing-app"
        existing.mkdir()
        (existing / "README.md").write_text("# Existing App\n", encoding="utf-8")
        (existing / "app.py").write_text("print('hello')\n", encoding="utf-8")
        from unittest.mock import patch
        with patch("ddagent.cli.Path.cwd", return_value=existing):
            self.assertEqual(main(["init", "--here", "--ai", "cursor"]), 0)
            self.assertEqual(main(["init", "--here", "--ai", "cursor"]), 0)
        self.assertEqual((existing / "README.md").read_text(encoding="utf-8"), "# Existing App\n")
        self.assertEqual((existing / "app.py").read_text(encoding="utf-8"), "print('hello')\n")
        self.assertTrue((existing / ".cursor/skills/dd/SKILL.md").exists())
        self.assertFalse((existing / ".claude/skills/dd/SKILL.md").exists())

    def test_invalid_location_options_and_missing_source(self):
        missing = self.project / "missing.md"
        root = self.project / "should-not-exist"
        self.assertEqual(main(["init", str(root), "--requirements", str(missing)]), 2)
        self.assertFalse(root.exists())
        self.assertEqual(main(["init", str(root), "--here"]), 2)
        self.assertFalse(root.exists())
        self.assertEqual(main(["init", str(root), "--project", str(self.project)]), 2)


if __name__ == "__main__":
    unittest.main()
