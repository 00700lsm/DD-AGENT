#!/usr/bin/env python3
"""Execute DD-AGENT from GitHub without installing a package.

Usage:
    curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init MyProject

This script downloads only a temporary copy of the DD-AGENT Python package
from its GitHub source archive, invokes its CLI, then removes the copy.
"""
from __future__ import annotations

import io
import stat
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ARCHIVE_URL = "https://codeload.github.com/00700lsm/DD-AGENT/zip/refs/heads/main"
MAX_ARCHIVE_BYTES = 12 * 1024 * 1024
MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_PACKAGE_BYTES = 16 * 1024 * 1024
MAX_PACKAGE_FILES = 100


def download_archive() -> bytes:
    request = urllib.request.Request(
        ARCHIVE_URL,
        headers={"User-Agent": "DD-AGENT-standalone/0.5"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        archive = response.read(MAX_ARCHIVE_BYTES + 1)
    if len(archive) > MAX_ARCHIVE_BYTES:
        raise ValueError("GitHub ZIP이 허용된 크기를 초과했습니다.")
    return archive


def extract_package(data: bytes, destination: Path) -> None:
    """Extract only allowed package files without trusting ZIP member paths."""
    total_bytes = 0
    count = 0
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for info in archive.infolist():
            name = PurePosixPath(info.filename)
            parts = name.parts
            # A GitHub archive has one top-level folder: <repo>-<ref>/ddagent/...
            if len(parts) < 3 or parts[1] != "ddagent" or info.is_dir():
                continue
            if any(part in ("", ".", "..") for part in parts):
                raise ValueError("ZIP에 안전하지 않은 파일 경로가 있습니다.")
            rel = parts[1:]
            if len(rel) == 2:
                if rel[1] not in ("__init__.py", "__main__.py", "bootstrap.py", "cli.py", "model.py", "methods.py", "updater.py"):
                    continue
            elif len(rel) == 3 and rel[1] == "templates":
                if not rel[2].endswith((".md", ".json")):
                    continue
            elif len(rel) == 4 and rel[1] == "templates" and rel[2] == "methods":
                if rel[3] != "method.schema.json":
                    continue
            elif len(rel) == 4 and rel[1] == "templates" and rel[2] in ("flow", "references"):
                if not rel[3].endswith(".md"):
                    continue
            elif len(rel) == 5 and rel[1] == "templates" and rel[2] == "methods" and rel[3] in ("bdd", "sdd", "ddd", "des", "tdd", "edd"):
                if not rel[4].endswith((".md", ".json")):
                    continue
            else:
                continue
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError("ZIP 심볼릭 링크를 허용하지 않습니다.")
            if info.file_size > MAX_FILE_BYTES:
                raise ValueError("패키지 파일이 너무 큽니다.")
            total_bytes += info.file_size
            count += 1
            if total_bytes > MAX_PACKAGE_BYTES or count > MAX_PACKAGE_FILES:
                raise ValueError("패키지 압축 해제 한도를 초과했습니다.")
            target = destination.joinpath(*rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(info) as source, target.open("wb") as output:
                content = source.read(MAX_FILE_BYTES + 1)
                if len(content) > MAX_FILE_BYTES:
                    raise ValueError("파일 크기 제한을 초과했습니다.")
                output.write(content)

    required = [
        "ddagent/__init__.py", "ddagent/cli.py", "ddagent/bootstrap.py",
        "ddagent/model.py", "ddagent/methods.py", "ddagent/updater.py", "ddagent/templates/SKILL.md",
        "ddagent/templates/model.json",
        "ddagent/templates/06-design.md", "ddagent/templates/07-implementation-plan.md",
        *[f"ddagent/templates/flow/{name}.md" for name in ("route", "implement", "verify", "record")],
        "ddagent/templates/methods/method.schema.json",
        *[f"ddagent/templates/methods/{name}/method.json" for name in ("bdd", "sdd", "ddd", "des", "tdd", "edd")],
        *[f"ddagent/templates/methods/{name}/procedure.md" for name in ("bdd", "sdd", "ddd", "des", "tdd", "edd")],
    ]
    if any(not (destination / item).is_file() for item in required):
        raise ValueError("GitHub ZIP에 실행에 필요한 파일이 부족합니다.")


def main(argv: list[str] | None = None, *, archive_bytes: bytes | None = None) -> int:
    if sys.version_info < (3, 10):
        print("Python 3.10 이상이 필요합니다.", file=sys.stderr)
        return 2
    try:
        content = download_archive() if archive_bytes is None else archive_bytes
        with tempfile.TemporaryDirectory(prefix="dd-agent-run-") as directory:
            location = Path(directory)
            extract_package(content, location)
            sys.path.insert(0, directory)
            try:
                from ddagent.cli import main as cli_main
                return cli_main(argv)
            finally:
                sys.path.remove(directory)
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        print(f"DD-AGENT 실행 실패: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
