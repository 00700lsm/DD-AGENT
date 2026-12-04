# DD-AGENT

**Behavior-first AI Coding Harness** · v0.1.0

사용자 의도를 시나리오로 명확히 하고, 요구사항과 코드로 변환하는 과정에서 의미 손실을 최소화하는 AI 코딩 하네스 연구 프로젝트.

> 개발은 낙관적으로, 통합은 보수적으로, 검증은 결정론적으로.

## 전체 아키텍처

```mermaid
flowchart TD
    A["사용자 목적 / Intent"] --> B["Behavior Clarify / BDD"]
    B -->|"업무 의미가 불명확함"| U["HITL: 필요한 질문만"]
    U --> B
    B --> C["Behavior Graph / 시나리오"]
    C --> D["Requirement Graph / SDD"]
    D --> E["도메인 및 작업 분해 / DDD"]
    E --> F["Execution Graph / DAG"]
    F --> G1["Agent A / TDD"]
    F --> G2["Agent B / TDD"]
    F --> G3["Agent C / TDD"]
    G1 --> H["Merge Queue / 최신 기준 Rebase"]
    G2 --> H
    G3 --> H
    H --> I["AI Reconciliation / 의미적 충돌 조정"]
    I --> J["통합 검증 / BDD · TDD"]
    C -. "행위 기준" .-> J
    J -->|"PASS"| K["Merge & Record"]
    J -->|"FAIL / 제한된 재시도"| I
    I -->|"업무 판단 불가"| V["HITL / 통합 결정"]
    V --> I
    K --> L["EDD / 품질 및 효율 평가"]
```

## 그래프의 역할

```mermaid
flowchart LR
    B["Behavior Graph<br/>목적 · 행위 · 상태 · 결과"]
    R["Requirement Graph<br/>요구사항 · 규칙 · 검사"]
    E["Execution Graph<br/>작업 DAG · 실행 상태 머신"]
    B -->|"도출 · 추적"| R
    R -->|"작업 분해"| E
    E -. "검증 증거" .-> B
```

| 방법론 | 역할 |
|---|---|
| BDD | 사용자 의도와 행위 정의 및 최종 검증 |
| SDD | 요구사항과 제약조건 도출 |
| DDD | 도메인 경계 및 불변조건 |
| TDD | 구현 로직과 회귀 검증 |
| EDD | 의도 보존, 충돌 해결, 비용 및 품질 평가 |

Contract-first는 일률적으로 강제하지 않는다. 기존 계약과 불변조건은 유지하고 병렬 개발 결과를 통합 시 검증한다. 온톨로지와 그래프 DB는 초기 필수 요소가 아니다.

## 프로젝트 상태

초기 설계 단계. 실행 엔진은 아직 구현하지 않았다.

- [아키텍처](docs/architecture.md)
- [Behavior Clarify](docs/behavior-clarify.md)
- [버전 및 커밋 정책](docs/versioning.md)
- [로드맵](docs/roadmap.md)
- [변경 이력](CHANGELOG.md)
