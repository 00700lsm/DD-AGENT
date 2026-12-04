# 2026-12-04 · DD-AGENT 안전 업데이트 및 Windows 지원

- 날짜: 2026-12-04 (KST)
- 유형: 기능 구현 / 운영체제 호환성
- 상태: 구현 완료, GitHub Actions에서 Linux·Windows 테스트로 검증 예정
- 기준 버전: v0.6.0
- 이전 논의: [업데이트 한계](2026-12-04-uvx-update-limitation.md), [uvx 초기화 점검](2026-12-04-uvx-scaffold-review.md)

## 배경
`uvx`로 대상 프로젝트에 DD-AGENT를 적용한 뒤 원본 GitHub 저장소가 갱신되더라도, `init --here`는 기존 템플릿과 Skill을 덮어쓰지 않았다. 사용자 프로젝트를 보호하는 동시에 하네스 패치를 반영할 방안이 필요했다. 또한 Windows에서는 Python 구조 자체는 플랫폼 중립적이지만 CI 검증과 PowerShell 적용 안내가 없었다.

## 결정과 적용
1. `dd-agent update`를 도입하고 `--here`, `--project PATH`, `--dry-run`을 제공한다.
2. `docs/dd/.dd-agent-install.json`에 **설치 시 기준 해시**를 저장한다. 프로젝트가 다른 컴퓨터로 복제돼도 안전 업데이트 여부를 판단할 수 있도록 대상 프로젝트의 문서 폴더에 둔다.
3. **현재 내용 == 설치 당시 해시**인 관리 템플릿과 Skill만 갱신한다. 사용자가 수정한 파일, 기존 `model.json`, 출처·스냅샷, 프로젝트 README/앱 소스는 변경하지 않는다. AGENTS.md는 관리 블록만 검사·업데이트한다.
4. 설치 기록이 없는 v0.5.1 프로젝트는 당시와 동일한 Skill만 최신화할 수 있도록 구버전 Skill을 호환용으로 내장한다. 출처가 불명확한 오래된 수정 파일은 보존한다.
5. `CURRENT`, `UPDATE`, `CONFLICT`, `ABSENT`로 계획을 표시하고, 충돌이 남으면 종료 코드 1로 불완전한 갱신을 표시한다.
6. 파일 및 부모 디렉터리가 심볼릭 링크인 관리 경로는 안전상 갱신하지 않는다.
7. Windows 전용 코드를 두지 않고 표준 Python/Pathlib로 처리하며 GitHub Actions에 `windows-latest`를 추가한다. PowerShell에서 동일한 uvx 명령어를 사용한다.
8. `run.py` 임시 실행기에서도 신규 `updater.py` 모듈을 허용한다.

## 의도적으로 범위에서 제외
- 임의 구버전에서 새 버전으로 모든 템플릿 자동 마이그레이션
- 업무 문서의 의미 비교 및 자동 병합
- 여러 파일의 트랜잭션식 일괄 롤백
- `model.json`의 스키마 변경·데이터 자동 이관
- 모든 코딩 AI 제품에 대한 E2E 테스트

## 검증 계획 및 완료 기준
- 최초 초기화의 해시 기록, 새 템플릿의 갱신, dry-run 무변경
- 사람이 변경한 Skill·BDD 문서와 `model.json` 보존
- v0.5.1에서 최초 업데이트, 삭제된 관리 파일 무복구, 손상된 상태 파일 방어
- Windows 및 Ubuntu의 Python 3.10/3.12 테스트 성공
- 실제 사용처의 Cursor/Claude/Gemini/Codex 동작은 후속 별도 검증

현재 미해결: 운영체제별 실제 AI 도구 Skill 활성화, 자동 병합/롤백, 임의 릴리스간 누적 마이그레이션.

## Windows CI 검증 중 발견된 결함 및 수정

최초 Windows/Python 3.12 CI에서 28개 중 10개 테스트가 실패했다. Windows 기본 텍스트 쓰기 시 줄바꿈이 CRLF로 변환되어 출처 SHA-256이 달라졌고, 비 UTF-8 기본 콘솔에서 한국어 메시지 출력이 `UnicodeEncodeError`를 발생시켰다. 따라서 `_write`에서 `newline="\n"`을 명시하고 CLI 스트림 출력의 인코딩 오류를 `backslashreplace`로 처리했다. 이 수정 이후의 CI 검증 결과를 최종 판단 기준으로 삼는다.
