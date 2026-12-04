# DD-AGENT 관리 CLI 가이드

DD-AGENT는 프로젝트 이름이나 구현 스택을 변경하지 않고 **업무·BDD 문서와 AI Skill을 적용**합니다. 설치 절차 대신 아래 두 실행 방식을 사용합니다.

이 문서는 터미널에서 쓰는 관리 CLI의 사용법입니다. AI 채팅창의 `/dd start`와 구분합니다.

| 명령 | 역할 |
|---|---|
| `init` | 프로젝트 초기화 |
| `update` | 관리 파일 갱신 |
| `status` | 근거 문서 상태 확인 |
| `check` | 출처 및 모델 구조 검사 |
| `graph` | 관계 조회 |

## 1. uvx로 실행

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init CustomerPortal

# 기존 프로젝트
cd CustomerPortal
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init --here

# 기존 요구사항 파일 함께 등록
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init NewProject --requirements ./requirements.md
```

uv가 있는 환경에서 바로 실행할 수 있습니다.

## 2. 기존 프로젝트의 안전한 업데이트

DD-AGENT CLI를 최신 코드로 실행하는 것과 프로젝트에 생성된 파일 갱신은 다릅니다. 업데이트할 때는 `init` 대신 **`update`**를 사용하세요.

```bash
cd MyProject
# 먼저 무엇이 바뀌는지 확인
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
# 충돌 없는 관리 파일만 갱신
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
```

`--project PATH`를 사용해 다른 프로젝트를 지정할 수도 있습니다. 업데이트는 **CLI 코드 자체를 프로젝트에 설치하지 않습니다.** 관리 파일의 출처/해시는 `docs/dd/.dd-agent-install.json`에 기록합니다.

- `UPDATE`: 설치한 원본과 같은 상태라 안전하게 최신 파일로 교체.
- `CURRENT`: 이미 최신.
- `CONFLICT`: 설치 기록과 다르게 수정됐거나 기존 설치 이력을 증명할 수 없어 보존. 종료 코드 1.
- `INSTALL`: 새 관리 지침 추가.
- `MIGRATE`: 검증된 기존 Skill 경로 이전.
- `ABSENT`: 이미 관리하던 파일을 삭제했거나 설치 대상이 아님.
- `model.json`과 `.dd-agent/sources/`, 원문, 사용자 코드, 기존 README는 절대 업그레이드 대상에 넣지 않음.
- 기존 v0.5.1 프로젝트는 설치 기록이 없어도 **내용이 변경되지 않은 v0.5.1 Skill**을 식별해 갱신합니다. 수정된 Skill/업무 문서는 자동 교체하지 않습니다.
- 다중 파일 전체 롤백, 임의 버전 템플릿 마이그레이션과 의미적 충돌 병합은 아직 지원하지 않습니다.

## 3. Windows (PowerShell)

Windows 10 이상에서 PowerShell로 `uv`를 설치합니다.

```powershell
winget install --id=astral-sh.uv -e
uv --version

uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init MyProject
Set-Location .\MyProject

uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --dry-run
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent update --here
uvx --refresh --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check
```

위 명령은 Windows PowerShell 또는 PowerShell 7에서 동일하게 사용할 수 있습니다. Unix의 `curl | python3` 명령은 PowerShell 기본 절차가 아니므로, Windows에서는 `uvx` 방식이 권장됩니다. `run.py` 직접 실행이 필요하면 먼저 파일을 다운로드하고 Python 3.10 이상으로 실행하세요. macOS/Linux/Windows 전부 같은 Python 패키지와 템플릿을 사용합니다.

## 4. GitHub Python 파일을 바로 실행

Python은 원격 URL을 직접 실행할 수 없으므로 GitHub의 Raw 파일을 curl로 읽어 Python 표준 입력에 전달합니다.

```bash
# 새 프로젝트
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init CustomerPortal

# 기존 프로젝트
cd CustomerPortal
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init --here

# 요구사항 파일 함께 등록
curl -fsSL https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py | python3 - init NewProject --requirements ./requirements.md
```

실행기는 GitHub 소스 아카이브에서 필요한 파일만 임시로 받으며 완료 후 정리합니다. Python 3.10 이상 및 인터넷 접속이 필요합니다.

원격 코드를 실행하기 전에는 [run.py](https://github.com/00700lsm/DD-AGENT/blob/main/run.py)를 확인하세요. 직접 다운로드해 확인하고 실행할 수도 있습니다.

```bash
curl -fsSL -o dd-agent-run.py https://raw.githubusercontent.com/00700lsm/DD-AGENT/main/run.py
python3 dd-agent-run.py init CustomerPortal
```

원격 실행은 해당 계정 권한으로 코드가 실행되는 방식입니다. 신뢰할 수 있는 저장소인지 확인하고 사용하세요. 버전 재현성이 중요한 환경에서는 변경되는 main보다 검증된 커밋을 지정해야 합니다.

## 5. 상태·구조 검사·관계 조회

프로젝트 루트에서 실행합니다.

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent status
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent check
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent graph
```

`check`는 구조 검사이며 업무 의미나 애플리케이션 테스트의 통과를 보장하지 않습니다.

## 생성되는 파일

```text
CustomerPortal/
├── README.md
├── AGENTS.md
├── docs/dd/
│   ├── model.json
│   ├── index.md
│   ├── .dd-agent-install.json  # 관리 파일의 설치 해시
│   ├── source-index.md
│   ├── 00-business-context.md
│   ├── 01-behavior.md
│   ├── 02-requirements.md
│   ├── 03-domain.md
│   ├── 04-verification.md
│   └── 05-evaluation.md
├── .agents/skills/dd/SKILL.md
├── .claude/skills/dd/SKILL.md
├── .cursor/skills/dd/SKILL.md
└── .dd-agent/  # Git 추적 제외
```

`--ai cursor` · `--ai claude` · `--ai generic` · `--ai all` 중 필요한 AI 환경을 선택할 수 있습니다. 기존 소스나 사람이 편집한 문서는 재초기화 시 덮어쓰지 않습니다.

## 주의

- 요구사항 MD/TXT/RST는 기본 지원합니다. PDF/DOCX 처리는 별도 `pypdf` 및 `python-docx` 의존성이 필요하며 원격 실행기는 이를 자동 설치하지 않습니다.
- AI 업무 해석은 코딩 AI의 Skill에 의해 수행됩니다. CLI는 초기화·갱신·출처 및 구조 검사를 담당합니다. 개발 Flow는 AI Skill 지침이며 코드 기반 실행기는 아직 없습니다.
