# DD-AGENT

**Behavior-first AI coding harness — v0.4.1**

사용자 업무의 목적과 행위를 출발점으로 요구사항을 만들고, 실행과 검증을 별도 제어하는 프로젝트용 개발 하네스.

> BDD는 무엇을 만들지 정의하고, Flow는 어떻게 만들지 제어한다.

## 프로젝트에 적용하기

DD-AGENT는 **독립적인 애플리케이션 프로젝트에 업무 정의·BDD 문서·AI Skill을 추가하는 도구**입니다. 프로젝트 이름을 DD-AGENT로 만들 필요도, 특정 프레임워크를 선택할 필요도 없습니다.

설치 방법에 따라 동일한 `init` 명령을 사용합니다.

### A. 별도 설치 없이 실행 (uv)

[uv](https://docs.astral.sh/uv/)가 있는 경우:

```bash
# 새 프로젝트 생성 + DD-AGENT 적용
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject

# 기존 프로젝트에 적용
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here

# 요구사항 문서도 등록
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init AnotherProject --requirements ./requirements.md
```

### B. GitHub ZIP을 직접 다운로드해서 적용 (uv / pip 설치 불필요)

1. [DD-AGENT GitHub](https://github.com/00700lsm/DD-AGENT)에서 **Code → Download ZIP**으로 내려받아 압축을 풉니다.
2. 압축을 푼 `DD-AGENT-main` 폴더에서 Python 3.10 이상으로 아래 명령을 실행합니다.

```bash
cd ~/Downloads/DD-AGENT-main

# 이름이 자유로운 새 프로젝트 생성
python3 -m ddagent init ~/Developers/work/MyProject

# 기존 프로젝트에도 적용 가능
python3 -m ddagent init ~/Developers/work/ExistingProject

# 요구사항 문서를 함께 등록 (절대 경로 권장)
python3 -m ddagent init ~/Developers/work/MyProject --requirements ~/Documents/requirements.md
```

이는 **다운로드한 DD-AGENT 소스에서 초기화 프로그램만 실행하는 방식**입니다. 실제 프로젝트에는 Skill과 문서만 배치되며 `ddagent/` 소스 전체가 복사되지 않습니다.

> 주의: 다운로드한 하네스 폴더 안에서 `--here`를 실행하면 실제 개발 프로젝트가 아니라 그 하네스 폴더에 적용됩니다. ZIP 사용 시에는 대상 프로젝트 경로를 인자로 지정하세요.

Git 클론도 동일하게 사용할 수 있습니다. 자세한 설명은 [설치 및 프로젝트 적용 가이드](docs/installation.md)를 참고하세요.

### C. 한 번 설치하고 계속 사용 (uv tool / pipx)

```bash
# uv tool을 사용하는 경우
uv tool install --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent

# 또는 pipx를 사용하는 경우
pipx install git+https://github.com/00700lsm/DD-AGENT.git

# 설치 후 어느 프로젝트에서든 사용
dd-agent init MyProject
cd MyProject
dd-agent check
dd-agent graph
```

### D. Python 가상환경에 직접 설치

ZIP을 풀거나 Git으로 클론한 DD-AGENT 소스 폴더에서:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .

# 대상 프로젝트를 지정하여 적용
dd-agent init ~/Developers/work/MyProject
```

Windows용 명령과 PDF/DOCX 확장 설치, 적용 결과 등은 [설치 가이드](docs/installation.md)에 정리했습니다.

초기화 후 코딩 AI에게 **“DD Business Discovery Skill을 읽고 등록된 요구사항에서 업무를 정의하고 BDD 시나리오를 작성해줘”**라고 요청합니다. Phase 1에서는 CLI 자체가 LLM을 실행하거나 모델을 학습시키지 않습니다.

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

[상세 설계](docs/architecture.md) · [설치 안내](docs/installation.md) · [로드맵](docs/roadmap.md) · [커밋 버전 정책](docs/versioning.md) · [Changelog](CHANGELOG.md)
