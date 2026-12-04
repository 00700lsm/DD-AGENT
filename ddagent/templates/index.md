# DD 프로젝트 문서 인덱스

호출 예: Claude Code·Cursor에서 `/dd start`, `/dd bdd`; Codex에서는 `$dd start`, `$dd bdd`. Gemini CLI는 `/skills list`로 확인 후 `dd` Skill과 단계를 요청합니다. Skill은 공통 `SKILL.md`와 6개 `references/*.md` 지침을 사용합니다.

업무 설명과 요구사항 문서를 제공하면 AI Skill이 Business Context → BDD → SDD → DDD → Verification → EDD 순서로 안내합니다.

**데이터 정본은 [model.json](model.json) 하나입니다.** 문서의 표와 그림은 설명·검토용이며 레코드 관계를 중복 저장하는 별도의 정본이 아닙니다.

| 단계 | 문서 | 레코드 ID |
|---|---|---|
| 출처 | [근거 대장](source-index.md) | SRC-* |
| 업무 | [업무 정의](00-business-context.md) | BUS, GOAL, RULE |
| 행위 | [BDD · Clarify](01-behavior.md) | SCN, Q |
| 명세 | [SDD](02-requirements.md) | REQ |
| 도메인 | [DDD](03-domain.md) | DOM |
| 검증 | [BDD · TDD](04-verification.md) | CHK |
| 평가 | [EDD](05-evaluation.md) | EVAL |

모든 레코드의 `sources`와 `links`는 `model.json`에서 관리합니다. 관계 그래프는 `dd-agent graph`로 조회 시 계산하며 별도 그래프 파일을 유지하지 않습니다. `dd-agent check`는 구조 검사를 담당합니다. 검증 통과가 업무 의미의 정확성을 증명하지는 않습니다.
