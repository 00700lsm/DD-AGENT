# DD-AGENT

**Business-context & Behavior-first AI Coding Harness** · v0.2.0

사용자 목적과 실제 업무를 먼저 이해한 뒤, 사용자 행위를 중심으로 요구사항과 구현을 도출하는 AI 개발 하네스.

> 개발은 낙관적으로, 통합은 보수적으로, 검증은 결정론적으로.

## 처음 시작하기

BDD·SDD·DDD를 몰라도 됩니다. 기존 요구사항 문서를 준비하고 아래 명령만 사용하세요.

```bash
# DD-AGENT 저장소에서 1회 설치
python -m pip install -e .

# 개발할 프로젝트 폴더에서 실행
dd-agent init --requirements ./requirements.md
# 여러 파일 동시 등록
dd-agent init --requirements ./requirements.md ./rules.pdf ./workflow.docx
# PDF / DOCX를 쓴다면 최초 1회
python -m pip install -e '.[documents]'

# 등록 상태 및 무결성 검사
dd-agent status
dd-agent check
```

`.md`, `.txt`, `.rst`는 기본 지원하며 PDF/DOCX는 추가 의존성을 설치하면 텍스트를 추출합니다. 스캔 기반 PDF는 텍스트 추출이 불가능할 수 있습니다.

설치 후 코딩 AI에 **“DD Business Discovery Skill을 읽고 등록된 요구사항에서 업무를 정의하고 BDD 시나리오를 작성해줘”**라고 요청하면 됩니다. `AGENTS.md`와 호스트별 Skill이 필요한 자료와 문서를 안내합니다.

*Phase 1에서는 CLI가 LLM을 직접 호출하거나 모델을 학습시키지 않습니다.* 원문을 보존하고 구조와 참조를 구성한 다음, 코딩 AI가 Skill에 따라 맥락을 해석하는 방식입니다.

## 전체 구조

```mermaid
flowchart TD
    S["요구사항 문서 · 업무 자료"] --> I["dd-agent init"]
    I --> P["출처 SRC-* 및 원문 스냅샷"]
    I --> K["DD Business Discovery Skill"]
    P --> K
    K --> B["Business Context · BUS/GOAL"]
    B --> C["Behavior Clarify · BDD"]
    C -->|"중요한 업무 의미 불명확"| H["HITL · 필요한 질문만"]
    H --> C
    C --> BG["Behavior Graph · SCN-*"]
    BG --> R["Requirement Graph · SDD · REQ-*"]
    R --> D["DDD · 도메인 경계"]
    D --> X["Execution Graph · 작업 DAG"]
    X --> A1["Agent A · TDD"]
    X --> A2["Agent B · TDD"]
    A1 --> M["Rebase + AI Reconciliation"]
    A2 --> M
    M --> V["BDD 인수 검증 · 회귀 검증"]
    BG -. "업무 기준" .-> V
    V -->|"PASS"| L["Merge & Record"]
    L --> E["EDD · 평가 및 개선"]
```

## 서로 참조하는 산출물

```mermaid
flowchart LR
    SRC["SRC · 원문 근거"] --> BUS["BUS/GOAL · 업무 정의"]
    BUS --> SCN["SCN · BDD 시나리오"]
    SCN --> REQ["REQ · SDD 요구사항"]
    REQ --> DOM["DOM · 도메인 책임"]
    REQ --> CHK["CHK · 테스트"]
    CHK --> EVAL["EVAL · 평가"]
    SCN --> CHK
```

`dd-agent init`는 대상 프로젝트에 다음을 생성합니다.

- `docs/dd/index.md` — 문서 연결 지도
- `docs/dd/source-index.md` — SRC-* 근거 대장
- `docs/dd/00-business-context.md` — 업무 목적·용어·역할·생명주기
- `docs/dd/01-behavior.md` — BDD 시나리오, Behavior Clarify
- `docs/dd/02-requirements.md` — SDD 기능·비기능 요구사항
- `docs/dd/03-domain.md` — DDD 도메인 책임 및 불변조건
- `docs/dd/04-verification.md` — TDD·BDD 검증
- `docs/dd/05-evaluation.md` — EDD 성능 및 효율 평가
- `.agents/skills/`, `.claude/skills/`, `.cursor/skills/` — 동일 Skill의 호스트별 사본

원문 스냅샷은 `.dd-agent/sources/`에 저장하며 기본적으로 Git 추적에서 제외됩니다. 기존 문서를 다시 초기화해도 덮어쓰지 않습니다. 생성된 `docs/dd/` 문서를 커밋하기 전에 기밀 정보 포함 여부를 확인하세요.

## 구현 현황

| 기능 | v0.2.0 |
|---|---|
| 원문 등록, 텍스트 추출, 해시 검증 | 구현 |
| Skill 배포 및 연결 문서 템플릿 생성 | 구현 |
| AI에 의한 문서 해석 | Skill 기반, 외부 AI 실행 필요 |
| Business Context 및 BDD 내용 자동 완성 | CLI 미구현 |
| Behavior Graph 자동 상태 추론 | 미구현 |
| 작업 DAG·병렬 개발·의미적 충돌 조정 | 설계 단계 |
| EDD 자동 평가 | 설계 단계 |

Contract-first를 모든 작업에 선행 강제하지 않습니다. 기존 제약과 계약은 존중하고, 병렬 개발 후 통합 시 의미적 충돌을 검증하는 방향을 연구합니다. 온톨로지나 그래프 DB는 초기 필수가 아닙니다.

[설계](docs/architecture.md) · [Behavior Clarify](docs/behavior-clarify.md) · [로드맵](docs/roadmap.md) · [버전 규칙](docs/versioning.md) · [변경 이력](CHANGELOG.md)
