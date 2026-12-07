"""Structural validation for installed method-contract bundles.

This validates the contract shape only. It does not infer or prove business semantics.
"""
from __future__ import annotations

import json
from pathlib import Path

METHOD_IDS = ("BDD", "SDD", "DDD", "DES", "TDD", "EDD")
FLOW_STAGES = frozenset({"route", "implement", "verify", "record"})
RECORD_TYPES = frozenset({"BUS", "GOAL", "SCN", "REQ", "RULE", "DOM", "CHK", "EVAL", "Q"})
IO_KINDS = frozenset({"record", "artifact", "evidence", "metric"})
VERIFICATION_KINDS = frozenset({
    "agent_review", "dd_agent_check", "user_confirmation",
    "execution_evidence", "measurement",
})


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_io(item: object, context: str) -> list[str]:
    errors = []
    if not isinstance(item, dict):
        return [f"{context}: input/output must be an object"]
    allowed = {"kind", "name", "record_type", "path", "required", "description"}
    if set(item) - allowed:
        errors.append(f"{context}: unknown fields {sorted(set(item) - allowed)}")
    kind = item.get("kind")
    if kind not in IO_KINDS:
        errors.append(f"{context}: invalid kind {kind!r}")
    if not _nonempty(item.get("name")):
        errors.append(f"{context}: name must be a non-empty string")
    if not isinstance(item.get("required"), bool):
        errors.append(f"{context}: required must be a boolean")
    if kind == "record" and item.get("record_type") not in RECORD_TYPES:
        errors.append(f"{context}: record_type is missing or invalid")
    if kind == "artifact" and not _nonempty(item.get("path")):
        errors.append(f"{context}: artifact path must be a non-empty string")
    if "description" in item and not isinstance(item["description"], str):
        errors.append(f"{context}: description must be a string")
    return errors


def validate_method_contract(contract: object, expected_id: str | None = None) -> list[str]:
    errors = []
    if not isinstance(contract, dict):
        return ["contract: root must be an object"]
    allowed = {"schema_version", "id", "name", "purpose", "selection", "stages", "feedback_routes"}
    if set(contract) - allowed:
        errors.append(f"contract: unknown fields {sorted(set(contract) - allowed)}")
    if contract.get("schema_version") != 1:
        errors.append("contract: schema_version must be 1")
    method_id = contract.get("id")
    if method_id not in METHOD_IDS or (expected_id is not None and method_id != expected_id):
        errors.append(f"contract: method id is invalid or does not match {expected_id}")
    if not _nonempty(contract.get("name")):
        errors.append("contract: name must be a non-empty string")
    if not _nonempty(contract.get("purpose")):
        errors.append("contract: purpose must be a non-empty string")

    selection = contract.get("selection")
    if not isinstance(selection, dict) or set(selection) != {"when", "skip_when"}:
        errors.append("contract: selection must contain only when and skip_when arrays")
    else:
        for key in ("when", "skip_when"):
            values = selection.get(key)
            if not isinstance(values, list) or any(not _nonempty(value) for value in values):
                errors.append(f"contract: selection.{key} must be an array of non-empty strings")

    stages = contract.get("stages")
    if not isinstance(stages, list) or not stages:
        errors.append("contract: stages must be a non-empty array")
    else:
        stage_ids = set()
        for index, item in enumerate(stages):
            context = f"{method_id or 'method'}.stages[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{context}: stage must be an object")
                continue
            allowed_stage = {"id", "flow_stage", "objective", "inputs", "outputs", "completion"}
            if set(item) - allowed_stage:
                errors.append(f"{context}: unknown fields {sorted(set(item) - allowed_stage)}")
            stage_id = item.get("id")
            if not _nonempty(stage_id):
                errors.append(f"{context}: id must be a non-empty string")
            elif stage_id in stage_ids:
                errors.append(f"{context}: duplicate stage id {stage_id}")
            else:
                stage_ids.add(stage_id)
            if item.get("flow_stage") not in FLOW_STAGES:
                errors.append(f"{context}: invalid flow_stage")
            if not _nonempty(item.get("objective")):
                errors.append(f"{context}: objective must be a non-empty string")
            for key in ("inputs", "outputs"):
                values = item.get(key)
                if not isinstance(values, list):
                    errors.append(f"{context}: {key} must be an array")
                else:
                    for io_index, io_item in enumerate(values):
                        errors.extend(_validate_io(io_item, f"{context}.{key}[{io_index}]"))
            completion = item.get("completion")
            if not isinstance(completion, list) or not completion:
                errors.append(f"{context}: completion must be a non-empty array")
                continue
            criterion_ids = set()
            for check_index, check in enumerate(completion):
                check_context = f"{context}.completion[{check_index}]"
                if not isinstance(check, dict):
                    errors.append(f"{check_context}: criterion must be an object")
                    continue
                allowed_check = {"id", "verification", "statement", "required"}
                if set(check) - allowed_check:
                    errors.append(f"{check_context}: unknown fields {sorted(set(check) - allowed_check)}")
                check_id = check.get("id")
                if not _nonempty(check_id):
                    errors.append(f"{check_context}: id must be a non-empty string")
                elif check_id in criterion_ids:
                    errors.append(f"{check_context}: duplicate criterion id {check_id}")
                else:
                    criterion_ids.add(check_id)
                if check.get("verification") not in VERIFICATION_KINDS:
                    errors.append(f"{check_context}: invalid verification kind")
                if not _nonempty(check.get("statement")):
                    errors.append(f"{check_context}: statement must be a non-empty string")
                if not isinstance(check.get("required"), bool):
                    errors.append(f"{check_context}: required must be a boolean")

    feedback = contract.get("feedback_routes", [])
    if not isinstance(feedback, list):
        errors.append("contract: feedback_routes must be an array")
    else:
        for index, item in enumerate(feedback):
            context = f"{method_id or 'method'}.feedback_routes[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{context}: route must be an object")
                continue
            if set(item) != {"when", "target_flow", "target_method", "reason"}:
                errors.append(f"{context}: invalid fields")
            if not _nonempty(item.get("when")) or not _nonempty(item.get("reason")):
                errors.append(f"{context}: when and reason must be non-empty strings")
            if item.get("target_flow") not in FLOW_STAGES:
                errors.append(f"{context}: invalid target_flow")
            if item.get("target_method") not in METHOD_IDS:
                errors.append(f"{context}: invalid target_method")
    return errors


def validate_method_bundle(directory: Path) -> list[str]:
    """Validate all installed method contracts and their companion procedures."""
    directory = Path(directory)
    errors = []
    schema_path = directory / "method.schema.json"
    if not schema_path.is_file():
        errors.append("methods: method.schema.json is missing")
    else:
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                errors.append("methods: unsupported JSON Schema dialect")
            if not isinstance(schema.get("$defs"), dict) or "stage" not in schema["$defs"]:
                errors.append("methods: schema stage definition is missing")
        except (OSError, ValueError, AttributeError) as exc:
            errors.append(f"methods: cannot read method.schema.json: {exc}")

    for method_id in METHOD_IDS:
        slug = method_id.lower()
        method_dir = directory / slug
        contract_path = method_dir / "method.json"
        procedure_path = method_dir / "procedure.md"
        if not procedure_path.is_file() or not procedure_path.read_text(encoding="utf-8").strip():
            errors.append(f"{method_id}: procedure.md is missing or empty")
        if not contract_path.is_file():
            errors.append(f"{method_id}: method.json is missing")
            continue
        try:
            contract = json.loads(contract_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{method_id}: cannot read method.json: {exc}")
            continue
        errors.extend(validate_method_contract(contract, expected_id=method_id))
    return errors
