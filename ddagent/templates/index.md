# DD 프로젝트 문서 인덱스

처음 사용하는 사람은 **원하는 프로그램과 실제 업무를 설명하는 것만** 하면 됩니다.
AI는 [업무 정의](00-business-context.md)부터 시작하며, 기능을 먼저 나열하지 않습니다.

| 계층 | ID | 문서 | 상위 근거 |
|---|---|---|---|
| 출처 | SRC-* | [출처 대장](source-index.md) | 요구사항 문서 |
| 업무 | BUS-001, GOAL-001 | [업무 정의](00-business-context.md) | SRC-* |
| BDD | SCN-* | [시나리오 및 Clarify](01-behavior.md) | BUS, GOAL, SRC |
| SDD | REQ-* | [요구사항](02-requirements.md) | SCN, SRC |
| DDD | DOM-* | [도메인](03-domain.md) | BUS, SCN, REQ |
| 검증 | CHK-* | [검증 계획](04-verification.md) | SCN, REQ |
| EDD | EVAL-* | [평가](05-evaluation.md) | GOAL, CHK |

## 연결 원칙
SRC → BUS/GOAL → SCN → REQ → DOM/CHK → EVAL.

- 각 문서의 ID와 관련 문서 링크를 유지하세요.
- 시나리오를 변경하면 REQ, DOM, CHK의 영향 여부를 재검토하세요.
- 의미를 추론했다면 INFERRED, 확인할 수 없다면 OPEN으로 기록하세요.
- 규제, 비기능, 보안 등은 독립된 SRC에서 REQ로 직접 파생될 수 있습니다.
