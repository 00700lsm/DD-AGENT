# DD-AGENT

**Behavior-first AI coding harness — v0.6.0**

사용자 업무의 목적과 행위를 출발점으로 요구사항을 만들고, 실행과 검증을 별도 제어하는 프로젝트용 하네스.

> BDD는 무엇을 만들지 정의하고, Flow는 어떻게 만들지 제어한다.

## 프로젝트 이름과 설계 의도

**DD는 BDD·SDD·DDD·TDD·EDD 등 여러 Driven Development 관점을 참고했다는 의미**입니다. AGENT는 이를 코딩 AI와 자동화 하네스로 연결한다는 뜻이며, 각 DD마다 별도의 에이전트가 필요하다는 뜻은 아닙니다.

기능 목록을 먼저 작성하기보다는 **업무의 목적과 사용자 행위를 BDD로 정의하고**, 이를 SDD·DDD·TDD·EDD까지 연결하는 것이 핵심입니다.

실행 제어는 단일 **Flow + FSM(설계)**, 업무와 요구사항 관계는 단일 `model.json` 정본에 저장합니다. 관계 그래프는 필요할 때 계산합니다. **FSM 실행 엔진은 아직 구현되지 않았습니다.**

- [프로젝트 이름과 설계 변경 이력](docs/design-history.md)
- [날짜별 히스토리·기록 원칙](docs/history/README.md)
- [AI 도구별 적용 범위 및 호환성 점검](docs/history/2026-12-04-ai-tool-compatibility-audit.md)
- [FSM · 지식 그래프 · 온톨로지 설계 결정 이력](docs/history/2026-12-04-fsm-knowledge-graph-ontology.md)
- [BDD·SDD·DDD·TDD·EDD별 구현 현황](docs/dd-implementation-status.md)
- [agentic-core에서 참고한 구조와 변경 근거](docs/design-history.md#5-agentic-core에서-참고한-점)

## 프로젝트에 적용하기

DD-AGENT는 기존 또는 새 프로젝트 안에 업무·BDD 문서와 AI Skill을 추가합니다. 프로젝트 이름과 기술 스택은 그대로 유지됩니다.

### A. uv로 바로 실행

```bash
# 새 프로젝트
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject

# 기존 프로젝트
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here

# 요구사항도 함께 등록
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init AnotherProject --requirements ./requirements.md
```

### B. GitHub Python 파일을 바로 실행

**Python 3.10 이상과 curl만 있으면 됩니다.** 별도 Python 패키지 설치나 저장소 클론은 필요 없습니다.

```bash
# 새 프로젝트
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init MyProject

# 기존 프로젝트
cd MyProject
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init --here

# 요구사항 파일도 함께
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init AnotherProject --requirements ./requirements.md
```

`run.py`는 GitHub에서 필요한 Python 코드·템플릿만 임시로 내려받아 CLI를 실행하고 정리합니다. 원격 코드 실행 전에는 [run.py 소스](run.py)를 확인하세요. 파일을 먼저 내려받아 검토하려면:

```bash
curl -fsSL -o dd-agent-run.py https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py
python3 dd-agent-run.py init MyProject
```

자세한 내용은 [프로젝트 적용 가이드](docs/installation.md)를 참고하세요. PDF/DOCX는 별도 파서가 필요하며 기본 Python 실행은 MD/TXT/RST 문서용입니다.

초기화 후 AI 코딩 도구에 **“DD Business Discovery Skill을 읽고 업무 정의와 BDD 시나리오를 작성해줘”**라고 요청하세요. Phase 1에서는 CLI가 LLM을 직접 호출하지 않습니다.

### 기존 프로젝트의 하네스 갱신 (macOS · Linux · Windows)

```bash
cd MyProject
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

- **갱신:** DD-AGENT 관리 Skill/기본 템플릿 중 설치 당시와 동일한 파일.
- **보존:** 사용자 코드, `model.json`, 근거 원문 및 사람이 수정한 업무 문서/Skill. 충돌은 `CONFLICT`로 표시하고 건드리지 않음.
- **관리 기록:** `docs/dd/.dd-agent-install.json` (프로젝트와 함께 버전 관리 가능). 기존 v0.5.1 설치물도 수정되지 않은 Skill은 안전하게 감지해 갱신.
- **제약:** 충돌 자동 병합, 스키마 마이그레이션, 다중 파일 트랜잭션 롤백은 아직 없음.

Windows에서도 PowerShell에 같은 `uvx` 명령을 입력하면 됩니다. `uv`가 없다면 `winget install --id=astral-sh.uv -e`로 설치하세요. 운영체제별 사용 예시는 [적용 가이드](docs/installation.md)를 참고하세요.

## 아키텍처

```mermaid
flowchart TD
    S["원문 문서 / SRC"] --> I["init: Skill + 템플릿"]
    I --> B["Business Context + BDD Clarify"]
    B --> M["model.json / ID·상태·관계 단일 정본"]
    M --> D["docs/dd/*.md / 설명·검토"]
    M --> G["dd-agent graph / 필요 시 관계 계산"]
    M --> F["개발 Flow: Route → Implement → Verify → Record"]
    F --> E["단일 FSM · 필요할 때만 작업 DAG"]
    E --> A["구현·TDD / 향후 Worktree 병렬 처리"]
    A --> R["Rebase + AI Reconciliation"]
    R --> V["BDD·회귀 검증 / SHA 증거"]
    M -. "사용자 의도" .-> V
    V --> X["EDD / 평가·개선"]
```

### 하나의 정본, 필요한 그래프만 계산

| 관심사 | 역할 |
|---|---|
| `.dd-agent/manifest.json` 및 `sources/` | SRC 출처 스냅샷 |
| `docs/dd/model.json` | BUS/GOAL/SCN/REQ/RULE/DOM/CHK/EVAL/Q 레코드·참조·상태의 정본 |
| `docs/dd/*.md` | 사람이 읽고 검토하는 업무·시나리오·명세 설명 |
| `dd-agent graph` | 레코드 관계를 메모리에서 계산한 JSON 출력; 그래프 DB/파일 불필요 |
| Flow + FSM (계획) | 개발 절차 제어; 업무 상태 전이와 분리 |
| 작업 DAG (계획) | 병렬 작업에 실제 선후 의존성이 있을 때만 사용 |

예시 (`docs/dd/model.json`):

```json
{
  "schema_version": 1,
  "records": [
    {
      "id": "GOAL-001",
      "title": "사업 등록 완료",
      "status": "DRAFT",
      "sources": [],
      "links": [],
      "data": {}
    },
    {
      "id": "SCN-001",
      "title": "담당자 미지정 사업 등록",
      "status": "DRAFT",
      "sources": [],
      "links": [{"relation": "realizes", "target": "GOAL-001"}],
      "data": {"given": "담당자가 미지정", "when": "등록", "then": "임시 사업 저장"}
    }
  ]
}
```

```bash
dd-agent check   # ID 중복·끊어진 참조·출처의 구조 검증
dd-agent graph   # 관계 계산/출력 (영속화 없음)
```

### 생성 문서

`docs/dd/model.json` · `index.md` · `source-index.md` · `00-business-context.md` · `01-behavior.md` · `02-requirements.md` · `03-domain.md` · `04-verification.md` · `05-evaluation.md` 및 코딩 AI용 Skill을 프로젝트 안에 설치합니다.

기존 파일은 재초기화해도 덮어쓰지 않습니다. **이전 v0.3.0의 Markdown을 model.json으로 자동 이관하지는 않으므로**, 기존 ID·출처를 확인하고 레코드로 이전해야 합니다.

### 현재 구현 범위

- 구현: 프로젝트 초기화, Skill·문서 템플릿, 출처·해시 보존, model.json 구조검사, 관계 조회.
- 미구현: 자동 업무 의미 추론, 문서 간 의미 충돌 판정, Flow/FSM 실행, 작업 DAG, 병렬 Rebase 및 EDD 자동 측정.

구조 검사는 비즈니스 요구사항의 정확성이나 완전성을 보장하지 않습니다.

[상세 설계](docs/architecture.md) · [적용 가이드](docs/installation.md) · [로드맵](docs/roadmap.md) · [커밋 버전 정책](docs/versioning.md) · [Changelog](CHANGELOG.md)
