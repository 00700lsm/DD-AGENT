# 단일 진입점과 개발 Flow 적용

- 날짜: 2026-12-04 (KST)
- 버전: v0.8.0
- 이전 논의: [단일 진입점 제안](2026-12-04-single-entry-methodology-proposal.md)

사용자 승인에 따라 `/dd start`만 기본 호출로 안내한다. 이전 단계 인자는 일반 의도로 처리하고 상태 안내는 Route에서 읽기 전용으로 제공한다. Flow는 Route → Implement → Verify → Record이며 BDD·SDD·DDD·TDD·EDD는 내부 규칙이다. Verify는 실제 가능한 검사, Record는 근거 기반 평가를 안내한다.

AI 채팅 명령과 터미널 관리 CLI는 README에서 구분한다. `dd-agent`의 상세 명령은 관리 CLI 가이드에 모은다. 관리 CLI는 유지하며 구조 검사를 애플리케이션 검증과 혼동하지 않는다.

신규 Flow 파일과 TDD 참조를 설치·갱신 대상으로 추가한다. 기존 사용자의 참조 파일은 삭제하지 않는다. 기존 모델 스키마와 업무 데이터는 유지한다. 코드 기반 FSM, 독립 평가 수집, AI 환경별 실제 실행 검증은 후속 작업이다.
