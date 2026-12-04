# DD-AGENT 로드맵

## Phase 1 — 업무 맥락과 BDD
- [x] 프로젝트별 독립 초기화 / 기존 프로젝트 적용
- [x] uvx 및 GitHub Python 파일 직접 실행
- [x] 요구사항 문서 수집·해시·출처 색인
- [x] AI Skill 및 업무/BDD/SDD/DDD/TDD/EDD 문서 템플릿
- [x] 단일 Skill의 단계별 사용 안내 및 영어 AI 지침 정책 (v0.6.2)
- [x] `/dd start` 호출 및 단계별 `references/*.md` 점진적 로딩 (v0.7.0)
- [x] 자동 Skill 선택·빈 입력 Clarify·읽기 전용 `/dd next` 안내 지침 (v0.7.1)
- [ ] LLM 비의존 상태 기반 확정적 단계 라우팅, 사용자 승인·재개 실행기
- [x] 단일 진입점과 내부 Flow·방법론 분리 (v0.8.0)
- [x] BDD·SDD·DDD·TDD·EDD 계약/절차 분리 및 구조 검사 (v0.9.0)
- [ ] 실제 프로젝트 샘플로 방법론별 절차 적용 품질 검증
- [ ] 반복 가능한 완료 조건의 결정론적 검사 확대
- [ ] 실제 코딩 AI 환경에서 Flow E2E 검증
- [ ] 코드 기반 상태 전이와 실행 증거 수집
- [x] 단일 구조화 정본 `docs/dd/model.json`과 기본 참조 검증
- [x] 조회 시 관계 그래프 계산 (`dd-agent graph`) — 별도 그래프 영속화 없음
- [ ] AI 기반 업무 의미의 자동 Clarify와 사용자 검토 루프
- [ ] 상세 레코드 스키마, 업무 시나리오 상태 전이, 변경 영향 역탐색
- [ ] CLI의 순차 질문·중단/재개·다중 시나리오 관리
- [x] 초기 관리 파일 해시 기반 안전한 `dd-agent update` 및 dry-run (v0.6.0)
- [ ] 데이터 모델 스키마 버전 마이그레이션, 충돌 자동 병합, 롤백

## Phase 2 — SDD·DDD
BDD에서 명세/도메인 도출, 출처 연결·파급 분석 강화. 정본은 계속 하나만 사용.

## Phase 3 — 개발 Flow
`Route → Implement → Verify → Record` 고정 흐름과 작업 FSM. **필요한 작업 의존성이 있는 경우에만 DAG**. Flow별 상태공간 엔진이나 그래프 DB는 만들지 않는다.

## Phase 4 — 병렬 실행
Worktree 독립 구현, Git Rebase, AI Reconciliation, Merge Queue, 최신 SHA 검증.

## Phase 5 — EDD
BDD 충족률, 의미적 회귀, 비용·HITL·재작업률 등을 고정 평가셋으로 비교하고 하네스 복잡성을 측정.
