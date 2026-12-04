<div align="center">

<h1>🧭 DD-AGENT</h1>

<p><strong>기능부터 만들기 전에, 업무부터 이해하도록.</strong></p>
<p>BDD 중심 AI 코딩 하네스<br>요구사항의 맥락을 정리하고, 시나리오부터 검증 기준까지 연결합니다.</p>

<p>
  <img alt="version 0.6.1" src="https://img.shields.io/badge/version-0.6.1-2563eb">
  <img alt="Python 3.10 이상" src="https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&amp;logoColor=white">
  <img alt="macOS, Linux, Windows" src="https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-supported-64748b">
</p>

<p>
  <a href="#quickstart">시작하기</a> ·
  <a href="#update">업데이트</a> ·
  <a href="#how-it-works">작동 방식</a> ·
  <a href="#status">지원 현황</a> ·
  <a href="#docs">관련 문서</a>
</p>

</div>

---

DD-AGENT는 AI 코딩 도구가 요구사항을 받자마자 코드를 작성하지 않고, **업무 목적과 사용자 행동부터 확인하도록 돕는 도구**입니다.

기존 프로젝트에도 적용할 수 있습니다. 프로젝트 이름이나 기술 스택은 바꾸지 않고, 업무 분석에 필요한 Skill과 문서를 추가합니다.

> [!IMPORTANT]
> **현재는 업무 분석을 위한 기반 도구입니다.** 프로젝트 초기화, 원문 관리, 구조 검사, 안전한 업데이트는 사용할 수 있습니다. AI가 개발 작업을 자동 실행하는 Flow/FSM은 아직 구현되지 않았습니다.

<a id="quickstart"></a>
## 🚀 빠르게 시작하기

`uv`가 준비돼 있다면 저장소를 따로 복제하지 않아도 됩니다.

**① 새 프로젝트 생성**

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject
```

**② 기존 프로젝트에 적용**

```bash
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here
```

**③ 요구사항 문서까지 함께 등록하려면**

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init AnotherProject --requirements ./requirements.md
```

초기화가 끝났다면 Cursor나 Claude Code 등 사용 중인 AI 코딩 도구에서 프로젝트를 열고 요청합니다.

> **AI에게 이렇게 요청하세요**
>
> DD Business Discovery Skill을 읽고 요구사항을 분석해 줘.  
> 업무 목적과 사용자 행동을 먼저 정리하고, BDD 시나리오와 확인이 필요한 질문을 작성해 줘.

AI가 작성한 뒤에는 프로젝트 폴더에서 구조를 확인합니다.

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent graph
```

| 명령 | 하는 일 |
| :--- | :--- |
| `init` | Skill, 업무 문서, 출처 관리 파일 생성 |
| `check` | 출처 해시, 중복 ID, 잘못된 참조 등 구조 검사 |
| `graph` | `model.json`에 기록된 관계를 JSON으로 출력 |
| `update` | 기존 프로젝트의 DD-AGENT 관리 파일을 안전하게 갱신 |

> [!NOTE]
> `init`이 AI 모델을 직접 호출하지는 않습니다. 또한 `check` 통과는 **구조 검사 통과**일 뿐, 업무 해석의 정확성을 보장하지 않습니다.

<details>
<summary><strong>🔧 uv 없이 실행하거나 Windows에서 설치하려면?</strong></summary>

Python 3.10 이상과 `curl`이 있다면 다음 명령을 사용할 수 있습니다.

```bash
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init MyProject
```

원격 코드를 실행하기 전에 [run.py 소스](run.py)를 확인하세요.

Windows PowerShell에서는 `uv` 설치 후 같은 `uvx` 명령을 쓸 수 있습니다.

```powershell
winget install --id=astral-sh.uv -e
```

자세한 방법은 [프로젝트 적용 가이드](docs/installation.md)를 참고하세요.

</details>

<a id="update"></a>
## 🔄 기존 프로젝트 업데이트

DD-AGENT 저장소가 바뀌어도 이미 생성된 프로젝트의 파일까지 자동으로 바뀌지는 않습니다.

**1. 바뀔 파일 미리 확인**

```bash
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
```

**2. 현재 프로젝트에 적용**

```bash
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

| 표시 | 처리 |
| :--- | :--- |
| `UPDATE` | 설치 후 수정하지 않은 관리 파일만 갱신 |
| `CURRENT` | 이미 최신 상태 |
| `CONFLICT` | 사용자 수정 또는 확인할 수 없는 이력이 있어 보존 |
| `ABSENT` | 없는 파일은 자동으로 다시 만들지 않음 |

**프로젝트 코드와 업무 문서, `model.json`, 등록한 원문은 보존**합니다. 직접 고친 Skill도 덮어쓰지 않습니다. 설치 기준 해시는 `docs/dd/.dd-agent-install.json`에 기록하며, 충돌 자동 병합과 데이터 마이그레이션은 아직 지원하지 않습니다.

<a id="how-it-works"></a>
## 🧠 어떤 방식으로 동작하나요?

코딩 AI가 업무의 목적과 행동을 이해할 수 있도록 문서와 구조화된 모델을 함께 사용합니다.

```mermaid
flowchart LR
    A["📄 요구사항 원문<br/>SRC"] --> B["🧠 업무 맥락 파악<br/>BDD 시나리오"]
    B --> C["🗂️ model.json<br/>ID · 출처 · 관계"]
    C --> D["📋 요구사항 · 도메인 · 검증 기준"]
```

*위 흐름에서 업무 해석과 문서 작성은 코딩 AI가 Skill을 읽고 수행합니다. CLI가 자동으로 분석하는 파이프라인은 아닙니다.*

| 관점 | 다루는 내용 |
| :--- | :--- |
| **BDD** | 업무 목적, 사용자 행동, 정상·예외 시나리오 |
| **SDD** | 시나리오를 근거로 요구사항과 제약 정리 |
| **DDD** | 도메인 경계, 책임, 불변조건 |
| **TDD** | 요구사항에 맞는 테스트와 회귀 검증 |
| **EDD** | 의도 보존과 하네스의 품질·효율 평가 |

`docs/dd/model.json` 하나에 레코드의 ID, 상태, 출처, 관계를 관리합니다. Markdown은 사람이 검토하는 설명 문서이고, 관계 그래프는 필요할 때 계산합니다. 별도 그래프 DB를 요구하지 않습니다.

개발 실행을 제어하는 **Route → Implement → Verify → Record** Flow, 단일 FSM, 필요할 때만 적용하는 작업 DAG는 이후 구현할 설계입니다.

<details>
<summary><strong>📂 설치하면 어떤 파일이 생기나요?</strong></summary>

기본 설정인 `--ai all` 기준입니다.

```text
MyProject/
├── AGENTS.md                          # AI 작업 지침
├── README.md
├── .gitignore
├── docs/
│   └── dd/
│       ├── index.md                   # 문서 안내
│       ├── source-index.md            # 요구사항 출처
│       ├── model.json                 # ID·상태·관계 정본
│       ├── 00-business-context.md     # 업무 목적과 맥락
│       ├── 01-behavior.md             # BDD 시나리오
│       ├── 02-requirements.md         # 요구사항
│       ├── 03-domain.md               # 도메인 규칙
│       ├── 04-verification.md         # 검증 기준
│       ├── 05-evaluation.md           # 평가 항목
│       └── .dd-agent-install.json     # 업데이트 기준
├── .agents/skills/dd-business-discovery/SKILL.md
├── .claude/skills/dd-business-discovery/SKILL.md
├── .cursor/skills/dd-business-discovery/SKILL.md
└── .dd-agent/                          # 원문 스냅샷·등록 정보
```

`--ai cursor`, `--ai claude`, `--ai generic`을 지정하면 Skill 생성 범위가 달라집니다. 숨김 폴더는 `ls -la`로 확인할 수 있습니다.

</details>

<a id="status"></a>
## ✅ 어디까지 구현됐나요?

| 기능 | 상태 |
| :--- | :---: |
| 새 프로젝트 생성 및 기존 프로젝트에 적용 | ✅ 지원 |
| Skill·문서 생성, 원문 등록·해시 검사 | ✅ 지원 |
| `model.json` 구조 검사, 관계 조회 | ✅ 지원 |
| 관리 파일의 안전한 업데이트 | ✅ 지원 |
| 자동 업무 의미 분석 및 Clarify 승인·재개 | ⏳ 미구현 |
| Flow/FSM, 작업 DAG, Worktree 병렬 실행 | ⏳ 미구현 |
| 의미 충돌 판정, EDD 자동 평가 | ⏳ 미구현 |

**지원 환경**

- **운영체제:** macOS, Linux, Windows를 대상으로 합니다. Python 3.10 이상이 필요합니다.
- **AI 코딩 도구:** Cursor, Claude Code, Codex, Gemini CLI의 Skill 경로를 고려했습니다. 도구별 실제 업무 분석 결과까지 모두 검증한 상태는 아닙니다.
- **ChatGPT 웹:** 로컬 프로젝트의 Skill을 자동으로 읽지는 않습니다.
- **문서 형식:** MD, TXT, RST 기본 지원. PDF, DOCX는 별도 라이브러리가 필요합니다.

이전 버전의 Markdown을 `model.json`으로 자동 이관하는 기능도 아직 없습니다.

<a id="docs"></a>
## 📚 더 알아보기

| 문서 | 내용 |
| :--- | :--- |
| [프로젝트 적용 가이드](docs/installation.md) | 환경별 설치와 실행 방법 |
| [아키텍처](docs/architecture.md) | 데이터 정본과 실행 구조 |
| [구현 현황](docs/dd-implementation-status.md) | BDD·SDD·DDD·TDD·EDD별 구현 범위 |
| [로드맵](docs/roadmap.md) | 앞으로 개발할 기능 |
| [설계 결정 히스토리](docs/history/README.md) | 설계 변경 이유와 논의 기록 |
| [변경 내역](CHANGELOG.md) | 버전별 변경 사항 |
