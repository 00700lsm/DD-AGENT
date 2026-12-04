# 2026-12-04: 사람이 읽는 문서의 한국어 윤문 규칙

- 날짜: 2026-12-04 (KST)
- 구분: 작업 규칙 변경
- 상태: 저장소 지침과 신규 프로젝트에 주입하는 지침 반영
- 기준: v0.6.1

## 배경

문서를 사람이 읽기 쉬운 한국어로 작성하기 위해 `korean-humanizer` 스킬을 활용한다. 단, AI용 지침·구조화 데이터까지 같은 방식으로 윤문하면 명령어·스키마·식별자가 훼손될 수 있다.

## 결정

- README, 사용 가이드, 아키텍처 및 설계 문서, 히스토리, 사람이 검토하는 업무 문서는 공개 전에 **korean-humanizer의 실제 지침**으로 윤문한다.
- `AGENTS.md`, `SKILL.md`, JSON/YAML, 소스 코드, 테스트 입력, 그대로 인용한 원문에는 적용하지 않는다.
- 문체만 고친다. 요구사항, ID·경로·명령어, 사실관계, 버전, 날짜는 유지한다.
- 스킬 원본은 [SKILL.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/SKILL.md)이며 윤문 규칙은 [instruction.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/instruction.md)이다. 기능 소개문이 아니라 실제 지침을 읽는다.
- 외부 스킬을 읽을 수 없는 경우 해당 제약을 명시한다. 외부 의존성을 새 Python 패키지에 강제하지 않는다.
- DD-AGENT 저장소의 `AGENTS.md`뿐 아니라, 새 프로젝트에 생성하는 `AGENTS.md` 관리 블록에도 위 방침을 간단히 넣는다. 이전 프로젝트는 `dd-agent update --here`로 사용자 수정이 없는 관리 블록만 안전하게 갱신할 수 있다.

## 구현과 검증

`ddagent/bootstrap.py`의 생성 지침, `AGENTS.md`와 관련 테스트를 변경했다. 코딩 AI에 대한 작업 **규칙**이며, CLI가 문서를 자동으로 윤문하는 실행 엔진을 도입한 것은 아니다. `model.json` 스키마와 업무 데이터 저장 규칙은 변경하지 않았다.
