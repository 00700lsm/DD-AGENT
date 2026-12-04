# DD-AGENT

**Business-context & Behavior-first AI Coding Harness** · v0.3.0

사용자 목적과 실제 업무를 먼저 이해한 뒤, 사용자 행위를 중심으로 요구사항과 구현을 도출하는 AI 개발 하네스.

> 개발은 낙관적으로, 통합은 보수적으로, 검증은 결정론적으로.

## 바로 시작하기 — Spec Kit처럼

**DD-AGENT 저장소를 직접 클론할 필요가 없습니다. 프로젝트 이름도 자유롭습니다.**
[uv](https://docs.astral.sh/uv/)가 설치되어 있다면 단일 명령으로 실행할 수 있습니다.

### 1. 새 프로젝트 생성 + DD-AGENT 적용

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject
```

`MyProject/` 폴더를 새로 만들고 그 안에 `README.md`, `docs/dd/`, `AGENTS.md`와 코딩 AI용 Skill을 설치합니다. 애플리케이션의 구현 언어나 소스 코드는 강제하지 않습니다.

### 2. 이미 있는 프로젝트에 적용

```bash
cd MyExistingProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here
```

`dd-agent init .`도 가능합니다. 기존 프로젝트의 소스와 README, 사람이 편집한 DD 문서는 덮어쓰지 않습니다.

### 3. 요구사항 문서도 함께 등록

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject --requirements ./requirements.md
```

`--requirements` 경로는 **명령을 실행하는 현재 폴더 기준**입니다. MD, TXT, RST 문서를 기본 지원하고 PDF/DOCX는 문서 확장 의존성이 필요합니다.

```bash
uvx --from 'git+https://github.com/00700lsm/DD-AGENT.git[documents]' dd-agent init MyProject --requirements ./requirements.pdf
```

스캔 기반 PDF는 별도 텍스트 추출이 필요할 수 있습니다. `--ai cursor` / `--ai claude` / `--ai generic` / `--ai all`로 Skill 대상도 선택할 수 있습니다(기본값 `all`).

자주 사용할 경우 선택적으로 시스템에 CLI를 한 번만 설치해도 됩니다.

```bash
uv tool install --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent
dd-agent init MyProject
```

이후 AI 코딩 도구에 **“DD Business Discovery Skill로 업무 정의와 BDD 시나리오를 작성해줘”**라고 요청하세요.

*Phase 1에서는 CLI가 LLM을 직접 호출하거나 모델을 학습시키지 않습니다.* 요구사항 원문과 템플릿을 대상 프로젝트에 연결하고, 코딩 AI가 Skill에 따라 내용을 해석합니다.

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

`dd-agent init <프로젝트명>` 또는 `dd-agent init --here`는 **대상 프로젝트 안에** 다음을 생성합니다.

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

| 기능 | v0.3.0 |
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
