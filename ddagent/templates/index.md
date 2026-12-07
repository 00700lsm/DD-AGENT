# DD 프로젝트 문서 인덱스

코딩 AI에서 `/dd start`(Codex: `$dd start`)로 시작하거나 개발 작업을 요청하세요. AI는 Route → Implement → Verify → Record를 안내하며 BDD·SDD·DDD·DES·TDD·EDD는 내부 규칙으로 적용합니다. 방향을 모르면 다음 작업을 자연어로 물어보세요. 업무 목표가 없다면 먼저 질문합니다.

**데이터 정본은 [model.json](model.json) 하나입니다.** 문서의 표와 그림은 설명·검토용이며 레코드 관계를 중복 저장하는 별도의 정본이 아닙니다.

| 단계 | 문서 | 레코드 ID |
|---|---|---|
| 출처 | [근거 대장](source-index.md) | SRC-* |
| 업무 | [업무 정의](00-business-context.md) | BUS, GOAL, RULE |
| 행위 | [BDD · Clarify](01-behavior.md) | SCN, Q |
| 명세 | [SDD](02-requirements.md) | REQ |
| 도메인 | [DDD](03-domain.md) | DOM |
| 기술 설계 | [시스템·데이터·API·UX/UI 설계](06-design.md) | 문서 참조 ID |
| 구현 계획 | [작업 분해 및 의존성](07-implementation-plan.md) | 실행 메타데이터 |
| 검증 | [BDD · TDD](04-verification.md) | CHK |
| 평가 | [EDD](05-evaluation.md) | EVAL |

기술 설계와 구현 계획은 요청에 필요한 부분만 작성합니다. 구현 계획의 Task는 실행 메타데이터이며 업무 모델의 별도 레코드 체계를 만들지 않습니다. 모든 업무 레코드의 `sources`와 `links`는 `model.json`에서 관리합니다. 관계 그래프는 `dd-agent graph`로 조회 시 계산하며 별도 그래프 파일을 유지하지 않습니다. `dd-agent check`는 구조 검사를 담당합니다. 검증 통과가 업무 의미의 정확성을 증명하지는 않습니다.
