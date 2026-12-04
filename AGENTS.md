# DD-AGENT 개발 규칙

## 변경·논의 히스토리 기록 (필수)

- DD-AGENT 관련 설계 대화, 결정, 대안, 보류·철회, 구현, 테스트 결과를 `docs/history/`에 날짜·주제별로 기록한다. 코드 변경이 없더라도 이후 설계에 영향을 주는 개념 논의는 남긴다.
- 작업 시 `docs/history/README.md`의 운영 원칙을 따르고, 가능한 `docs/history/TEMPLATE.md`로 작성한다.
- 이력을 덮어써서 과거 결정을 소급 변경하지 않는다. 후속 정정·결정 변경은 새 이력으로 작성해 연결한다.
- 저장소를 수정할 때 관련 이력을 같은 커밋에 추가하고 색인을 갱신한다. 기록에 구현/설계/미검증을 명확히 분리한다.
- 업무 자료/비밀은 히스토리로 복사하지 않는다.

## 사람이 읽는 한국어 문서 윤문 (필수)

- **적용 대상:** README, 사용 가이드, 설계 문서, `docs/history/` 기록, 사람이 검토하는 `docs/dd/*.md`, CHANGELOG, 사용자에게 공개할 설명 문구. 새로 작성하거나 수정한 부분은 공개·커밋 전에 **`korean-humanizer` 스킬의 실제 윤문 지침**을 적용한다.
- **적용 제외:** AI가 읽는 `AGENTS.md`, `SKILL.md`, 프롬프트·규칙 파일, JSON/YAML·스키마, 코드·명령어·테스트 데이터, 인용 원문. 기술적 정확성이 필요한 부분을 문체 때문에 바꾸지 않는다.
- **스킬 원본:** [korean-humanizer/SKILL.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/SKILL.md). `npx -y @nomadamas/k-skill@0 instruct korean-humanizer`를 사용하거나, 실행할 수 없는 환경에서는 [실제 instruction.md](https://github.com/NomaDamas/k-skill/blob/main/korean-humanizer/instruction.md)를 읽고 동일한 기준으로 윤문한다. **기능 소개문만 보고 적용했다고 주장하지 않는다.**
- **윤문 원칙:** 번역체·상투어·과한 명사화·피동·불필요한 강조·반복을 줄이되, **의미·사실·수치·날짜·링크·경로·코드·표준 용어는 그대로 보존**한다. 원래의 기술 문서 문체를 유지하고 억지로 구어체로 바꾸지 않는다.
- 스킬을 읽지 못한 경우 적용했다고 말하지 않고 그 한계를 남긴다. 윤문을 이유로 사용자 요구사항이나 결정 사항을 임의로 바꾸지 않는다.

## 개발 기준

- 사용자 목적과 실제 업무를 먼저 정의하고 BDD 시나리오에서 기능을 도출한다.
- 문서의 ID·상태·관계는 대상 프로젝트의 `docs/dd/model.json`을 단일 정본으로 사용한다. Markdown은 사람이 읽는 설명/검토 자료다.
- 그래프는 `dd-agent graph`로 필요할 때 계산한다. 독립 그래프 저장소, 온톨로지, Flow별 상태 모델을 만들지 않는다.
- 개발 실행은 후속 Flow `Route → Implement → Verify → Record` 및 단일 FSM으로 제어한다. 의존성이 생길 때만 DAG를 사용한다.
- Phase 1 AI 지침의 원천은 `ddagent/templates/SKILL.md`. 생성 문서/호스트별 스킬과 원천 간 버전 불일치를 관리해야 한다.
- 출처는 `SRC-*`로 연결하고 불확실한 업무 정책을 사실로 만들지 않는다. `dd-agent check`는 기계적 구조 검사일 뿐 의미 검증이 아니다.
- 독립 구현 시 의미적 충돌은 AI가 조정하되 최종 Merge는 변경본 SHA와 독립 검증 결과로 판정한다(후속 구현).
- 커밋 제목에는 `[vMAJOR.MINOR.PATCH]`를 명시한다. 릴리스 시 VERSION과 CHANGELOG를 변경한다.
- 사용자 프로젝트의 기존 파일과 기밀 자료를 보호한다.
