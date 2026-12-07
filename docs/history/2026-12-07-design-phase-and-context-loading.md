# 2026-12-07 · Route 유지, 기술 설계 단계와 선택적 컨텍스트 로딩

## 배경

BDD → SDD → DDD를 거쳐도 실제 구현에는 시스템 아키텍처, 데이터베이스, API 계약, UX/UI, 인프라와 보안 설계가 더 필요하다. 설계 문서가 늘어날수록 모든 문서를 매 작업마다 AI 프롬프트에 넣게 될 가능성도 함께 커진다.

## 결정

- 최상위 Flow는 기존 Route → Implement → Verify → Record를 유지한다. 설계 영역을 최상위 Flow 단계로 추가하지 않는다.
- Route에서 BDD·SDD·DDD 이후 필요한 기술·경험 설계를 선택적으로 수행한다. 이를 DES(System Design) 방법론 계약으로 정의한다.
- DES 산출물은 docs/dd/06-design.md 하나에 둔다. Architecture, Data/Database, API/Contract, UX/UI, Infrastructure/Operations, Security 영역 중 요청에 해당하는 부분만 작성한다. 나머지는 N/A와 사유를 남긴다.
- Route에서 Design Readiness를 검토한다. 모든 항목을 채우는 것이 아니라 현재 구현 범위의 구성 요소, 데이터 변경, 인터페이스, 사용자 행동이 충분히 명확한지 판단한다.
- 다중 컴포넌트 구현은 Implement에서 docs/dd/07-implementation-plan.md로 작업을 분해한다. Task는 실행 메타데이터이며 model.json에 별도 업무 레코드 체계를 만들지 않는다. DAG는 실제 의존 관계가 있을 때만 사용한다.
- 기존 방법론과 설계 문서는 분리해 유지한다. TDD는 구현 과정의 테스트 우선 루프이고 Verify는 실제 인수·회귀 검증을 담당한다. EDD는 Verify를 대체하지 않고 Record에서 결과와 개발 효과를 평가한다.

## 컨텍스트 로딩 결정

- 문서 전체를 한꺼번에 참조하지 않는다.
- AGENTS.md, Skill, 현재 Flow 지침, docs/dd/index.md를 먼저 읽고, 요청과 관련된 ID 및 파일을 식별한다.
- 관련 문서의 필요한 절과 모델 레코드만 읽는다. 전체 model.json과 모든 출처 스냅샷을 프롬프트에 덤프하지 않는다.
- dd-agent graph에 --focus ID와 --depth 옵션을 추가해 관련 관계의 제한된 하위 그래프를 조회한다. 기존 전체 그래프 출력은 호환성을 위해 유지한다.
- 출처 스냅샷은 구체적인 주장이나 규칙을 확인할 때만 필요한 부분을 읽는다. 충돌이나 영향 범위가 드러날 때만 탐색 범위를 넓힌다.

## 영향 범위

- 새 방법론: methods/des/method.json, procedure.md
- 새 프로젝트 문서: docs/dd/06-design.md, docs/dd/07-implementation-plan.md
- Flow: Route에서 DES와 설계 준비도 검토, Implement에서 작업 계획 생성
- CLI: dd-agent graph --focus <ID> --depth <N>
- 기존 Route → Implement → Verify → Record, 단일 model.json, 기존 BDD/SDD/DDD/TDD/EDD 계약은 유지

## 구현 상태

이 브랜치에서 설계 계약, 문서 템플릿, Skill 지침, 그래프 부분 조회와 관련 테스트를 반영했다. CI 검증은 PR 생성 후 수행한다. 실제 프로젝트에서 설계 준비도와 컨텍스트 선택 품질을 검증하는 작업은 후속 과제로 남긴다.

## 보류

- 별도 DB 설계 문서와 UX/UI 산출물을 모든 프로젝트에 강제하지 않는다. 현재는 06-design.md 내 선택적 섹션으로 관리한다.
- 별도 그래프 DB, 온톨로지 엔진, 신규 업무 레코드 타입을 추가하지 않는다.
- 자동 Task FSM, DAG 실행기, Worktree 병렬 실행기는 이번 범위에 포함하지 않는다.
