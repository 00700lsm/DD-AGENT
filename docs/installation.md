# DD-AGENT 설치 및 프로젝트 적용 가이드

DD-AGENT는 애플리케이션 프로젝트의 이름과 구현 언어에 영향을 주지 않는 **프로젝트별 하네스 초기화 도구**입니다. DD-AGENT를 받는 위치와 실제 개발 대상 프로젝트는 서로 다릅니다.

## 실행 환경

- **Python 3.10 이상**: GitHub ZIP이나 Git 클론을 받아 직접 실행할 때 필요
- **uv**: `uvx` 또는 `uv tool install` 방법을 선택할 때만 필요
- **pipx**: `pipx install` 방법을 선택할 때만 필요
- 원문 `.md`, `.txt`, `.rst`는 추가 Python 패키지 없이 처리
- `.pdf`, `.docx`는 별도 `documents` 의존성 필요

## 방법 비교

| 방식 | 준비물 | 도구를 받는 위치 | 사용 시점 |
|---|---|---|---|
| `uvx` 일회 실행 | uv | uv 캐시 | 빠른 프로젝트 초기화 |
| `uv tool install` | uv | uv 관리 도구 환경 | 여러 프로젝트에서 반복 사용 |
| `pipx install` | pipx | pipx 관리 환경 | Python 기반 독립 CLI 설치 |
| **ZIP 직접 다운로드** | Python | 사용자가 압축을 푼 폴더 | uv 없이, 설치 없이 사용 |
| **Git 클론** | Git + Python | 선택한 소스 경로 | 소스 확인·개선·업데이트 |
| `pip install .` | Python 가상환경 | 활성화한 가상환경 | 직접 받은 버전 고정 사용 |

## 1. GitHub ZIP 직접 다운로드 — 별도 설치 없이 적용

1. [저장소](https://github.com/00700lsm/DD-AGENT)에 접속합니다.
2. **Code → Download ZIP**을 클릭합니다.
3. 압축을 풀면 기본 브랜치 기준으로 `DD-AGENT-main` 등의 폴더가 생깁니다.
4. 터미널에서 **다운로드한 폴더로 이동**합니다. `ddagent/__main__.py`가 존재해야 합니다.

macOS / Linux:

```bash
cd ~/Downloads/DD-AGENT-main

# 새 프로젝트를 자유로운 이름으로 생성
python3 -m ddagent init ~/Developers/work/CustomerPortal --ai cursor

# 기존 프로젝트에 추가
python3 -m ddagent init ~/Developers/work/ExistingApp --ai cursor

# 요구사항 원문을 등록하며 적용
python3 -m ddagent init ~/Developers/work/CustomerPortal \
  --requirements ~/Documents/requirements.md

# 확인 (프로젝트 경로는 --project로 전달)
python3 -m ddagent check --project ~/Developers/work/CustomerPortal
python3 -m ddagent graph --project ~/Developers/work/CustomerPortal
```

Windows PowerShell:

```powershell
cd "$HOME\Downloads\DD-AGENT-main"

py -3 -m ddagent init "C:\dev\CustomerPortal" --ai cursor
py -3 -m ddagent check --project "C:\dev\CustomerPortal"
```

`--here`는 **현재 작업 폴더**에 적용합니다. 다운로드한 폴더에서 실행하면 하네스 소스 자체에 설치하므로, **위처럼 대상 프로젝트 경로를 인자로 전달**하세요.

## 2. Git 클론으로 직접 받은 경우

```bash
git clone https://github.com/00700lsm/DD-AGENT.git ~/tools/DD-AGENT
cd ~/tools/DD-AGENT

# ZIP 다운로드와 동일하게 Python 모듈 직접 실행
python3 -m ddagent init ~/Developers/work/CustomerPortal --requirements ~/Documents/requirements.md
```

Git 클론을 업데이트해도 이미 적용된 프로젝트의 수정 문서나 Skill이 **자동 갱신되지 않습니다.** 현재 `init`은 기존 파일을 보호하며, 안전한 프로젝트 업그레이드는 향후 구현 대상입니다.

## 3. uvx — 필요할 때 실행

```bash
uvx --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent init CustomerPortal
```

`uvx`는 도구를 별도로 전역 설치하지 않고 실행하는 방법입니다. 새로운 프로젝트명이 대상 경로가 됩니다.

## 4. uv tool / pipx — 한 번 설치하고 사용

```bash
uv tool install --from git+https://github.com/00700lsm/DD-AGENT.git dd-agent
# 또는
pipx install git+https://github.com/00700lsm/DD-AGENT.git

dd-agent init CustomerPortal
cd CustomerPortal
dd-agent check
```

`uv`나 `pipx` 중 하나만 있으면 됩니다. 둘 다 설치할 필요는 없습니다.

## 5. 로컬 다운로드 소스를 Python 가상환경에 설치

ZIP을 풀거나 Git으로 클론한 DD-AGENT 소스 폴더에서:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .

dd-agent init ~/Developers/work/CustomerPortal
```

Windows PowerShell은 가상환경의 `.venv\Scripts\python.exe`를 직접 사용하거나 활성화한 후 `python -m pip install .`을 실행하면 됩니다.

이 방식은 다운로드한 소스의 `pyproject.toml`과 패키지 템플릿 파일을 설치합니다. 현재 저장소는 PyPI에 배포되어 있다고 가정하지 않습니다.

## PDF / DOCX 요구사항

PDF/DOCX를 `--requirements`로 등록하려면 문서 지원 의존성을 추가해야 합니다.

- ZIP/클론 직접 실행: `python3 -m pip install pypdf python-docx` (가상환경 사용 권장)
- 로컬 소스 설치: `python -m pip install '.[documents]'`
- uvx: `uvx --from 'git+https://github.com/00700lsm/DD-AGENT.git[documents]' dd-agent init ...`

텍스트가 포함되지 않은 스캔 PDF는 별도 텍스트 추출이 필요합니다.

## 설치 결과 확인

```text
CustomerPortal/
├── README.md
├── AGENTS.md
├── .agents/skills/dd-business-discovery/SKILL.md
├── .claude/skills/dd-business-discovery/SKILL.md   # --ai 옵션에 따라
├── .cursor/skills/dd-business-discovery/SKILL.md   # --ai 옵션에 따라
├── docs/dd/
│   ├── model.json
│   ├── index.md
│   ├── source-index.md
│   ├── 00-business-context.md
│   ├── 01-behavior.md
│   ├── 02-requirements.md
│   ├── 03-domain.md
│   ├── 04-verification.md
│   └── 05-evaluation.md
└── .dd-agent/  # manifest·원문 스냅샷, Git 추적 제외
```

**프로젝트 이름을 DD-AGENT로 만들 필요는 없습니다.** 기존 앱 소스·README·사람이 편집한 DD 문서는 재초기화 시 덮어쓰지 않습니다.

## 초기화 다음 단계

1. 코딩 AI에 `DD Business Discovery Skill`을 읽고 요구사항 문서를 분석하라고 요청합니다.
2. 업무 정의와 BDD 시나리오 초안의 출처·미확정 사항을 검토합니다.
3. `docs/dd/model.json`에 ID·상태·관계를 기록합니다.
4. `dd-agent check`로 ID·출처·관계의 **구조**를 검사합니다.

자동 업무 의미 분석, 개발 Flow/FSM 실행, 프로젝트 간 자동 업그레이드는 아직 구현되지 않았습니다.
