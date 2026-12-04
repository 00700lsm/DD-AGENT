# Business Context & Behavior Clarify (Phase 1)

## 사용자가 해야 할 일
1. 요구사항 문서를 준비한다. 대상 프로젝트명은 자유롭게 정한다.
2. `dd-agent init <프로젝트명> --requirements <파일>`로 새 프로젝트를 만들거나, 기존 프로젝트에서 `dd-agent init --here`를 실행한다.
3. AI에게 `dd-business-discovery` Skill을 사용해 업무 정의 및 BDD 시나리오를 작성하도록 요청한다.
4. AI의 추론을 검토하고 근거 없는 업무 결정만 답한다.

## 문서 및 기계 표현
- 원문 스냅샷과 해시: `.dd-agent/sources/`, `manifest.json`
- 업무 정의: `docs/dd/00-business-context.md` (BUS/GOAL)
- BDD: `docs/dd/01-behavior.md` (SCN, Q)
- SDD: `docs/dd/02-requirements.md` (REQ)
- DDD: `docs/dd/03-domain.md` (DOM)
- 검증 및 평가: `docs/dd/04-verification.md`, `05-evaluation.md`
- 근거 링크: SRC → BUS/GOAL → SCN → REQ → DOM/CHK → EVAL

## 제한
CLI는 문서 파일을 추출·등록하고 템플릿을 설치한다. 의미 분석·진정한 학습/파인튜닝·Behavior Graph 계산은 아직 자동 구현되지 않았다. AI 코딩 도구가 Skill을 읽어 문서를 작성하되 업무적 의미의 확정은 사용자가 한다.
