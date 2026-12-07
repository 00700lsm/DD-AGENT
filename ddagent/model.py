"""One project model is the SSOT. Graphs are computed read-only on demand."""
from __future__ import annotations

import json
import re
from pathlib import Path

MODEL_PATH = Path("docs/dd/model.json")
ID_RE = re.compile(r"^(BUS|GOAL|SCN|REQ|RULE|DOM|CHK|EVAL|Q)-[0-9]{3,}$")
SOURCE_RE = re.compile(r"^SRC-[0-9]{3,}$")
STATUSES = frozenset({"DRAFT", "OPEN", "INFERRED", "CONFIRMED", "READY", "BLOCKED", "REVIEW_NEEDED", "DEPRECATED"})
RELATIONS = frozenset({"belongs_to", "realizes", "derived_from", "verifies", "evaluates", "constrains", "clarifies", "depends_on"})


def read_model(project: Path) -> dict:
    path = Path(project).resolve() / MODEL_PATH
    return json.loads(path.read_text(encoding="utf-8"))


def validate_model(model: object, source_ids: set[str] | None = None) -> list[str]:
    """Structural validation only; business semantics need independent review."""
    errors = []
    if not isinstance(model, dict) or model.get("schema_version") != 1:
        return ["model.json: schema_version은 1이어야 합니다."]
    records = model.get("records")
    if not isinstance(records, list):
        return ["model.json: records는 배열이어야 합니다."]

    by_id = {}
    for pos, item in enumerate(records):
        prefix = f"records[{pos}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix}: 객체가 아닙니다.")
            continue
        ident = item.get("id")
        if not isinstance(ident, str) or not ID_RE.fullmatch(ident):
            errors.append(f"{prefix}: ID가 잘못되었습니다.")
            continue
        if ident in by_id:
            errors.append(f"{ident}: 중복 ID입니다.")
        by_id[ident] = item
        if not isinstance(item.get("title"), str) or not item["title"].strip():
            errors.append(f"{ident}: title이 비어 있습니다.")
        if item.get("status") not in STATUSES:
            errors.append(f"{ident}: status가 잘못되었습니다.")
        if not isinstance(item.get("sources"), list):
            errors.append(f"{ident}: sources는 배열이어야 합니다.")
        elif any(not isinstance(s, str) or not SOURCE_RE.fullmatch(s) for s in item["sources"]):
            errors.append(f"{ident}: 올바르지 않은 SRC 참조입니다.")
        elif len(item["sources"]) != len(set(item["sources"])):
            errors.append(f"{ident}: 중복 SRC 참조입니다.")
        elif source_ids is not None:
            for src in item["sources"]:
                if src not in source_ids:
                    errors.append(f"{ident}: 등록되지 않은 출처 {src}")
        if not isinstance(item.get("links"), list):
            errors.append(f"{ident}: links는 배열이어야 합니다.")
        if not isinstance(item.get("data"), dict):
            errors.append(f"{ident}: data는 객체여야 합니다.")

    for ident, item in by_id.items():
        links = item.get("links")
        if not isinstance(links, list):
            continue
        pairs = set()
        for link in links:
            if not isinstance(link, dict):
                errors.append(f"{ident}: link가 객체가 아닙니다.")
                continue
            relation, target = link.get("relation"), link.get("target")
            if relation not in RELATIONS:
                errors.append(f"{ident}: 알 수 없는 관계 {relation!r}")
            if not isinstance(target, str) or target not in by_id:
                errors.append(f"{ident}: 존재하지 않는 참조 {target!r}")
                continue
            if ident == target:
                errors.append(f"{ident}: 자기 자신을 참조할 수 없습니다.")
            if (relation, target) in pairs:
                errors.append(f"{ident}: 중복 관계 {relation!r} → {target}")
            pairs.add((relation, target))
    return errors


def derive_graph(model: dict) -> dict:
    """No graph file or second database: a disposable projection of model records."""
    nodes = []
    edges = []
    all_sources = set()
    for rec in model["records"]:
        ident = rec["id"]
        nodes.append({
            "id": ident, "type": ident.split("-", 1)[0],
            "title": rec["title"], "status": rec["status"],
        })
        for src in rec["sources"]:
            all_sources.add(src)
            edges.append({"from": ident, "to": src, "relation": "cites"})
        for link in rec["links"]:
            edges.append({"from": ident, "to": link["target"], "relation": link["relation"]})
    for src in sorted(all_sources):
        nodes.append({"id": src, "type": "SRC", "title": src})
    return {"schema_version": 1, "nodes": nodes, "edges": edges}



def focus_graph(graph: dict, focus_ids: list[str], depth: int = 1) -> dict:
    """Return a bounded neighborhood without exposing the entire project graph."""
    if depth < 0:
        raise ValueError("graph depth must be zero or greater")
    nodes = {node["id"]: node for node in graph.get("nodes", [])}
    missing = [ident for ident in focus_ids if ident not in nodes]
    if missing:
        raise ValueError("unknown focus ID(s): " + ", ".join(missing))

    adjacency: dict[str, set[str]] = {ident: set() for ident in nodes}
    for edge in graph.get("edges", []):
        source, target = edge["from"], edge["to"]
        adjacency.setdefault(source, set()).add(target)
        adjacency.setdefault(target, set()).add(source)

    selected = set(focus_ids)
    frontier = set(focus_ids)
    for _ in range(depth):
        following = set()
        for ident in frontier:
            following.update(adjacency.get(ident, set()))
        following.difference_update(selected)
        selected.update(following)
        frontier = following
        if not frontier:
            break

    return {
        "schema_version": graph.get("schema_version", 1),
        "nodes": [node for ident, node in nodes.items() if ident in selected],
        "edges": [
            edge for edge in graph.get("edges", [])
            if edge["from"] in selected and edge["to"] in selected
        ],
    }
