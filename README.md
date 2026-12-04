# DD-AGENT

**업무를 먼저 이해하는 AI 코딩 하네스** · v0.6.1

요구사항을 보고 바로 기능부터 만들면 업무 규칙이나 예외 상황을 놓치기 쉽습니다. DD-AGENT는 AI가 **무엇을 만들지에 앞서 왜 필요한지, 누가 어떤 일을 하는지** 확인하도록 돕습니다.

기존 프로젝트에 업무 정의 문서와 AI Skill을 추가합니다. 업무 목적과 사용자 행동을 BDD 시나리오로 정리하고, 요구사항과 도메인 규칙, 검증 기준까지 연결하는 방식입니다.

지금은 **프로젝트 초기화와 문서·출처 관리, 구조 검사, 안전한 업데이트**를 지원합니다. AI가 개발 작업을 직접 실행하고 제어하는 기능은 아직 구현되지 않았습니다.

## 시작하기

`uv`가 설치되어 있다면 저장소를 복제할 필요 없이 실행할 수 있습니다. macOS, Linux, Windows에서 같은 명령을 사용합니다.

### 새 프로젝트 만들기

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject
```

### 기존 프로젝트에 적용하기

```bash
cd MyProject
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here
```

요구사항 파일도 함께 등록하려면 `--requirements`를 붙입니다.

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init AnotherProject --requirements ./requirements.md
```

프로젝트 이름과 기술 스택은 그대로 유지합니다. 이미 있는 파일도 임의로 덮어쓰지 않습니다.

**uv를 쓰지 않는 경우:** Python 3.10 이상과 `curl`이 있다면 GitHub의 실행 파일을 이용할 수 있습니다.

```bash
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init MyProject
```

원격 스크립트를 실행하기 전에는 [run.py](run.py)를 확인하세요. 다른 실행 방법과 Windows PowerShell 안내는 [프로젝트 적용 가이드](docs/installation.md)에 정리했습니다.

## 초기화한 다음에는?

생성된 문서만으로 업무 분석이 끝나는 것은 아닙니다. Cursor나 Claude Code 등 사용하는 AI 코딩 도구에서 프로젝트를 열고 다음과 같이 요청합니다.

> DD Business Discovery Skill을 읽고 요구사항 문서를 분석해 줘. 업무 목적과 사용자 행동을 먼저 정리하고, BDD 시나리오와 확인이 필요한 질문을 작성해 줘.

AI가 작성한 결과는 `docs/dd/`에 저장합니다. 현재 CLI는 AI 모델을 직접 호출하지 않으므로, **실제 업무 분석은 코딩 AI에 요청해야 합니다.**

문서가 만들어졌다면 구조를 검사해 볼 수 있습니다.

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent graph
```

- `check`: 원문 해시, ID 중복, 끊어진 참조 등 **구조 오류**를 검사합니다.
- `graph`: `model.json`에 연결된 레코드 관계를 JSON으로 보여줍니다. 그래프 DB는 필요하지 않습니다.

구조 검사를 통과해도 업무 의미나 요구사항의 정확성이 보장되지는 않습니다.

## DD-AGENT만 최신 버전으로 바꾸기

GitHub 저장소가 바뀌어도 프로젝트에 추가된 Skill과 문서는 자동으로 갱신되지 않습니다. 이미 적용한 프로젝트에서는 `init` 대신 `update`를 사용합니다.

먼저 변경할 파일을 확인합니다.

```bash
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
```

확인 후 현재 폴더에 적용합니다.

```bash
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

| 결과 | 의미 |
|---|---|
| `UPDATE` | 설치 후 수정하지 않은 관리 파일을 갱신 |
| `CURRENT` | 이미 최신 버전 |
| `CONFLICT` | 사용자가 수정했거나 이전 내용을 확인할 수 없어 보존 |
| `ABSENT` | 파일이 없으므로 자동 생성하지 않음 |

프로젝트 소스 코드와 업무 문서, `model.json`, 등록한 원문은 보존합니다. 관리 파일의 설치 상태는 `docs/dd/.dd-agent-install.json`에 기록합니다. 충돌 자동 병합과 데이터 마이그레이션은 아직 지원하지 않습니다.

## 프로젝트에 추가되는 파일

```text
MyProject/
├── AGENTS.md                         # 코딩 AI 작업 지침
├── README.md
├── .gitignore
├── docs/dd/
│   ├── index.md                      # 업무 문서 안내
│   ├── source-index.md               # 요구사항 출처 목록
│   ├── model.json                    # ID·상태·출처·관계의 정본
│   ├── 00-business-context.md        # 업무 목적과 맥락
│   ├── 01-behavior.md                # BDD 시나리오
│   ├── 02-requirements.md            # 요구사항
│   ├── 03-domain.md                  # 도메인 규칙
│   ├── 04-verification.md            # 검증 기준
│   ├── 05-evaluation.md              # 평가 항목
│   └── .dd-agent-install.json        # 업데이트 기준 해시
├── .agents/skills/dd-business-discovery/SKILL.md
├── .claude/skills/dd-business-discovery/SKILL.md
├── .cursor/skills/dd-business-discovery/SKILL.md
└── .dd-agent/                         # 원문 스냅샷과 출처 정보
```

위 구조는 기본값인 `--ai all` 기준입니다. `--ai cursor`, `--ai claude`, `--ai generic`을 지정하면 Skill 생성 위치가 달라집니다. 점(`.`)으로 시작하는 숨김 폴더는 `ls -la`로 확인할 수 있습니다.

## 설계 방향

DD는 BDD, SDD, DDD, TDD, EDD 등 여러 개발 관점을 함께 참고한다는 뜻입니다. 각각 독립된 에이전트를 만든다는 의미는 아닙니다.

| 관점 | 맡는 역할 |
|---|---|
| **BDD** | 업무 목적, 사용자 행동, 정상·예외 시나리오 |
| **SDD** | 시나리오에서 요구사항과 제약 도출 |
| **DDD** | 도메인 경계, 책임, 불변조건 |
| **TDD** | 요구사항에 맞는 테스트와 회귀 검증 |
| **EDD** | 사용자 의도 보존과 하네스 효율 평가 |

업무와 요구사항의 ID, 상태, 출처, 관계는 `docs/dd/model.json` 하나에서 관리합니다. Markdown 문서는 사람이 읽고 검토하는 용도이며, 관계 그래프는 필요할 때 계산합니다.

개발 실행은 향후 `Route → Implement → Verify → Record` 흐름과 단일 FSM으로 제어할 계획입니다. 작업 사이에 의존성이 생길 때만 DAG를 사용합니다. 이 **실행 제어 기능은 아직 설계 단계**입니다.

## 현재 지원 범위

| 구분 | 상태 |
|---|---|
| 새 프로젝트 생성·기존 프로젝트 적용 | 지원 |
| Skill·문서 생성, 원문 등록·해시 확인 | 지원 |
| `model.json` 구조 검사와 관계 조회 | 지원 |
| 기존 관리 파일 안전 업데이트 | 지원 |
| AI의 자동 업무 의미 분석·Clarify 승인/재개 | 미구현 |
| 개발 Flow/FSM, DAG, Worktree 병렬 실행 | 미구현 |
| 의미 충돌 판정과 EDD 자동 평가 | 미구현 |

Skill 구조는 Cursor, Claude Code, Codex, Gemini CLI 사용을 고려했습니다. 다만 각 도구에서 업무 분석이 끝까지 제대로 수행되는지는 아직 검증하지 않았습니다. ChatGPT 웹에서는 로컬 Skill을 자동으로 읽지 않습니다.

입력 문서는 MD, TXT, RST를 기본 지원합니다. PDF, DOCX를 읽으려면 별도 라이브러리가 필요합니다. 이전 버전에서 만든 Markdown을 `model.json`으로 자동 변환하는 기능도 아직 없습니다.

---

[프로젝트 적용 가이드](docs/installation.md) · [아키텍처](docs/architecture.md) · [구현 현황](docs/dd-implementation-status.md) · [로드맵](docs/roadmap.md) · [설계 결정 히스토리](docs/design-history.md) · [변경 내역](CHANGELOG.md)
