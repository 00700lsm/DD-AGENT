# 초기 아키텍처

2026-12-04 설계 초안. 구현 언어와 영속화 기술은 미결정.

## 목적 및 방법론

사용자 목적과 행위 시나리오를 정본으로 삼아 기능 나열에서 발생하는 맥락 손실을 줄인다. BDD는 출발점이자 최종 검증 기준이며 SDD, DDD, TDD, EDD는 이를 보조한다. 보안·비기능 요구사항 등 시나리오 외 출처도 명시한다.

## 그래프와 레코드

- Behavior Graph: 목적, 행위자, 업무 상태, 이벤트, 조건, 관찰 가능한 결과, 예외.
- Requirement Graph: 시나리오와 요구사항·업무 규칙·작업·검사 간 다대다 추적 관계.
- Execution Graph: 작업 의존성 DAG와 개별 시도의 상태 머신. 업무 상태와 분리한다.

초기에는 타입 지정 레코드와 ID 참조를 사용한다. 온톨로지나 그래프 DB는 필수 전제가 아니다.

레코드 후보: Goal, Scenario, BehaviorTransition, Clarification, Requirement, TaskSpec, Attempt, ChangeSet, Conflict, CheckResult, IntegrationRecord. ID, 버전, 출처 및 관련 참조를 부여한다.

## 실행 및 정합성

Behavior Clarify → 시나리오 확정 → 요구사항 도출 → 작업 분해. 개별 작업은 Route → Implement → Verify → Record를 기본 후보로 한다. 독립 작업은 병렬 실행하고 통합은 Merge Queue에서 직렬화한다.

Contract-first는 일률적으로 강제하지 않되 기존 계약과 불변조건을 존중한다. Git의 텍스트 충돌 여부와 별개로 AI가 API·DB·업무 규칙의 의미적 불일치를 분석하고 수정안을 제시한다. 이미 적용된 DB 마이그레이션은 변경하지 않고 후속 마이그레이션으로 조정한다.

하네스는 최신 main과 통합 후보 SHA에 검증 결과를 고정한다. main 변경 시 재검증한다. 필수 검사 누락·실패·식별자 불일치는 완료를 차단한다. 재시도와 비용에는 상한을 두고 근거 부족이나 업무적 결정은 HITL로 승격한다. AI의 판단과 테스트는 의미적 완전성의 증명이 아니다.

## 평가

엄격한 Contract-first 대비 낙관적 병렬 개발의 전체 시간, HITL 시간, 충돌 탐지율, 오조정률, 회귀율, 재작업 및 비용을 동일 과제로 비교한다. 실제 우위는 미검증 상태다.
