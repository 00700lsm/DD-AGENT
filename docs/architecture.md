# DD-AGENT 아키텍처

2026-12-04 설계 결정: **단일 구조화 정본 + 필요 시 관계 탐색 + 단순 Flow/FSM**.

자세한 결정 배경과 변경 이력은 [설계 결정 기록](design-history.md), 각 DD의 실제 구현 범위는 [구현 현황](dd-implementation-status.md)을 참조한다.

**상태 머신은 개발 실행 상태를 제어하는 미래 구현 방식이며, 전체 업무 지식의 저장 구조는 아니다.** 저장 구조는 단일 model.json 레코드와 ID 참조를 유지한다.

## 목표 및 책임 계층

Business Context와 BDD는 사용자 목적·업무 시나리오를 정의한다. SDD는 요구사항을, DDD는 업무 책임과 불변조건을 도출한다. TDD는 구현을 검증하고 EDD는 하네스가 의도를 얼마나 보존했는지 측정한다.

## 데이터 단일 정본 (SSOT)

- 대상 프로젝트 `docs/dd/model.json`이 BUS/GOAL/SCN/REQ/RULE/DOM/CHK/EVAL/Q 레코드, 상태, 출처 및 관계의 **기계 판독 가능한 정본**이다.
- `docs/dd/*.md`는 사람이 이해·수정 제안·검토하기 위한 표현과 상세 설명이다. **동일한 관계를 독립적인 또 하나의 정본으로 관리하지 않는다.** 변경된 내용을 확인한 뒤 model.json의 ID와 관계에도 반영한다. MD의 자유 서술은 별도로 유지할 수 있다.
- `SRC-*` 출처는 원본 스냅샷 `.dd-agent/sources/`와 manifest에서 관리한다. 레코드는 `sources: ["SRC-001"]`로 연결한다.
- 레코드는 `{id,title,status,sources,links,data}`, 관계는 `{relation,target}` 형태. `data`에는 각 레코드 고유 속성을 둔다.
- `dd-agent check`는 중복·유실 ID, 누락된 SRC, 잘못된 관계 등 **구조**를 검사한다. 의미적 완전성은 증명하지 않는다.

## Graph는 계산 결과이지 영속화 정본이 아님

`dd-agent graph`는 model.json에서 `nodes`와 `edges`를 **조회 시 메모리에서 계산**해 JSON으로 출력한다. 별도의 graph.json, 그래프 DB 또는 온톨로지 엔진을 설치하지 않는다.

- Behavior 관점: GOAL·BUS·SCN·Q·RULE 필터링(향후)
- Requirement 관점: SCN→REQ→DOM/CHK 추적(향후)
- 변경 영향: 역참조·전이 탐색(향후)

현재 graph 명령은 전체 관계를 계산하는 최소 구현이다. 변경 영향 전파 및 업무 상태 추론은 아직 구현되지 않았다.

## 단일 Skill 개발 흐름

현재 `/dd start`에서 Route → Implement → Verify → Record를 안내한다. BDD·SDD·DDD·TDD·EDD는 내부 규칙이다. 상태 확인은 Route에서 읽기 전용으로 처리하고, Verify는 실제 가능한 검사를 실행하도록 안내하며 Record는 증거와 EDD를 기록한다. 관리 CLI는 별개다.

## 방법론 계약과 절차

상위 실행 흐름은 Route → Implement → Verify → Record 하나만 유지한다. BDD·SDD·DDD·TDD·EDD는 ddagent/templates/methods/<id>/의 method.json과 procedure.md로 정의한다.

- method.json: 목적, 적용 조건, Flow 위치, 단계별 입력·출력, 완료 조건, 피드백 경로를 선언한다.
- procedure.md: 질문 방식, 분석 순서, 판단 기준과 주의사항을 설명한다.
- 공통 검증기는 계약의 구조와 필수 필드만 검사한다. 업무 의미나 AI 판단의 정답을 증명하지 않는다.
- 기존 docs/dd/*.md는 업무 문서 산출물 템플릿으로 재사용한다.
- 방법론 단계는 재사용 가능한 절차이지 별도 FSM이나 독립 실행기가 아니다. 모든 방법론을 순서대로 강제하지 않는다.

## 코드 기반 Flow/FSM (향후)

고정 실행 흐름: `Route → Implement → Verify → Record`.

각 작업의 상태: `PENDING → RUNNING → VERIFYING → DONE | FAILED | BLOCKED`. 개발 실행 상태와 사용자 업무 상태는 별개다. **작업 간 선후 관계가 필요한 경우에만 DAG를 계산**하고, 단순 작업은 순차 Flow를 사용한다.

계층 간 규칙, 실행 결과, 검증 증거는 ID와 commit SHA로 연결하되 작업별 그래프 사본이나 독립적인 상태 정본을 만들지 않는다. 신뢰할 수 없는 테스트 결과나 오래된 SHA로는 Merge를 허용하지 않는다.

## Phase 1 사용법

`dd-agent init MyProject --requirements requirements.md` 또는 `dd-agent init --here`로 자료 및 Skill을 주입한다. 외부 코딩 AI가 Skill에 따라 원문을 해석하고, 업무 정의/BDD 시나리오를 작성한다. 사용자 검토 후 구조화된 model.json에 반영한다. AI 자동 업무 분석, 상태 머신, Merge Queue는 후속 단계다.

## 복잡성 통제

agentic-core의 그래프/상태 모델 축소 사례를 참고한다. 새 그래프 저장소, Flow마다 독립 FSM, 중복 검증기를 도입하려면 현 구조로 해결할 수 없는 실제 실패 사례 및 EDD 근거가 필요하다.
