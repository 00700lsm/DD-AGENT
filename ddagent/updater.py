"""Safely update DD-AGENT managed scaffolding, preserving user content."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from . import __version__
from .bootstrap import AGENT_SECTION, DOCUMENTS, PACKAGE_TEMPLATES, SKILLS, LEGACY_SKILLS, SKILL_FILES, _write

STATE_PATH = Path("docs/dd/.dd-agent-install.json")
MANAGED_DOCS = tuple(name for name in DOCUMENTS if name != "model.json")
SKILL_FILE = "SKILL.md"
LEGACY_SKILL = "SKILL-v0.5.1.md"
LEGACY_SKILL_062 = "SKILL-v0.6.2.md"
BEGIN = "<!-- dd-agent:begin -->"
END = "<!-- dd-agent:end -->"


def _digest(content: str) -> str:
    """Hash normalized text; Windows CRLF and Unix LF have the same identity."""
    return hashlib.sha256(content.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def _managed_templates() -> dict[str, str]:
    documents = {
        (Path("docs") / "dd" / name).as_posix():
        PACKAGE_TEMPLATES.joinpath(name).read_text(encoding="utf-8")
        for name in MANAGED_DOCS
    }
    skill = PACKAGE_TEMPLATES.joinpath(SKILL_FILE).read_text(encoding="utf-8")
    for name in SKILLS:
        documents[name] = skill
        skill_directory = Path(name).parent.as_posix()
        for child in SKILL_FILES:
            relative = f"{skill_directory}/{child}"
            documents[relative] = PACKAGE_TEMPLATES.joinpath(*child.split("/")).read_text(encoding="utf-8")
    return documents


def _assert_safe(project: Path, target: Path) -> None:
    """Do not follow file/directory symlinks outside the project (or inside it)."""
    relative = target.relative_to(project)
    current = project
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"심볼릭 링크를 관리 파일로 사용할 수 없습니다: {relative}")


def _load_state(project: Path) -> dict:
    target = project / STATE_PATH
    _assert_safe(project, target)
    if not target.exists():
        return {"schema_version": 1, "version": None, "files": {}, "blocks": {}}
    try:
        state = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"하네스 설치 기록을 읽지 못했습니다: {exc}") from exc
    if (not isinstance(state, dict)
            or state.get("schema_version") != 1
            or not isinstance(state.get("files"), dict)
            or not isinstance(state.get("blocks", {}), dict)):
        raise ValueError("하네스 설치 기록 형식이 올바르지 않습니다.")
    for mapping in (state["files"], state.get("blocks", {})):
        if any(not isinstance(k, str) or not isinstance(v, str)
               or len(v) != 64 or any(c not in "0123456789abcdef" for c in v)
               for k, v in mapping.items()):
            raise ValueError("하네스 설치 기록에 잘못된 해시가 있습니다.")
    state.setdefault("blocks", {})
    return state


def _save_state(project: Path, state: dict) -> None:
    target = project / STATE_PATH
    _assert_safe(project, target)
    _write(target, json.dumps(state, indent=2, ensure_ascii=False, sort_keys=True) + "\n")


def _agent_block(text: str) -> str | None:
    start, end = text.find(BEGIN), text.find(END)
    if start < 0 and end < 0:
        return None
    if start < 0 or end < start or text.find(BEGIN, start + len(BEGIN)) >= 0:
        raise ValueError("AGENTS.md DD-AGENT 관리 블록이 손상됐습니다.")
    if text.find(END, end + len(END)) >= 0:
        raise ValueError("AGENTS.md 관리 블록이 중복됐습니다.")
    return text[start:end + len(END)]


@dataclass(frozen=True)
class UpdateItem:
    path: str
    action: str  # UPDATE / CURRENT / CONFLICT / ABSENT
    reason: str


def record_installation(project: Path) -> None:
    """On init, claim only files that exactly match shipped templates."""
    project = Path(project).resolve()
    state = _load_state(project)
    for relative, source in _managed_templates().items():
        target = project / relative
        _assert_safe(project, target)
        if target.is_file():
            actual = _digest(target.read_text(encoding="utf-8"))
            if actual == _digest(source):
                state["files"][relative] = actual
    agents = project / "AGENTS.md"
    _assert_safe(project, agents)
    if agents.is_file():
        block = _agent_block(agents.read_text(encoding="utf-8"))
        if block is not None and _digest(block) == _digest(AGENT_SECTION.strip()):
            state["blocks"]["AGENTS.md"] = _digest(block)
    if state["version"] is None:
        state["version"] = __version__
    _save_state(project, state)


def update_project(project: Path, *, dry_run: bool = False) -> dict:
    """Update only unedited known files. No write is performed in dry-run."""
    project = Path(project).resolve()
    if not project.is_dir() or not (project / "docs/dd/model.json").is_file():
        raise ValueError("DD-AGENT가 적용된 프로젝트가 아닙니다.")
    state = _load_state(project)
    items = []
    writes = {}
    deletes = []
    managed = _managed_templates()
    legacy_fingerprints = {
        _digest(PACKAGE_TEMPLATES.joinpath(path).read_text(encoding="utf-8"))
        for path in (LEGACY_SKILL, LEGACY_SKILL_062)
    }
    # Never claim a modified historical Skill as DD-AGENT owned.
    def owned_old(relative: str, expected: str) -> bool:
        known = state["files"].get(relative)
        return expected == known if known is not None else expected in legacy_fingerprints

    for relative, desired in managed.items():
        target = project / relative
        _assert_safe(project, target)
        wanted = _digest(desired)
        if target.is_file():
            current = target.read_text(encoding="utf-8")
            actual = _digest(current)
            expected = state["files"].get(relative)
            if actual == wanted:
                items.append(UpdateItem(relative, "CURRENT", "이미 최신"))
                state["files"][relative] = wanted
            elif actual == expected or (
                expected is None and relative in SKILLS and actual in legacy_fingerprints
            ):
                items.append(UpdateItem(relative, "UPDATE", "설치 당시 파일과 일치"))
                writes[relative] = desired
                state["files"][relative] = wanted
            else:
                items.append(UpdateItem(relative, "CONFLICT", "사용자 수정 또는 설치 버전 확인 불가"))
            continue

        if relative in SKILLS:
            previous_name = LEGACY_SKILLS[SKILLS.index(relative)]
            previous = project / previous_name
            _assert_safe(project, previous)
            if previous.is_file():
                actual = _digest(previous.read_text(encoding="utf-8"))
                if owned_old(previous_name, actual):
                    items.append(UpdateItem(relative, "MIGRATE", f"{previous_name} → {relative}"))
                    writes[relative] = desired
                    deletes.append(previous_name)
                    state["files"].pop(previous_name, None)
                    state["files"][relative] = wanted
                else:
                    items.append(UpdateItem(previous_name, "CONFLICT", "이전 Skill 사용자 수정 또는 이력 불명"))
                continue

        # A new reference is part of this release; install it only if a DD
        # Skill is present or scheduled for safe migration. Do not recreate
        # deliberately removed files after this release has been installed.
        parent_skill = next((
            name for name in SKILLS
            if relative in {f"{Path(name).parent.as_posix()}/{child}" for child in SKILL_FILES}
        ), None)
        if parent_skill is not None and relative not in state["files"]:
            skill_target = project / parent_skill
            _assert_safe(project, skill_target)
            if parent_skill in writes or (skill_target.is_file() and
                    _digest(skill_target.read_text(encoding="utf-8")) == _digest(managed[parent_skill])):
                items.append(UpdateItem(relative, "INSTALL", "새 단계별 참조 지침"))
                writes[relative] = desired
                state["files"][relative] = wanted
                continue
        items.append(UpdateItem(relative, "ABSENT", "설치되지 않았거나 삭제된 파일; 자동 생성하지 않음"))

    # When an old name and the new name coexist, remove the old copy
    # only if the new target is verified to be current and the old copy
    # is demonstrably unmodified. Never remove a user-edited legacy Skill.
    for new_name, previous_name in zip(SKILLS, LEGACY_SKILLS):
        previous = project / previous_name
        _assert_safe(project, previous)
        if previous_name in deletes or not previous.exists():
            continue
        new_target = project / new_name
        _assert_safe(project, new_target)
        new_is_current = new_name in writes or (
            new_target.is_file() and
            _digest(new_target.read_text(encoding="utf-8")) == _digest(managed[new_name])
        )
        if not new_is_current:
            items.append(UpdateItem(previous_name, "CONFLICT", "이전 Skill과 새 Skill이 공존하며 확인 필요"))
            continue
        old_hash = _digest(previous.read_text(encoding="utf-8"))
        if owned_old(previous_name, old_hash):
            items.append(UpdateItem(previous_name, "MIGRATE", "이전 Skill 경로 정리"))
            deletes.append(previous_name)
            state["files"].pop(previous_name, None)
        else:
            items.append(UpdateItem(previous_name, "CONFLICT", "이전 Skill이 수정되어 보존"))

    agents = project / "AGENTS.md"
    _assert_safe(project, agents)
    if agents.is_file():
        current = agents.read_text(encoding="utf-8")
        block = _agent_block(current)
        if block is not None:
            expected = state["blocks"].get("AGENTS.md")
            actual, wanted = _digest(block), _digest(AGENT_SECTION.strip())
            if actual == wanted:
                items.append(UpdateItem("AGENTS.md", "CURRENT", "관리 블록 최신"))
                state["blocks"]["AGENTS.md"] = wanted
            elif actual == expected:
                items.append(UpdateItem("AGENTS.md", "UPDATE", "관리 블록만 교체"))
                new_text = current.replace(block, AGENT_SECTION.strip(), 1)
                writes["AGENTS.md"] = new_text
                state["blocks"]["AGENTS.md"] = wanted
            else:
                items.append(UpdateItem("AGENTS.md", "CONFLICT", "관리 블록 수정됨"))
    if not dry_run:
        for relative, content in writes.items():
            _write(project / relative, content)
        for relative in deletes:
            (project / relative).unlink()
        state["version"] = __version__
        _save_state(project, state)
    return {
        "items": items,
        "dry_run": dry_run,
        "updated": sum(x.action in ("UPDATE", "INSTALL", "MIGRATE") for x in items),
        "conflicts": sum(x.action == "CONFLICT" for x in items),
        "version": __version__,
    }
