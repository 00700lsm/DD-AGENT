# 2026-12-04 · uvx 기반 DD-AGENT 업데이트 절차의 한계

- 날짜: 2026-12-04 (KST)
- 구분: 사용성 점검 / 업데이트 요구사항
- 상태: 현 동작 확인, `update` 명령은 **미구현**
- 기준: `ddagent/cli.py`, `ddagent/bootstrap.py`, DD-AGENT v0.5.1
- 연관: [uvx 초기화 결과](2026-12-04-uvx-scaffold-review.md)

## 사용자 질문

`uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject` 실행 후, DD-AGENT 저장소에 새 커밋이 반영되면 **기존 프로젝트의 사용자 소스·업무 문서를 유지하면서 DD-AGENT 부분만 최신 버전으로 갱신**하려면 어떻게 해야 하는가?

## 실제 동작

- `uvx`는 캐시의 격리된 실행 환경에서 DD-AGENT CLI를 실행한다. 이를 사용했다는 사실만으로 대상 프로젝트에 DD-AGENT 런타임 패키지가 영구 설치되는 것은 아니다.
- `uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here`로 캐시를 재검증할 수 있다. 다만 `bootstrap.py`는 이미 존재하는 템플릿/Skill 파일을 `if not target.exists()` 조건으로 보존한다. 따라서 **이 명령만으로 기존 생성물이 자동 업데이트되지는 않는다**.
- 현재 CLI에는 `init`, `check`, `status`, `graph`만 있으며 `update` 또는 `upgrade` 명령은 없다.
- `docs/dd/model.json`, 문서 템플릿, 사용자 수정 Skill, 기존 `AGENTS.md`의 관리 블록은 업데이트 시 변경 보존 정책을 따로 정해야 한다.

## 후속 제안 (미합의·미구현)

`dd-agent update --here` 또는 `dd-agent upgrade --here` 명령의 도입을 검토한다.

1. 생성 파일별 `managed / user-owned` 구분, 버전 및 SHA 기록.
2. 하네스 소유 파일이 설치 당시와 동일하면 최신 템플릿으로 안전하게 교체.
3. 사용자 수정 파일 또는 스키마 변경은 자동 덮어쓰지 않고 차이/충돌/마이그레이션 계획 표시.
4. `docs/dd/model.json` 등 업무 데이터 및 사용자 소스는 기본적으로 보존.
5. `--dry-run`, `--check`, 명시적 확인/백업, 멱등성 검증 추가.
6. Cursor/Claude/Codex/Gemini의 생성 Skill 경로 간 버전 불일치를 함께 검사.

이 정책이 실제로 구현되기 전에는 **CLI 최신 코드 실행과 대상 프로젝트 하네스 업데이트를 구분해서 안내**한다.

## 당장 가능한 동작

```bash
cd MyProject
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check
```

이는 최신 버전의 **검사기 실행**이지 템플릿 갱신이 아니다. Skill 파일만 갱신하려면 기존 수정 내용 백업 후 하네스 소유 Skill을 선택적으로 교체할 수 있으나, 이를 전체 하네스 업데이트로 간주하지 않는다.

공식 참고: [uv cache refresh](https://docs.astral.sh/uv/concepts/cache/), [uv tool/uvx 실행 방식](https://docs.astral.sh/uv/concepts/tools/).

## 구현 여부

이번 항목은 요구사항·동작 점검을 이력에 기록하는 것으로 종료. CLI 구현 및 테스트는 수행하지 않음.
