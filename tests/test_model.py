import json
import tempfile
import unittest
from pathlib import Path

from ddagent.bootstrap import initialize, verify
from ddagent.cli import main
from ddagent.model import derive_graph, focus_graph, read_model, validate_model


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name)
        initialize(self.project, [])

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_creates_empty_canonical_model_no_graph_file(self):
        model = read_model(self.project)
        self.assertEqual(model, {"schema_version": 1, "records": []})
        self.assertEqual(validate_model(model), [])
        self.assertFalse((self.project / "docs/dd/graph.json").exists())
        self.assertEqual(verify(self.project), [])

    def test_graph_is_derived_from_records_without_persistence(self):
        path = self.project / "docs/dd/model.json"
        model = {
            "schema_version": 1,
            "records": [
                {"id": "GOAL-001", "title": "완료", "status": "DRAFT", "sources": [], "links": [], "data": {}},
                {"id": "SCN-001", "title": "사용자 행동", "status": "DRAFT", "sources": [], "links": [
                    {"relation": "realizes", "target": "GOAL-001"}], "data": {}},
            ],
        }
        path.write_text(json.dumps(model, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(verify(self.project), [])
        graph = derive_graph(model)
        self.assertEqual(len(graph["nodes"]), 2)
        self.assertEqual(graph["edges"], [{"from": "SCN-001", "to": "GOAL-001", "relation": "realizes"}])
        self.assertEqual(main(["graph", "--project", str(self.project)]), 0)
        self.assertFalse((self.project / "docs/dd/graph.json").exists())

    def test_focus_graph_returns_bounded_neighborhood(self):
        model = {
            "schema_version": 1,
            "records": [
                {"id": "GOAL-001", "title": "목표", "status": "DRAFT", "sources": [], "links": [], "data": {}},
                {"id": "SCN-001", "title": "행위", "status": "DRAFT", "sources": [], "links": [
                    {"relation": "realizes", "target": "GOAL-001"}], "data": {}},
                {"id": "REQ-001", "title": "요구사항", "status": "DRAFT", "sources": [], "links": [
                    {"relation": "derived_from", "target": "SCN-001"}], "data": {}},
                {"id": "DOM-001", "title": "도메인", "status": "DRAFT", "sources": [], "links": [], "data": {}},
            ],
        }
        graph = derive_graph(model)
        focused = focus_graph(graph, ["SCN-001"], depth=1)
        self.assertEqual({node["id"] for node in focused["nodes"]}, {"SCN-001", "GOAL-001", "REQ-001"})
        self.assertEqual(len(focused["edges"]), 2)
        with self.assertRaises(ValueError):
            focus_graph(graph, ["MISSING-001"])
        with self.assertRaises(ValueError):
            focus_graph(graph, ["SCN-001"], depth=-1)

    def test_dangling_reference_and_duplicate_are_rejected(self):
        rec = {"id": "REQ-001", "title": "등록", "status": "OPEN", "sources": [],
               "links": [{"relation": "derived_from", "target": "SCN-404"}], "data": {}}
        model = {"schema_version": 1, "records": [rec, dict(rec)]}
        issues = validate_model(model)
        self.assertTrue(any("중복 ID" in x for x in issues))
        self.assertTrue(any("존재하지 않는 참조" in x for x in issues))

    def test_reinit_never_overwrites_confirmed_model(self):
        path = self.project / "docs/dd/model.json"
        content = '{"schema_version":1,"records":[]}\n'
        path.write_text(content, encoding="utf-8")
        initialize(self.project, [])
        self.assertEqual(path.read_text(encoding="utf-8"), content)

    def test_source_link_checks_against_available_manifest(self):
        source = self.project / "brief.md"
        source.write_text("업무 설명", encoding="utf-8")
        initialize(self.project, [source])
        model = {"schema_version": 1, "records": [
            {"id": "BUS-001", "title": "업무", "status": "DRAFT",
             "sources": ["SRC-002"], "links": [], "data": {}},
        ]}
        path = self.project / "docs/dd/model.json"
        path.write_text(json.dumps(model), encoding="utf-8")
        self.assertTrue(any("등록되지 않은 출처" in x for x in verify(self.project)))


if __name__ == "__main__":
    unittest.main()
