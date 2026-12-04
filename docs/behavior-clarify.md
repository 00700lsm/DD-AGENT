# Business Context & Behavior Clarify (Phase 1)

프로젝트마다 자유로운 이름으로 `dd-agent init MyProject --requirements <파일>` 또는 기존 프로젝트에서 `dd-agent init --here`를 실행한다. 코딩 AI에게 DD Business Discovery Skill을 읽고 업무 맥락을 정의하도록 요청한다.

## 출처 → 행위 → 명세
- 출처 정본: `.dd-agent/manifest.json` 및 `.dd-agent/sources/` (SRC ID)
- 관계/상태 정본: `docs/dd/model.json` (BUS, GOAL, SCN, REQ, RULE, DOM, CHK, EVAL, Q)
- 사람이 검토할 설명: `docs/dd/00-...05-...md`
- 기계적 조회: `dd-agent check` (구조), `dd-agent graph` (메모리 계산)

시나리오와 기능의 연결은 ID를 통해서만 관리하며, 문서마다 독립 그래프를 만들지 않는다. 사용자 시나리오의 모호성은 Clarify로 다루고 근거 없는 업무 판단은 자동 확정하지 않는다.

## 실행 제어와 분리
BDD는 무엇을 달성해야 하는지 정의한다. 개발 Flow/FSM은 어떻게 실행하는지 제어한다. 작업 간 순서가 생길 때만 DAG를 사용한다.

## 현재 제약
CLI는 정본의 구조와 출처를 검증할 뿐 자동 의미 판정·AI 분석·업무 전이 모델 추론·개발 실행은 하지 않는다.
