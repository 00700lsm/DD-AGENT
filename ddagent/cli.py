"""Use DD-AGENT as a tool in a new or existing application project."""
import argparse
import sys
from pathlib import Path

from .bootstrap import initialize, verify, read_manifest
from .model import derive_graph, focus_graph, read_model
from .updater import update_project


def _target(args):
    if args.here:
        if args.name not in (None, ".") or args.project is not None:
            raise ValueError("--here는 프로젝트 이름 또는 --project와 함께 사용할 수 없습니다.")
        return Path.cwd()
    if args.name is not None and args.project is not None:
        raise ValueError("프로젝트 위치는 이름 또는 --project 중 하나로 지정하세요.")
    return args.project if args.project is not None else Path(args.name or ".")


def main(argv=None):
    # Avoid UnicodeEncodeError on Windows consoles using a legacy code page.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(
        prog="dd-agent",
        description="새 프로젝트를 생성하거나 기존 프로젝트에 DD Skill과 업무·BDD 문서를 적용",
    )
    sub = parser.add_subparsers(dest="command")
    init = sub.add_parser("init", help="새 프로젝트 생성 또는 기존 프로젝트에 DD 구조 적용")
    init.add_argument("name", nargs="?", help="새 프로젝트 이름/경로 (생략: 현재 폴더)")
    init.add_argument("--here", action="store_true", help="현재 프로젝트에 DD 구조 적용")
    init.add_argument("--project", type=Path, help="기존 버전 호환: 대상 프로젝트 경로")
    init.add_argument(
        "--ai", choices=("all", "claude", "cursor", "generic"), default="all",
        help="Skill 설치 대상. 기본값 all",
    )
    init.add_argument("--requirements", type=Path, nargs="*", default=[], metavar="FILE")
    status = sub.add_parser("status", help="프로젝트 진행 상태")
    status.add_argument("--project", type=Path, default=Path.cwd())
    check = sub.add_parser("check", help="근거·문서·방법론 계약의 구조 정합성 확인")
    check.add_argument("--project", type=Path, default=Path.cwd())

    graph = sub.add_parser("graph", help="구조화 정본에서 관계 그래프를 메모리로 계산")
    graph.add_argument("--project", type=Path, default=Path.cwd())
    graph.add_argument("--focus", action="append", default=[], metavar="ID", help="관련 하위 그래프의 기준 ID (반복 가능)")
    graph.add_argument("--depth", type=int, default=1, help="기준 ID에서 탐색할 관계 깊이 (기본값 1)")
    update = sub.add_parser("update", help="프로젝트 DD-AGENT 관리 파일만 안전하게 갱신")
    update.add_argument("--here", action="store_true", help="현재 프로젝트 갱신")
    update.add_argument("--project", type=Path, help="갱신할 프로젝트 위치")
    update.add_argument("--dry-run", action="store_true", help="파일을 변경하지 않고 계획만 표시")
    args = parser.parse_args(argv)
    try:
        if args.command in (None, "init"):
            if args.command is None:
                project, requirements, ai = Path.cwd(), [], "all"
            else:
                project, requirements, ai = _target(args), args.requirements, args.ai
            is_new = not project.exists()
            result = initialize(project, requirements, create_missing=True, ai=ai)
            print(f"DD-AGENT 적용 완료: {project.resolve()}")
            print(f"프로젝트: {project.resolve().name} ({'새 프로젝트' if is_new else '기존 폴더'})")
            print(f"근거 문서: {result['source_count']}건 / 생성된 파일: {len(result['created'])}개")
            print("다음 단계: 코딩 AI에서 /dd start (Codex: $dd start)를 입력하거나 개발 요청을 전달하세요.")
            print("앱 소스 코드는 자동 생성하지 않으며, 프로젝트 이름도 변경하지 않습니다.")
            return 0
        if args.command == "update":
            if args.here and args.project is not None:
                raise ValueError("--here와 --project는 함께 사용할 수 없습니다.")
            project = Path.cwd() if args.here or args.project is None else args.project
            result = update_project(project, dry_run=args.dry_run)
            for item in result["items"]:
                if item.action != "CURRENT":
                    print(f"[{item.action}] {item.path}: {item.reason}")
            print(
                f"{'계획' if args.dry_run else '갱신'} 완료: "
                f"{result['updated']}개 갱신, {result['conflicts']}개 충돌"
            )
            return 1 if result["conflicts"] else 0
        if args.command == "graph":
            import json
            errors = verify(args.project)
            if errors:
                for error in errors:
                    print("FAIL: " + error, file=sys.stderr)
                return 1
            derived = derive_graph(read_model(args.project))
            if args.focus:
                derived = focus_graph(derived, args.focus, args.depth)
            elif args.depth != 1:
                raise ValueError("--depth는 --focus와 함께 사용해야 합니다.")
            print(json.dumps(derived, ensure_ascii=False, indent=2))
            return 0
        if args.command == "status":
            manifest = read_manifest(args.project)
            print(f"근거 문서 {len(manifest['sources'])}개 / docs/dd/index.md 참조")
            return 0
        if args.command == "check":
            errors = verify(args.project)
            if errors:
                for error in errors:
                    print("FAIL: " + error, file=sys.stderr)
                return 1
            print("PASS: 등록된 근거·문서·방법론 계약의 구조 정합성")
            return 0
    except (OSError, UnicodeError, ValueError, KeyError) as exc:
        print(f"오류: {exc}", file=sys.stderr)
        return 2
    parser.print_help()
    return 2
