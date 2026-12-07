"""Managed-file upgrades protect project work and function without POSIX dependencies."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ddagent.bootstrap import PACKAGE_TEMPLATES, SKILLS, SKILL_FILES, initialize
from ddagent.cli import main
from ddagent.updater import STATE_PATH, update_project


class UpgradeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.project = Path(self.temp.name) / "MyProject"
        self.project.mkdir()
        initialize(self.project, [], ai="all")

    def tearDown(self):
        self.temp.cleanup()

    def test_init_tracks_only_unmodified_managed_files(self):
        state = json.loads((self.project / STATE_PATH).read_text(encoding="utf-8"))
        self.assertEqual(state["version"], "0.9.0")
        self.assertIn("docs/dd/index.md", state["files"])
        self.assertIn(SKILLS[0], state["files"])
        self.assertNotIn("docs/dd/model.json", state["files"])
        self.assertNotIn("README.md", state["files"])
        self.assertIn("AGENTS.md", state["blocks"])

    def test_agent_instruction_requires_humanizer_only_for_human_docs(self):
        agents = (self.project / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("korean-humanizer/instruction.md", agents)
        self.assertIn("Do not run prose rewriting on agent instructions", agents)
        self.assertIn("agent-to-agent prompts", agents)
        self.assertIn("natural Korean", agents)

    def test_dry_run_does_not_write_anything(self):
        file = self.project / SKILLS[0]
        before = file.read_bytes()
        state_before = (self.project / STATE_PATH).read_bytes()
        from ddagent.updater import _managed_templates
        updated = _managed_templates()
        updated[SKILLS[0]] += "\n# NEW\n"
        with patch("ddagent.updater._managed_templates", return_value=updated):
            result = update_project(self.project, dry_run=True)
        self.assertEqual(result["updated"], 1)
        self.assertEqual(file.read_bytes(), before)
        self.assertEqual((self.project / STATE_PATH).read_bytes(), state_before)

    def test_managed_file_changes_but_user_files_preserved(self):
        edited = self.project / SKILLS[1]
        edited.write_text("Human customized skill", encoding="utf-8")
        model = self.project / "docs/dd/model.json"
        model.write_text('{"schema_version": 1, "records": [{"id":"GOAL-001"}]}', encoding="utf-8")
        doc = self.project / "docs/dd/01-behavior.md"
        doc.write_text("Human BDD specification", encoding="utf-8")
        from ddagent.updater import _managed_templates
        updated = {name: content + "\n# vNext\n" for name, content in _managed_templates().items()}
        with patch("ddagent.updater._managed_templates", return_value=updated):
            result = update_project(self.project)
        self.assertGreater(result["updated"], 0)
        self.assertEqual(result["conflicts"], 2)
        self.assertEqual(edited.read_text(encoding="utf-8"), "Human customized skill")
        self.assertEqual(doc.read_text(encoding="utf-8"), "Human BDD specification")
        self.assertIn("GOAL-001", model.read_text(encoding="utf-8"))
        self.assertTrue((self.project / SKILLS[0]).read_text(encoding="utf-8").endswith("# vNext\n"))
        self.assertEqual(main(["update", "--project", str(self.project)]), 1)

    def test_existing_051_install_without_state_can_upgrade_skills(self):
        legacy = PACKAGE_TEMPLATES.joinpath("SKILL-v0.5.1.md").read_text(encoding="utf-8")
        for path in SKILLS:
            (self.project / path).write_text(legacy, encoding="utf-8")
        (self.project / STATE_PATH).unlink()
        result = update_project(self.project)
        self.assertEqual(result["updated"], 3)
        self.assertEqual(result["conflicts"], 0)
        for path in SKILLS:
            self.assertIn("name: dd", (self.project / path).read_text(encoding="utf-8"))
        self.assertTrue((self.project / STATE_PATH).is_file())
        self.assertEqual(update_project(self.project)["updated"], 0)

    def test_unknown_legacy_content_is_not_overwritten(self):
        (self.project / STATE_PATH).unlink()
        changed = self.project / SKILLS[0]
        changed.write_text("customized", encoding="utf-8")
        result = update_project(self.project)
        self.assertEqual(result["conflicts"], 1)
        self.assertEqual(changed.read_text(encoding="utf-8"), "customized")

    def test_missing_managed_file_is_not_recreated(self):
        missing = self.project / SKILLS[2]
        missing.unlink()
        result = update_project(self.project)
        self.assertEqual(result["conflicts"], 0)
        self.assertFalse(missing.exists())
        self.assertTrue(any(x.action == "ABSENT" and x.path == SKILLS[2] for x in result["items"]))

    def test_update_does_not_modify_existing_agents_preamble(self):
        path = self.project / "AGENTS.md"
        path.write_text("# Existing team rules\nKEEP ME\n\n" + path.read_text(encoding="utf-8"), encoding="utf-8")
        self.assertEqual(update_project(self.project)["conflicts"], 0)
        self.assertIn("KEEP ME", path.read_text(encoding="utf-8"))

    def test_invalid_state_is_rejected_without_changes(self):
        (self.project / STATE_PATH).write_text("{}", encoding="utf-8")
        before = (self.project / SKILLS[0]).read_bytes()
        with self.assertRaises(ValueError):
            update_project(self.project)
        self.assertEqual((self.project / SKILLS[0]).read_bytes(), before)

    def test_dry_run_and_invalid_project_cli(self):
        self.assertEqual(main(["update", "--project", str(self.project), "--dry-run"]), 0)
        self.assertEqual(main(["update", "--project", str(self.project), "--here"]), 2)
        self.assertEqual(main(["update", "--project", str(self.project / "missing")]), 2)

    def test_migrate_062_skill_to_short_name_and_install_references(self):
        import hashlib
        old_skill = PACKAGE_TEMPLATES.joinpath("SKILL-v0.6.2.md").read_text(encoding="utf-8")
        state = json.loads((self.project / STATE_PATH).read_text(encoding="utf-8"))
        state["version"] = "0.6.2"
        model_path = self.project / "docs/dd/model.json"
        model_before = model_path.read_bytes()
        for fresh in SKILLS:
            previous = fresh.replace("/dd/SKILL.md", "/dd-business-discovery/SKILL.md")
            previous_path = self.project / previous
            previous_path.parent.mkdir(parents=True, exist_ok=True)
            previous_path.write_text(old_skill, encoding="utf-8")
            (self.project / fresh).unlink()
            state["files"].pop(fresh, None)
            state["files"][previous] = hashlib.sha256(old_skill.encode("utf-8")).hexdigest()
            for child in SKILL_FILES:
                ref = (self.project / fresh).parent / child
                ref.unlink()
                state["files"].pop(ref.relative_to(self.project).as_posix(), None)
        (self.project / STATE_PATH).write_text(json.dumps(state), encoding="utf-8")
        original_state = (self.project / STATE_PATH).read_bytes()
        dry = update_project(self.project, dry_run=True)
        self.assertGreater(dry["updated"], 0)
        self.assertEqual((self.project / STATE_PATH).read_bytes(), original_state)
        self.assertTrue((self.project / SKILLS[0].replace("/dd/SKILL.md", "/dd-business-discovery/SKILL.md")).is_file())
        changed = update_project(self.project)
        self.assertEqual(changed["conflicts"], 0)
        for fresh in SKILLS:
            self.assertTrue((self.project / fresh).exists())
            self.assertFalse((self.project / fresh.replace("/dd/SKILL.md", "/dd-business-discovery/SKILL.md")).exists())
            for child in SKILL_FILES:
                ref = (self.project / fresh).parent / child
                self.assertTrue(ref.is_file())
        self.assertEqual(model_path.read_bytes(), model_before)
        self.assertEqual(update_project(self.project)["updated"], 0)

    def test_modified_legacy_skill_is_not_deleted_or_claimed(self):
        state = json.loads((self.project / STATE_PATH).read_text(encoding="utf-8"))
        state["version"] = "0.6.2"
        fresh = SKILLS[0]
        former = fresh.replace("/dd/SKILL.md", "/dd-business-discovery/SKILL.md")
        old_file = self.project / former
        old_file.parent.mkdir(parents=True, exist_ok=True)
        old_file.write_text("USER-EDITED-SKILL", encoding="utf-8")
        (self.project / fresh).unlink()
        state["files"].pop(fresh, None)
        (self.project / STATE_PATH).write_text(json.dumps(state), encoding="utf-8")
        result = update_project(self.project)
        self.assertGreaterEqual(result["conflicts"], 1)
        self.assertTrue(old_file.is_file())
        self.assertEqual(old_file.read_text(encoding="utf-8"), "USER-EDITED-SKILL")
        self.assertFalse((self.project / fresh).exists())

    def test_upgrade_adds_flow_and_preserves_old_user_notes(self):
        state_path = self.project / STATE_PATH
        state = json.loads(state_path.read_text(encoding="utf-8"))
        state["version"] = "0.7.1"
        for name in SKILLS:
            directory = (self.project / name).parent
            for child in ("flow/route.md", "flow/implement.md", "flow/verify.md", "flow/record.md", "methods/method.schema.json", *[f"methods/{method}/{file}" for method in ("bdd", "sdd", "ddd", "tdd", "edd") for file in ("method.json", "procedure.md")]):
                path = directory / child
                path.unlink()
                state["files"].pop(path.relative_to(self.project).as_posix(), None)
        old = (self.project / SKILLS[0]).parent / "references/next.md"
        old.parent.mkdir(parents=True, exist_ok=True)
        old.write_text("user notes", encoding="utf-8")
        state_path.write_text(json.dumps(state), encoding="utf-8")
        before = state_path.read_bytes()
        preview = update_project(self.project, dry_run=True)
        self.assertTrue(any(x.action == "INSTALL" and x.path.endswith("/flow/route.md") for x in preview["items"]))
        self.assertEqual(state_path.read_bytes(), before)
        self.assertFalse((self.project / SKILLS[0]).parent.joinpath("flow/route.md").exists())
        self.assertEqual(update_project(self.project)["conflicts"], 0)
        self.assertEqual(old.read_text(encoding="utf-8"), "user notes")
        for name in SKILLS:
            for child in SKILL_FILES:
                self.assertTrue(((self.project / name).parent / child).is_file())
        self.assertEqual(update_project(self.project)["updated"], 0)

    def test_symlink_target_never_followed(self):
        external = self.project.parent / "external.md"
        external.write_text("important data", encoding="utf-8")
        path = self.project / SKILLS[0]
        path.unlink()
        try:
            path.symlink_to(external)
        except (OSError, NotImplementedError):
            self.skipTest("symlink permission unavailable")
        with self.assertRaises(ValueError):
            update_project(self.project)
        self.assertEqual(external.read_text(encoding="utf-8"), "important data")


if __name__ == "__main__":
    unittest.main()
