<div align="center">

<h1>🧭 DD-AGENT</h1>

<p><strong>코드보다 업무를 먼저 이해하는 AI 코딩 하네스</strong></p>
<p>업무 목적부터 BDD 시나리오, 요구사항, 검증 기준까지 연결합니다.</p>

<p>
<img alt="version 0.6.2" src="https://img.shields.io/badge/version-0.6.2-2563eb">
<img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&amp;logoColor=white">
<img alt="macOS Linux Windows" src="https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-supported-64748b">
</p>

<p>
<a href="#quickstart">시작하기</a> ·
<a href="#workflow">단계별 사용법</a> ·
<a href="#architecture">전체 설계</a> ·
<a href="#update">업데이트</a> ·
<a href="#status">구현 현황</a>
</p>

</div>

---

DD-AGENT는 AI가 요구사항을 읽자마자 코드를 작성하지 않고, **사용자 목적과 실제 업무 흐름을 먼저 확인**하도록 돕는 도구입니다.

> [!IMPORTANT]
> **현재 제공하는 것은 프로젝트 초기화 + 하나의 `dd` Skill + 문서/모델 검증 도구입니다.**
> Spec Kit처럼 단계별 전용 슬래시 명령을 실행하거나, 개발 전체를 자동으로 제어하는 기능은 **아직 없습니다.**

<a id="quickstart"></a>
## 🚀 1. 처음 한 번만 설정하세요

`uvx`는 **프로젝트에 DD-AGENT를 적용할 때** 사용합니다. 문서 작성 단계마다 실행할 필요는 없습니다.

**새 프로젝트**

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject --requirements ./requirements.md
cd MyProject
```

**기존 프로젝트**

```bash
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here --requirements ./requirements.md
```

요구사항 문서가 아직 없다면 `--requirements`를 빼도 됩니다. 기존 애플리케이션 코드나 사람이 수정한 문서는 덮어쓰지 않습니다.

이제 Cursor, Claude Code, Codex, Gemini CLI 같은 코딩 AI에서 **프로젝트를 열고 Skill을 호출**하면 됩니다. 이후 단계별 작업에는 `uvx`가 필요하지 않습니다.

<a id="workflow"></a>
## 🧩 2. Skill을 단계별로 사용하세요

**단계별로 AI 채팅창에서 Skill을 호출하세요.** `uvx`는 초기화·검사·갱신에만 필요합니다. Claude Code/Cursor는 `/`, Codex는 `<div align="center">

<h1>🧭 DD-AGENT</h1>

<p><strong>코드보다 업무를 먼저 이해하는 AI 코딩 하네스</strong></p>
<p>업무 목적부터 BDD 시나리오, 요구사항, 검증 기준까지 연결합니다.</p>

<p>
<img alt="version 0.6.2" src="https://img.shields.io/badge/version-0.6.2-2563eb">
<img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&amp;logoColor=white">
<img alt="macOS Linux Windows" src="https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-supported-64748b">
</p>

<p>
<a href="#quickstart">시작하기</a> ·
<a href="#workflow">단계별 사용법</a> ·
<a href="#architecture">전체 설계</a> ·
<a href="#update">업데이트</a> ·
<a href="#status">구현 현황</a>
</p>

</div>

---

DD-AGENT는 AI가 요구사항을 읽자마자 코드를 작성하지 않고, **사용자 목적과 실제 업무 흐름을 먼저 확인**하도록 돕는 도구입니다.

> [!IMPORTANT]
> **현재 제공하는 것은 프로젝트 초기화 + 하나의 `dd` Skill + 문서/모델 검증 도구입니다.**
> Spec Kit처럼 단계별 전용 슬래시 명령을 실행하거나, 개발 전체를 자동으로 제어하는 기능은 **아직 없습니다.**

<a id="quickstart"></a>
## 🚀 1. 처음 한 번만 설정하세요

`uvx`는 **프로젝트에 DD-AGENT를 적용할 때** 사용합니다. 문서 작성 단계마다 실행할 필요는 없습니다.

**새 프로젝트**

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject --requirements ./requirements.md
cd MyProject
```

**기존 프로젝트**

```bash
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here --requirements ./requirements.md
```

요구사항 문서가 아직 없다면 `--requirements`를 빼도 됩니다. 기존 애플리케이션 코드나 사람이 수정한 문서는 덮어쓰지 않습니다.

이제 Cursor, Claude Code, Codex, Gemini CLI 같은 코딩 AI에서 **프로젝트를 열고 Skill을 호출**하면 됩니다. 이후 단계별 작업에는 `uvx`가 필요하지 않습니다.

<a id="workflow"></a>
로 시작합니다.

| 단계 | Claude Code · Cursor | Codex | 결과 |
| :--- | :--- | :--- | :--- |
| 업무 맥락 | `/dd start` | `$dd start` | `00-business-context.md` |
| 행동 시나리오 | `/dd bdd` | `$dd bdd` | `01-behavior.md` |
| 요구사항 | `/dd sdd` | `$dd sdd` | `02-requirements.md` |
| 도메인 | `/dd ddd` | `$dd ddd` | `03-domain.md` |
| 검증 기준 | `/dd verify` | `$dd verify` | `04-verification.md` |
| 성과 평가 | `/dd edd` | `$dd edd` | `05-evaluation.md` |

Gemini CLI는 `/skills list`로 Skill을 확인한 후 `Use the dd skill for the start stage`처럼 요청합니다. 단계마다 결과를 검토한 다음 진행하세요.

> **Verify와 EDD의 차이:** `verify`는 *시나리오와 요구사항을 만족하는지 확인할 검증 기준*을 정의합니다. `edd`는 *업무 목표 달성도, 회귀 품질, 개발 시간·비용·재작업률* 등을 평가할 기준을 정의합니다. **현재 둘 다 실행 결과를 자동 수집하지 않습니다.**

### 지침은 필요한 단계만 읽습니다

```text
.agents/skills/dd/
├── SKILL.md            # 공통 규칙과 단계 선택
└── references/
    ├── start.md        # 업무 목적·규칙
    ├── bdd.md          # 행동 시나리오
    ├── sdd.md          # 요구사항
    ├── ddd.md          # 도메인
    ├── verify.md       # 검증 기준
    └── edd.md          # 평가 기준
```

하나의 `dd` Skill에서 요청한 단계의 `references/*.md`만 추가로 읽도록 지시합니다. 개별 단계가 별도 Skill이나 자동 실행 명령은 아닙니다.



현재 Skill은 하나인 **`dd`**이며, 6개 단계는 필요한 때 선택합니다. 별도의 BDD/SDD/DDD/TDD/EDD Skill이나 `/dd-...` 슬래시 명령이 각각 구현된 것은 아닙니다.

이 Skill은 순서대로 작업하는 지침을 갖고 있습니다. Spec Kit처럼 **단계를 나눠서 요청하고, 결과를 검토한 뒤 다음 단계로 진행**하는 방식으로 사용할 수 있습니다.

| 단계 | AI에게 이렇게 요청하세요 | 확인할 문서 |
| :--- | :--- | :--- |
| **① Business** | “DD Skill로 업무 목적, 행위자, 용어와 규칙을 정리해 줘.” | `00-business-context.md` |
| **② BDD** | “업무 정의를 바탕으로 정상·예외·취소·복구 시나리오를 작성하고 불명확한 정책은 질문으로 남겨 줘.” | `01-behavior.md` |
| **③ SDD** | “확인된 시나리오에서 요구사항을 도출하고 각 REQ를 SCN·SRC에 연결해 줘.” | `02-requirements.md` |
| **④ DDD** | “요구사항에 맞춰 도메인 책임, 경계, 불변조건을 정리해 줘.” | `03-domain.md` |
| **⑤ Verification** | “SCN/REQ별 검증 기준과 테스트 항목을 정리해 줘.” | `04-verification.md` |
| **⑥ EDD** | “확인 가능한 평가 기준을 정리해 줘. 측정하지 않은 결과는 추측하지 마.” | `05-evaluation.md` |

첫 요청에서 아래처럼 말하면 됩니다.

> **DD Skill을 사용해 ① Business부터 시작해 줘.**
> `docs/dd/source-index.md`와 등록한 원문을 근거로 업무 목적과 규칙을 정리하고, 모호한 부분은 `OPEN`으로 남겨 줘. 확인이 끝나면 ② BDD로 넘어갈게.

단계를 완료할 때마다 AI가 `docs/dd/model.json`의 ID, 출처, 참조 관계도 함께 유지하도록 하는 것이 중요합니다. **Skill은 작업 지침이지 자동 진행 엔진이 아니므로**, 단계별 결과와 다음 단계 진행 여부는 사용자와 코딩 AI가 확인해야 합니다.

<details>
<summary><strong>💬 단계별 호출 예시 더 보기</strong></summary>

```text
DD Skill의 BDD 단계만 진행해 줘.
00-business-context.md를 확인하고 01-behavior.md에 Given/When/Then,
예외와 복구 시나리오를 작성해 줘. 불명확한 정책은 Q-*로 남겨 줘.
```

```text
DD Skill의 SDD 단계를 진행해 줘.
확인된 SCN-*를 근거로 REQ-*를 작성하고, docs/dd/model.json에도
출처와 관계를 기록해 줘. OPEN 정책은 확정된 요구사항으로 취급하지 마.
```

```text
DD Skill의 Verification 단계로 진행해 줘.
SCN-*와 REQ-* 각각에 대응하는 CHK-*를 정의해 줘.
테스트 실행 결과를 만들어내지는 말고, 아직 실행하지 않았다면 NOT_RUN으로 둬.
```

</details>

### CLI는 언제 다시 쓰나요?

AI가 문서를 작성하는 도중에는 계속 CLI를 호출할 필요가 없습니다. 다만 결과를 **구조적으로 검사**하거나 하네스를 **업데이트**할 때 사용합니다.

```bash
# 선택 사항: 업무 문서의 구조 검증
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check

# 선택 사항: model.json 관계 그래프 조회
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent graph
```

`check`는 출처 해시, 중복 ID, 누락된 관계 같은 **구조 오류**만 검사합니다. 시나리오의 업무적 정확성이나 실제 테스트 통과 여부를 보장하지 않습니다.

<a id="architecture"></a>
## 🗺️ 3. 전체 구조와 개발 방향

### 현재 적용되는 흐름

```mermaid
flowchart TD
    SRC["📄 요구사항 원문 · SRC"] --> BC["① Start · Business Context<br/>업무 목적·행위자·규칙"]
    BC --> BDD["② BDD<br/>행동·예외·Clarify"]
    BDD --> SDD["③ SDD<br/>REQ 도출"]
    SDD --> DDD["④ DDD<br/>도메인 경계·불변조건"]
    DDD --> CHK["⑤ Verification<br/>CHK 정의"]
    CHK --> EDD["⑥ EDD<br/>EVAL 기준"]
    BC -. "ID / 출처" .-> MODEL[("docs/dd/model.json")]
    BDD -. "관계" .-> MODEL
    SDD -. "관계" .-> MODEL
    DDD -. "관계" .-> MODEL
    CHK -. "관계" .-> MODEL
    EDD -. "관계" .-> MODEL
    MODEL --> GRAPH["dd-agent check / graph<br/>구조 검사·관계 조회"]
```

이 도식은 **AI가 단일 Skill의 단계별 지침에 따라 문서를 작성하는 흐름**입니다. CLI가 여섯 단계를 자동 실행하는 것은 아닙니다. 사용자 검토가 필요한 정책은 `OPEN`으로 남기고, 확인 없이 `CONFIRMED`로 바꾸지 않습니다.

### 향후 구현할 개발 실행 구조

이전에 논의한 Flow/FSM, 병렬 실행, 검증 경로도 설계로 유지합니다. 아래 기능은 **아직 구현되지 않았습니다.**

```mermaid
flowchart TD
    M[("model.json<br/>업무·요구사항 정본")] --> R["Route"]
    R --> I["Implement"]
    I --> V["Verify"]
    V --> REC["Record"]
    REC --> E["EDD 평가"]
    I -. "향후: 독립 작업" .-> W["Worktree 병렬 실행"]
    W -. "향후" .-> G["Rebase + AI Reconciliation"]
    G -. "검증" .-> V
    V -. "완료 조건" .-> FSM["단일 실행 FSM"]
    FSM -. "필요한 경우" .-> DAG["작업 의존성 DAG"]
```

업무 관계는 `model.json`에 보존하고 개발 실행 상태는 별개로 제어합니다. 그래프 DB나 별도 온톨로지 엔진은 기본 구성에 포함하지 않습니다.

<details>
<summary><strong>📂 프로젝트에 추가되는 파일 보기</strong></summary>

```text
MyProject/
├── AGENTS.md                        # Agent instructions (English)
├── README.md                        # 사람이 읽는 안내
├── .gitignore
├── docs/dd/
│   ├── index.md
│   ├── source-index.md
│   ├── model.json                   # ID·상태·관계 정본
│   ├── 00-business-context.md       # ① 업무 정의
│   ├── 01-behavior.md               # ② BDD
│   ├── 02-requirements.md           # ③ SDD
│   ├── 03-domain.md                 # ④ DDD
│   ├── 04-verification.md           # ⑤ 검증
│   ├── 05-evaluation.md             # ⑥ EDD
│   └── .dd-agent-install.json       # 업데이트 기준 해시
├── .agents/skills/dd/SKILL.md
├── .claude/skills/dd/SKILL.md
├── .cursor/skills/dd/SKILL.md
└── .dd-agent/                       # 원문 스냅샷
```

위는 `--ai all` 기준입니다. 실제 Skill 생성 위치는 `--ai` 선택에 따라 달라집니다.

</details>

### 문서 언어 원칙

- **사람이 읽는 문서:** 기본적으로 한국어. README, 사용자용 업무 문서, 설계 및 히스토리는 `korean-humanizer` 기준으로 자연스럽게 작성합니다.
- **AI가 주고받는 문서:** 영어. `AGENTS.md`, `SKILL.md`, 프롬프트, 에이전트 간 Handoff/상태 기록은 영어로 작성합니다.
- **정본과 코드:** JSON 키, ID, 코드, 명령어와 출처 원문은 임의로 번역하지 않습니다.

<details>
<summary><strong>🧱 BDD·SDD·DDD·TDD·EDD의 역할</strong></summary>

| 관점 | 다루는 내용 |
| :--- | :--- |
| BDD | 업무 목적·사용자 행동·Given/When/Then·예외 |
| SDD | 시나리오에서 기능·제약 요구사항 도출 |
| DDD | 도메인 경계·책임·불변조건 |
| TDD | 요구사항에 맞는 검증 기준·테스트 |
| EDD | 업무 목표 충족도·개발 효율 평가 |

</details>

<a id="update"></a>
## 🔄 4. 하네스 업데이트

설치된 Skill과 관리 파일을 갱신할 때만 `uvx`로 최신 CLI를 실행하세요.

```bash
# 변경 사항 미리 보기
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run

# 사용자 수정 파일을 보호하면서 갱신
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

| 표시 | 처리 |
| :--- | :--- |
| `UPDATE` | 설치 당시와 동일한 관리 파일만 교체 |
| `CURRENT` | 이미 최신 |
| `CONFLICT` | 수정된 파일은 보존하고 충돌 표시 |
| `ABSENT` | 누락된 파일은 자동 생성하지 않음 |

`model.json`, 업무 문서, 출처 원문, 애플리케이션 코드는 보존합니다. 사람이 수정한 Skill도 덮어쓰지 않습니다. 자동 충돌 병합과 모델 스키마 마이그레이션은 지원하지 않습니다.

<details>
<summary><strong>🔧 uv가 없거나 Windows에서 실행하는 경우</strong></summary>

Windows에서는 PowerShell에서 `uv`를 설치할 수 있습니다.

```powershell
winget install --id=astral-sh.uv -e
```

Python 3.10 이상과 `curl`을 사용하는 환경에서는 다음 방식도 가능합니다.

```bash
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init MyProject
```

원격 코드를 실행하기 전에 [run.py](run.py)를 확인하세요. 자세한 방법은 [적용 가이드](docs/installation.md)에 있습니다.

</details>

<a id="status"></a>
## ✅ 현재 구현 현황

| 항목 | 상태 |
| :--- | :---: |
| 프로젝트 초기화·기존 프로젝트 적용 | ✅ 구현 |
| **DD 단일 Skill** | ✅ 제공 |
| 단계별 산출물 문서와 `model.json` 기본 구조 | ✅ 제공 |
| 요구사항 출처 해시·ID 구조 검사·관계 조회 | ✅ 구현 |
| 사용자 수정 파일을 보존하는 업데이트 | ✅ 구현 |
| 별도 단계별 Skill·슬래시 명령 | ⏳ 미구현 |
| 자동 Business Clarify 승인·중단·재개 | ⏳ 미구현 |
| 개발 Flow/FSM·DAG·병렬 Worktree | ⏳ 미구현 |
| 의미 충돌 판정·EDD 자동 측정 | ⏳ 미구현 |

**지원 환경:** macOS, Linux, Windows / Python 3.10 이상. Cursor, Claude Code, Codex, Gemini CLI의 Skill 경로를 고려했지만 각 도구의 실제 실행 품질까지 검증된 것은 아닙니다. ChatGPT 웹에서 로컬 Skill을 자동으로 읽지는 않습니다.

**지원 문서:** MD, TXT, RST 기본 제공. PDF와 DOCX는 별도 파서가 필요합니다.

<a id="docs"></a>
## 📚 문서

[적용 가이드](docs/installation.md) · [아키텍처](docs/architecture.md) · [구현 현황](docs/dd-implementation-status.md) · [로드맵](docs/roadmap.md) · [설계 히스토리](docs/history/README.md) · [변경 내역](CHANGELOG.md)
