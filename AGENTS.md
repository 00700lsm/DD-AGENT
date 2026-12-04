# DD-AGENT 작업 규칙

- README.md, docs/architecture.md, docs/behavior-clarify.md, docs/versioning.md를 확인한다.
- 사용자 목적, 시나리오, 요구사항 ID를 변경과 연결한다.
- Behavior Clarify에서 기존 근거로 해결할 수 없는 업무 판단만 사용자에게 묻는다.
- 독립 브랜치/워크트리에서 병렬 개발하고 최신 main 기준 통합 후보를 재검증한다.
- AI는 의미적 충돌을 분석하고 하네스는 완료를 판정한다. 승인된 업무 규칙과 테스트를 임의로 약화하지 않는다.
- 모든 신규 커밋 제목에 [vMAJOR.MINOR.PATCH]를 포함한다. 릴리스 시 VERSION과 CHANGELOG를 갱신한다.
- 공개 저장소에 비밀값이나 내부 프로젝트 자료를 넣지 않는다.
