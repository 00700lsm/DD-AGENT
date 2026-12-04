# DD-AGENT 로드맵

## Phase 1 — 업무 발견과 Behavior Clarify
- [x] Spec Kit형 새 프로젝트 생성/기존 프로젝트 주입 (`init MyProject`, `init --here`)
- [x] 문서 기반 프로젝트 초기화 CLI (md, txt, rst, PDF/DOCX 옵션 지원)
- [x] 출처 스냅샷, SHA-256 및 문서 근거 대장
- [x] AI Skill 설치 (.agents, .claude, .cursor)
- [x] Business Context → BDD → SDD → DDD → 검증 → EDD 연결 템플릿
- [x] 원문 보존, 재초기화 시 기존 문서 편집 보존, 구조 검증 및 단위 테스트
- [ ] 모델 기반 업무 의미 추론의 실제 자동 실행 및 Human 검토 루프
- [ ] 구조화된 Behavior Graph와 상태 전이 스키마
- [ ] 사용자 자연어 순차 질문·중단/재개 CLI

## Phase 2 — SDD 및 도메인
시나리오에서 요구사항/도메인 구조를 생성하고 변경 영향과 출처를 추적.

## Phase 3 — 실행 제어
DAG, 작업 상태 머신, TDD·BDD 증거 기반 완료 판정.

## Phase 4 — 병렬 개발
Worktree, Rebase, AI Reconciliation, Merge Queue.

## Phase 5 — EDD
동일 과제 반복 평가, Contract-first 대비 의도 보존·HITL·비용 검증.
