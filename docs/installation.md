# 프로젝트 적용 가이드

DD-AGENT는 프로젝트 이름이나 구현 스택을 변경하지 않고 **업무·BDD 문서와 AI Skill을 적용**합니다. 설치 절차 대신 아래 두 실행 방식을 사용합니다.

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

## 2. GitHub Python 파일을 바로 실행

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

## 생성되는 파일

```text
CustomerPortal/
├── README.md
├── AGENTS.md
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
├── .agents/skills/dd-business-discovery/SKILL.md
├── .claude/skills/dd-business-discovery/SKILL.md
├── .cursor/skills/dd-business-discovery/SKILL.md
└── .dd-agent/  # Git 추적 제외
```

`--ai cursor` · `--ai claude` · `--ai generic` · `--ai all` 중 필요한 AI 환경을 선택할 수 있습니다. 기존 소스나 사람이 편집한 문서는 재초기화 시 덮어쓰지 않습니다.

## 주의

- 요구사항 MD/TXT/RST는 기본 지원합니다. PDF/DOCX 처리는 별도 `pypdf` 및 `python-docx` 의존성이 필요하며 원격 실행기는 이를 자동 설치하지 않습니다.
- AI 업무 해석은 코딩 AI의 Skill에 의해 수행됩니다. CLI는 파일 생성·출처 및 구조 검증만 담당하며 모델 학습이나 실행 Flow는 아직 구현되지 않았습니다.
