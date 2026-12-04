# Behavior Clarify

BDD 기반의 요구사항 도출 전 명확화 단계. SDD Clarify가 명세의 불확실성을 다룬다면 이 단계는 사용자 목적, 업무 행위 및 결과의 불확실성을 다룬다.

## 입력과 처리

입력은 사용자 요청, 기존 시나리오, 업무 자료, 기존 시스템 관찰 결과다.

1. 행위자, 목적, 시작 조건 및 관찰 가능한 성공 결과를 식별한다.
2. 정상 경로, 대안 경로, 실패·취소·복구, 권한 및 업무 상태 전이를 탐색한다.
3. 시나리오 간 모순, 누락, 도달 불가능한 상태, 모호한 용어를 탐지한다.
4. 기존 근거로 답할 수 있는 내용은 AI가 해결하고 근거와 가정을 기록한다.
5. 업무 의미가 바뀌거나 근거로 판단할 수 없는 쟁점만 HITL 질문으로 묶는다.
6. 사용자 목적 및 시나리오를 버전화하고 요구사항과 인수 검사에 연결한다.

## 상태 및 산출물

Clarification: id, scenario_id, question, evidence_refs, options, proposed_default, impact, status, resolution.

Scenario: id, goal_id, actor, preconditions, trigger, transitions, expected_outcomes, alternative_paths, source_refs, version.

상태 후보: DRAFT → CLARIFYING → READY / BLOCKED. 근거 부족으로 차단된 시나리오만 대기하고 독립적으로 진행 가능한 작업은 유지한다. 가정을 확정된 사실로 기록하지 않는다.

READY 조건: 목적과 결과가 관찰 가능하고 필수 업무 조건이 명시되며 해결되지 않은 중대한 모순이 없다. 시나리오 변경 시 연결된 요구사항·작업·테스트를 재평가한다. 이는 설계안이며 자동 판정 구현은 후속 작업이다.
