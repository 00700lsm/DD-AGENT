# DD-AGENT 설계 배경 및 의사결정 이력

작성 기준: 2026-12-04. 이 문서는 사용자와의 설계 논의를 정리한 **설계 결정 기록**이다. Git 커밋은 코드 변경의 증거이고, 아래 설계 이유와 방향은 대화에서 합의된 판단을 설명한다.

## 1. 왜 DD-AGENT인가?

DD는 한 가지 방법론의 약자가 아니라 **Development 관점의 여러 *Driven Development***를 조합해 사용하는 이름이다. BDD·SDD·DDD·TDD·EDD가 서로 대체 관계라는 뜻은 아니다. 각 방법론에서 필요한 관점을 가져와 **업무의 의도부터 구현 및 평가까지 같은 맥락으로 연결하는 개발 하네스**가 목적이다.

- BDD (Behavior-Driven Development): 업무 목적, 행위자, 사용자 시나리오와 관찰 가능한 결과. DD-AGENT의 우선적 출발점.
- SDD (Specification-Driven Development): 시나리오에서 기능·제약·명세 도출. 독립 비기능 요구도 출처와 함께 수용.
- DDD (Domain-Driven Design): 업무 책임과 용어, 도메인 경계 및 불변조건. BDD와 상호 보완.
- TDD (Test-Driven Development): 구현의 단위·회귀 검증.
- EDD (Evaluation-Driven Development, 이 프로젝트에서 사용하는 명칭): 사용자 의도 보존과 하네스 효율·비용 등을 비교 평가. 보편적으로 단일한 표준이 확립된 공식 개발 방법론으로 주장하지 않는다.

**AGENT**는 이를 실행하는 코딩 AI와 하네스의 자동화 역할을 뜻한다. 모든 DD마다 별도의 에이전트를 하나씩 만들어야 한다는 뜻은 아니다.

## 2. 문제 인식: 기능 나열만으로는 업무를 복원하기 어렵다

기능 중심 요구사항의 단순 나열(예: 사업 등록, 예산 등록, 승인, 정산)은 **왜 업무가 존재하는지, 누구의 책임인지, 어떤 순서와 조건으로 연결되는지**를 충분히 설명하지 못한다.

따라서 요구사항 작성 이전에 업무 맥락(Business Context)과 사용자 목적을 명확히 하고, BDD의 행동 시나리오를 통해 기능을 도출한다. Given/When/Then은 시나리오의 한 가지 표현 방식이며, 업무 정의의 전부가 아니다. 업무 용어·책임·생명주기·상태·예외·복구·불변조건을 함께 모델링한다. 기존 요구사항 문서를 입력받으면 Skill이 초안을 작성하고, 확정할 근거가 없는 사항은 Behavior Clarify에서 인간에게 질문한다.

## 3. 결정의 진화

| 시기/버전 | 설계 방향 | 변경 이유 |
|---|---|---|
| 초기 구상 (v0.1.0) | Behavior / Requirement / Execution의 세 가지 그래프를 개념적으로 구분 | 사용자 행위, 요구사항 추적, 개발 작업 의존성을 혼동하지 않기 위해 |
| v0.2.0 | 문서와 Skill 기반 Business Discovery 초기화 | DD 용어를 몰라도 업무 문서를 읽어 시작할 수 있게 하기 위해 |
| v0.3.0 | 임의의 애플리케이션 프로젝트에 DD-AGENT를 주입 | 하네스 저장소와 실제 프로젝트를 분리하기 위해 |
| **v0.4.0** | **단일 구조화 정본 + 필요 시 계산되는 관계 그래프 + 단순 개발 Flow/FSM** | 여러 그래프/상태 시스템을 별도 저장하면 동기화와 검증 부담이 증가하기 때문에 |
| v0.5.0 | 일회성 실행 진입점 제공 | 사전 설치 없이 프로젝트 초기화하기 위해 |

위 버전은 설계 흐름의 관찰 지점이다. 이력만으로 각 기능이 구현됐다고 해석하면 안 된다. 특히 **FSM 실행 엔진은 현재 미구현**이다.

## 4. 현재 설계 결정: 정본·그래프·FSM의 책임을 분리

### 4.1 정본: 구조화된 레코드

대상 프로젝트의 \`docs/dd/model.json\`이 업무(BUS), 목적(GOAL), 시나리오(SCN), 요구사항(REQ), 규칙(RULE), 도메인(DOM), 검사(CHK), 평가(EVAL), 질문(Q)의 ID·상태·출처·관계를 보관한다. \`docs/dd/*.md\`는 사람이 읽고 검토하는 설명과 제안이다.

### 4.2 그래프: 필요할 때 계산하는 관점

BDD/Requirement Graph를 각각 독립적인 영속화 시스템으로 만들지 않는다. \`dd-agent graph\`는 모델의 참조 관계를 **조회 시 계산**한다. 향후 역참조 변경 영향 탐색도 같은 정본에서 수행한다. 별도 온톨로지·그래프 DB·일별 이력 그래프는 초기 필수 요소가 아니다.

### 4.3 FSM: 개발 실행의 상태를 관리

개발 과정의 외부 흐름은 \`Route → Implement → Verify → Record\`로 단순화하고, 작업 단위 상태는 \`PENDING → RUNNING → VERIFYING → DONE | FAILED | BLOCKED\` 형태의 **단일 FSM 설계**로 통제한다. 이는 실행 제어를 위한 개념이며, 업무 지식의 영속 저장소는 아니다.

**업무 상태**(예: 임시 등록→승인→집행)는 개별 BDD/도메인의 내용이고, **개발 실행 상태**(예: RUNNING→VERIFYING)는 하네스 내부 상태다. 양자를 혼합하지 않는다. 여러 작업 사이에 선후 의존성이 있을 때만 작업 DAG를 계산한다.

### 4.4 검증과 변경

AI가 의미적 충돌을 분석할 수 있어도 완료와 Merge 허용은 테스트 근거, 시나리오 버전, 최신 통합 SHA에 연결하는 코드를 통해 판정하는 것이 목표다. **의미 검증은 구조 검사보다 어렵다.** 현재 \`dd-agent check\`는 구조 검사만 지원한다.

## 5. agentic-core에서 참고한 점

참조 저장소: [jongsaaa/agentic-core](https://github.com/jongsaaa/agentic-core). 이 프로젝트는 아이디어와 구조를 참고한 것이며 코드를 그대로 복제했다는 뜻은 아니다.

### 5.1 실제 구조 변경 이력

1. [v6.11.0 — 2026-09-09 KST](https://github.com/jongsaaa/agentic-core/commit/41dccf22abe93ec4f66941b347248b23e7e270ae): 작업 이력·인과관계의 지식 그래프 도입 (\`.knowledge/nodes.jsonl\`, \`edges.jsonl\`, 그래프 도구).
2. [v7.0.0 — 2026-09-12 KST](https://github.com/jongsaaa/agentic-core/commit/89f3b47233aae742bbf9e57c218f35546f6c511c): 전역·프로젝트 온톨로지 중심으로 Core를 축소하려고 시도.
3. [v8.0.0 — 2026-10-07 KST](https://github.com/jongsaaa/agentic-core/commit/7b4871ae4aa001ff751f3c233de7ff2112e60307): 지식 그래프 엔진과 \`.knowledge\` 기록·경험/학습 루프를 제거하고 설계 문서 관리 중심으로 축소.
4. [v9.0.0 — 2026-10-25 KST](https://github.com/jongsaaa/agentic-core/commit/af9fc624f6c6d6d3b894d2552e2429665f494b79): 기존 Skill들을 Flow로 통합하여 Core가 흐름과 이력 중심으로 작동하도록 변경.
5. [v9.16.0 — 2026-11-01 KST](https://github.com/jongsaaa/agentic-core/commit/60b616971e7b9bb25e3eb3fbc577b22cae8581d1): Flow마다 중복된 상태공간 모델·자체 시험·검열기 및 분산 템플릿의 과도한 복잡성을 명시하고 제거.

**교훈:** 그래프라는 알고리즘 자체가 실패했다기보다, 지식·실행·이력을 각각 중복 모델로 보유하거나 Flow마다 상태 엔진을 두는 것이 관리 비용을 키웠다. 현재 agentic-core도 코드 의존성·변경 영향 분석에는 그래프 알고리즘을 사용한다.

### 5.2 DD-AGENT에서 채택하거나 제한한 요소

| 참고 요소 | DD-AGENT의 선택 |
|---|---|
| 상황별 Flow 및 선택적 규칙 읽기 | 채택 계획. 거대한 Skill 하나에 모든 실행 규칙을 넣지 않기 |
| 템플릿과 실행 규칙, 기계 검증을 분리 | 채택 방향. 현재 템플릿·Skill·일부 Python 검사 존재 |
| 검증 근거/변경 영향 추적 | 채택 계획. 모델 ID→CHK 및 SHA 연계·역참조 강화 필요 |
| 워크트리 병렬 개발과 Rebase 재검증 | 후속 구현 계획 |
| Golden Evaluation·지속 개선 | EDD 평가 루프로 응용할 계획 |
| 전역·프로젝트 지식 그래프의 상시 영속화 | **초기 도입하지 않음** |
| Flow별 별도 상태공간 모델·테스트 엔진 | **도입하지 않음**. 단일 실행 FSM을 제안 |

agentic-core가 주로 **개발자의 행위를 제어하는 Flow**를 다룬다면, DD-AGENT는 **사용자 업무 의미(BDD)를 정본에 보존하고 이를 만족하도록 개발 Flow를 제어**하는 것이 차별점이다.

## 6. 실제 구현 상태 (v0.5.0 기준)

| 구성 | 실제 상태 |
|---|---|
| 초기화·Skill 복사·문서 템플릿 | 구현 |
| 근거 스냅샷·해시·ID 기본 검사 | 구현 |
| 단일 정본 \`model.json\` 및 관계 조회 | 기본 구현 |
| Business Context와 BDD 자동 의미 해석 | Skill 설명만 있음. CLI 자체는 미구현 |
| SDD 자동 요구사항 도출 | 미구현 |
| DDD 경계/불변조건 자동 도출 및 검사 | 미구현 |
| TDD 실행·테스트 생성 자동화 | 미구현 |
| EDD 측정·Golden Eval 실행 | 미구현 |
| FSM 개발 실행 엔진·작업 DAG·병렬 통합 | 미구현 |

따라서 **다른 DD들이 아예 반영되지 않은 것은 아니다. 현재는 역할/템플릿/참조 설계까지만 반영**됐고, 실행기는 다음 Phase에서 순차 구현할 예정이다.

## 7. 다음 단계

1. Phase 1: Behavior Clarify와 사용자 승인/재개, ID 기반 검증 강화
2. Phase 2: SCN→REQ·DOM 변경 영향 추적 및 명세/불변조건 검증
3. Phase 3: 단일 실행 FSM 및 Route→Implement→Verify→Record
4. Phase 4: 작업 DAG 선택적 적용·Worktree·Reconciliation
5. Phase 5: Golden Eval·EDD 지표로 단순화의 이득 측정

새 구조를 도입할 때는 이전 구조로 해결할 수 없는 재현 가능한 문제와 EDD 측정 근거를 우선 요구한다.

## 8. 관련 결정 이력

- [히스토리 운영 원칙 및 전체 색인](history/README.md)
- [2026-12-04 · 모든 DD-AGENT 논의 기록 정책과 개발 우선순위](history/2026-12-04-history-policy-and-next-steps.md)

- [2026-12-04 · FSM, 지식 그래프, 온톨로지의 역할 분리](history/2026-12-04-fsm-knowledge-graph-ontology.md) — 데이터 정본/의미 모델/개발 실행의 경계와 미구현 후속 검증 항목.
