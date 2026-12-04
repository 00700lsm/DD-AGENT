# 2026-12-04 · uvx 초기화 결과와 하네스 구현 범위 점검

- 날짜: 2026-12-04 (KST)
- 구분: 사용자 초기 실행 점검 / 현재 기능 범위 확인
- 상태: 코드와 사용자가 제시한 터미널 화면 대조, 로컬 생성물 전체 검증은 미실시
- 기준: DD-AGENT v0.5.1
- 연관: [AI 도구 호환성 점검](2026-12-04-ai-tool-compatibility-audit.md) · [후속 우선순위](2026-12-04-history-policy-and-next-steps.md)

## 질문과 관찰

사용자가 `uvx`로 `MyProject`를 생성한 뒤 일반 파일 목록에서 `AGENTS.md`, `README.md`, `docs/`만 보이는 것을 확인하고, 하네스가 너무 간단하게 구성되는 것은 아닌지 질문했다. `docs/` 안에는 `dd/`가 보인다.

**판정:** 보이는 항목은 현재 초기화 구조와 부합한다. 다만 `ls` 및 일반 `ll` 출력만으로 숨김 폴더의 생성 여부는 확인할 수 없다.

## 실제 초기화 코드의 산출물

`ddagent/bootstrap.py`의 `_install_templates`와 `initialize`는 기본 `--ai all`일 때 다음 파일을 생성한다.

```text
MyProject/
├── README.md
├── AGENTS.md
├── .gitignore
├── .agents/skills/dd-business-discovery/SKILL.md
├── .claude/skills/dd-business-discovery/SKILL.md
├── .cursor/skills/dd-business-discovery/SKILL.md
├── .dd-agent/manifest.json
└── docs/dd/
    ├── index.md
    ├── source-index.md
    ├── model.json
    ├── 00-business-context.md
    ├── 01-behavior.md
    ├── 02-requirements.md
    ├── 03-domain.md
    ├── 04-verification.md
    └── 05-evaluation.md
```

`--ai` 옵션에 따라 호스트별 Skill 생성 범위는 달라진다. `--requirements` 없이 실행하면 출처 대장은 비어 있으며, 업무 분석 결과·실제 앱 소스 코드는 생성되지 않는다.

로컬 확인 명령:

```bash
cd ~/Developers/test/MyProject
ls -la
find . -maxdepth 5 -type f | sort
ls -la docs/dd
```

## 구조에 대한 판단

- 프로젝트에 문서와 코딩 도구용 Skill을 주입하는 **초기화 도구**로서는 의도한 결과.
- **실행 가능한 완성형 에이전트 하네스**로서는 아직 미완성. 특히 자동 Business Discovery, Clarify, 개발 Flow/FSM 실행기, 테스트 자동화, DAG·Worktree 통합이 없다.
- `AGENTS.md`가 AI에게 Skill을 읽으라고 안내하더라도 실제로 Skill을 읽고 작업했는지는 해당 코딩 도구에서 별도 확인해야 한다.
- `uvx`는 DD-AGENT CLI를 실행하는 방식이지, 프로젝트 루트에 DD-AGENT Python 패키지 전체를 복사해 두는 설치 방식이 아니다.

## 다음 검증

1. `ls -la`와 `find`로 숨김 파일까지 생성됐는지 확인.
2. `dd-agent check`로 현재 구조 및 등록 근거 검사.
3. 샘플 요구사항을 `--requirements`로 등록한 테스트 프로젝트에서 Skill을 실제 실행하고 BDD → REQ → CHK → `model.json` 추적성 검사.
4. 누락·오작동을 바탕으로 초기화 UX와 런타임 구현 범위를 결정.

**이번 기록은 원격 GitHub 소스 확인과 터미널 화면 기반 판단이며 사용자 로컬 프로젝트 전체를 직접 읽거나 E2E 테스트한 결과는 아니다.**
