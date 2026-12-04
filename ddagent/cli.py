"""Human-friendly CLI: setup first, then ask coding agent to apply the skill."""
import argparse
import sys
from pathlib import Path

from .bootstrap import initialize, verify, read_manifest


def main(argv=None):
    parser = argparse.ArgumentParser(prog="dd-agent", description="요구사항을 기반으로 업무 정의 및 BDD 문서 초기화")
    sub = parser.add_subparsers(dest="command")
    init = sub.add_parser("init", help="요구사항 등록, Skill과 문서 템플릿 설치")
    init.add_argument("--project", type=Path, default=Path.cwd())
    init.add_argument("--requirements", type=Path, nargs="*", default=[], metavar="FILE")
    status = sub.add_parser("status", help="현재 프로젝트 진행 상태")
    status.add_argument("--project", type=Path, default=Path.cwd())
    check = sub.add_parser("check", help="근거 자료 및 문서 정합성 확인")
    check.add_argument("--project", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)
    try:
        if args.command in (None, "init"):
            project = getattr(args, "project", Path.cwd())
            result = initialize(project, getattr(args, "requirements", []))
            print("초기화 완료 — DD 방법론을 알 필요가 없습니다.")
            print(f"등록한 근거: {result['source_count']}개 / 새 파일: {len(result['created'])}개")
            print("이제 코딩 AI에 'DD Business Discovery Skill로 업무 정의와 BDD를 작성해줘'라고 요청하세요.")
            print("시스템이 자동으로 모델 학습이나 의미 판단을 완료한 것은 아닙니다.")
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
            print("PASS: 등록된 근거와 문서의 구조 정합성")
            return 0
    except (OSError, UnicodeError, ValueError, KeyError) as exc:
        print(f"오류: {exc}", file=sys.stderr)
        return 2
    parser.print_help()
    return 2
