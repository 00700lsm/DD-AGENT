# DD-AGENT 개발 규칙

- 사용자 목적과 실제 업무를 먼저 정의하고 BDD 시나리오에서 기능을 도출한다.
- 문서의 ID·상태·관계는 대상 프로젝트의 `docs/dd/model.json`을 단일 정본으로 사용한다. Markdown은 사람이 읽는 설명/검토 자료다.
- 그래프는 `dd-agent graph`로 필요할 때 계산한다. 독립 그래프 저장소, 온톨로지, Flow별 상태 모델을 만들지 않는다.
- 개발 실행은 후속 Flow `Route → Implement → Verify → Record` 및 단일 FSM으로 제어한다. 의존성이 생길 때만 DAG를 사용한다.
- Phase 1 AI 지침의 원천은 `ddagent/templates/SKILL.md`. 생성 문서/호스트별 스킬과 원천 간 버전 불일치를 관리해야 한다.
- 출처는 `SRC-*`로 연결하고 불확실한 업무 정책을 사실로 만들지 않는다. `dd-agent check`는 기계적 구조 검사일 뿐 의미 검증이 아니다.
- 독립 구현 시 의미적 충돌은 AI가 조정하되 최종 Merge는 변경본 SHA와 독립 검증 결과로 판정한다(후속 구현).
- 커밋 제목에는 `[vMAJOR.MINOR.PATCH]`를 명시한다. 릴리스 시 VERSION과 CHANGELOG를 변경한다.
- 사용자 프로젝트의 기존 파일과 기밀 자료를 보호한다.
