<div align="center">

<h1>🧭 DD-AGENT</h1>

<p><strong>코드보다 업무를 먼저 이해하는 AI 코딩 하네스</strong></p>
<p>업무 목적에서 구현, 검증, 결과 기록까지.</p>

<p>
<img alt="version 0.9.0" src="https://img.shields.io/badge/version-0.9.0-2563eb">
<img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&amp;logoColor=white">
<img alt="macOS Linux Windows" src="https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-supported-64748b">
</p>

<p>
<a href="#quickstart">시작하기</a> ·
<a href="#workflow">개발 흐름</a> ·
<a href="#architecture">구조</a> ·
<a href="#cli">관리 CLI</a> ·
<a href="#status">구현 현황</a>
</p>

</div>

---

<a id="quickstart"></a>
## 🚀 시작하기

### 프로젝트에 적용하기 (터미널)

```bash
# 새 프로젝트
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject

# 기존 프로젝트 폴더에서 실행
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here
```

요구사항 파일이 있다면 `--requirements ./requirements.md`를 추가하세요. 파일 없이 시작해도 됩니다. 기존 소스 코드는 덮어쓰지 않습니다.

### 개발 시작하기 (AI 채팅창)

| AI 도구 | 입력 |
| :--- | :--- |
| Cursor · Claude Code | `/dd start` |
| Codex | `$dd start` |
| Gemini CLI | dd Skill 사용 요청 |

프로젝트를 열고 시작 명령을 입력하거나 원하는 개발 작업을 자연어로 요청하세요. 업무 목적이 불분명하면 AI가 먼저 질문합니다.

> [!TIP]
> 별도의 BDD, SDD, DDD, DES, TDD, EDD 명령을 외울 필요가 없습니다. 방향을 모르겠다면 "다음에 무엇을 하면 돼?"라고 물어보세요. 상태만 확인하는 요청은 파일을 수정하지 않습니다.

<a id="workflow"></a>
## 🧩 개발 흐름

```mermaid
flowchart TD
    U["사용자 요청"] --> R["Route"]
    R --> Q{"업무 목표와 근거가 충분한가?"}
    Q -- "아니오" --> C["사용자에게 질문"]
    C --> R
    Q -- "예" --> I["Implement"]
    I --> V["Verify"]
    V -- "실패" --> I
    V -- "정책 불명확" --> R
    V -- "검증 결과 확보" --> REC["Record"]
    R -. "BDD · SDD · DDD" .-> M[("model.json")]
    R -. "DES" .-> D["06-design.md"]
    I -. "DDD · TDD" .-> M
    I -. "Implementation Plan" .-> P["07-implementation-plan.md"]
    V -. "검증 증거" .-> M
    REC -. "EDD · 평가" .-> M
```

| 흐름 | 역할 | 내부 적용 규칙 |
| :--- | :--- | :--- |
| Route | 목표·업무·범위 파악, 다음 작업 결정, 적용 가능한 기술·경험 설계 | BDD, SDD, DDD, DES |
| Implement | 다중 컴포넌트 작업 계획을 세우고 구현 | DDD, DES, TDD |
| Verify | 실제 테스트와 설계 준비도·구조 검사 | BDD 인수 조건, DES, TDD, 회귀 테스트 |
| Record | 검증 증거를 기록하고 성과 평가 | EDD |

문서만 요청했다면 코드를 구현하지 않습니다. 승인이나 중요한 정책 결정이 필요하면 AI가 멈춰 질문합니다. 필요한 검증을 실행하지 못했다면 그 사실을 기록합니다.

**현재는 AI가 Skill 지침을 읽고 진행하는 방식입니다.** 코드 기반 FSM과 독립 실행기는 아직 없습니다. 자동 Skill 선택과 테스트 실행은 AI 도구의 기능 및 권한에 따라 달라집니다.

<a id="architecture"></a>
## 🗺️ 내부 구조

```text
.agents/skills/dd/
├── SKILL.md
├── flow/
│   ├── route.md
│   ├── implement.md
│   ├── verify.md
│   └── record.md
└── methods/
    ├── method.schema.json
    ├── bdd/ (method.json, procedure.md)
    ├── sdd/ (method.json, procedure.md)
    ├── ddd/ (method.json, procedure.md)
    ├── des/ (method.json, procedure.md)
    ├── tdd/ (method.json, procedure.md)
    └── edd/ (method.json, procedure.md)
```

`flow/`는 작업 순서, `methods/`는 방법론별 계약(`method.json`)과 실행 지침(`procedure.md`)을 담습니다. AI는 현재 작업에 필요한 지침과 문서 부분만 읽습니다. 전체 문서나 model.json을 매번 프롬프트에 넣지 않고, dd-agent graph --focus로 관련 관계만 조회합니다.

<details>
<summary><strong>📂 프로젝트에 추가되는 파일</strong></summary>

```text
MyProject/
├── AGENTS.md
├── README.md
├── .gitignore
├── docs/dd/
│   ├── index.md
│   ├── source-index.md
│   ├── model.json
│   ├── 00-business-context.md
│   ├── 01-behavior.md
│   ├── 02-requirements.md
│   ├── 03-domain.md
│   ├── 04-verification.md
│   ├── 05-evaluation.md
│   ├── 06-design.md
│   ├── 07-implementation-plan.md
│   └── .dd-agent-install.json
├── .agents/skills/dd/
├── .claude/skills/dd/
├── .cursor/skills/dd/
└── .dd-agent/
```

기본값은 `--ai all`입니다. AI 환경을 지정하면 해당 환경에 필요한 Skill만 추가합니다. 업무 지식은 `model.json` 한 곳에서 관리하고, 관계 그래프는 필요할 때 계산합니다.

</details>

<details>
<summary><strong>향후 코드 기반 실행 제어</strong></summary>

```mermaid
flowchart TD
    M[("model.json")] --> R["Route"]
    R --> I["Implement"]
    I --> V["Verify"]
    V --> REC["Record"]
    I -. "독립 작업" .-> W["Worktree"]
    W --> G["Rebase + AI Reconciliation"]
    G --> V
    V -. "완료 조건" .-> FSM["단일 FSM"]
    FSM -. "작업 의존성" .-> DAG["DAG"]
```

FSM, DAG, 병렬 Worktree, 자동 평가 수집은 향후 구현할 기능입니다. 별도 그래프 DB나 온톨로지 엔진을 기본 구성에 넣지 않습니다.

</details>

AI 간 지침과 작업 기록은 영어로 작성합니다. 사람이 읽는 README, 설계 및 업무 문서는 한국어를 기본으로 하며 `korean-humanizer` 지침을 적용합니다.

<a id="cli"></a>
## 🔧 DD-AGENT 관리 CLI (터미널)

`dd-agent`는 프로젝트에 하네스를 적용하고 관리하는 Python 도구입니다. AI 채팅창의 `/dd start`와는 별개입니다.

| 하위 명령 | 역할 |
| :--- | :--- |
| `init` | 하네스 초기화 및 요구사항 등록 |
| `update` | 관리 파일 갱신 |
| `status` | 등록된 근거 문서 상태 확인 |
| `check` | 원문 해시와 모델의 구조적 정합성 검사 |
| `graph` | 모델 관계를 JSON으로 출력하며 `--focus ID --depth N`으로 범위를 제한 |

관리 CLI는 직접 설치하지 않고도 `uvx`로 실행할 수 있습니다. 개발 중에는 AI가 필요한 경우 구조 검사를 실행하도록 안내합니다. `check`는 애플리케이션 테스트를 대신하지 않습니다. 컨텍스트를 좁혀 조회하려면 `dd-agent graph --focus SCN-001 --depth 2`처럼 사용하세요.

**기존 프로젝트 갱신**

```bash
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

사용자 수정 파일은 보존합니다. 충돌이 있는 경우 직접 확인해야 합니다. 명령어별 사용법과 Windows, Python 직접 실행 방법은 [관리 CLI 가이드](docs/installation.md)에 모았습니다.

<a id="status"></a>
## ✅ 구현 현황

| 항목 | 상태 |
| :--- | :---: |
| 프로젝트 초기화·안전한 갱신 | 구현 |
| 출처 등록·모델 구조 검사·관계 조회 | 구현 |
| 단일 진입점과 4단계 Flow | Skill 지침 |
| BDD·SDD·DDD·DES·TDD·EDD 방법론 계약 및 절차 | 계약 구조 검사 + Skill 지침 |
| 실제 테스트 실행·증거 기록 | Skill 지침, AI 환경별 검증 필요 |
| 코드 기반 FSM·DAG·병렬 실행 | 미구현 |
| 독립 평가 실행기·자동 측정 | 미구현 |

지원 환경: macOS, Linux, Windows / Python 3.10 이상. MD, TXT, RST를 기본 지원하며 PDF·DOCX는 별도 파서가 필요합니다. ChatGPT 웹은 로컬 Skill을 자동으로 읽지 않습니다.

## 📚 문서

[관리 CLI 가이드](docs/installation.md) · [아키텍처](docs/architecture.md) · [구현 현황](docs/dd-implementation-status.md) · [로드맵](docs/roadmap.md) · [설계 히스토리](docs/history/README.md) · [변경 내역](CHANGELOG.md)
