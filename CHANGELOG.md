# Changelog

## [Unreleased]
- Route → Implement → Verify → Record 흐름은 유지하고, Route에 선택적 기술·경험 설계(DES)와 Design Readiness 검토 추가.
- Architecture, Data/Database, API, UX/UI, Infrastructure, Security 설계 템플릿과 다중 컴포넌트 구현 계획 템플릿 추가.
- Implement에서 Task 범위·완료 조건·실제 의존성을 계획하도록 지침 보강.
- docs/dd 전체와 model.json을 매번 프롬프트에 넣지 않도록 선택적 컨텍스트 로딩 규칙 추가.
- dd-agent graph에 --focus/--depth를 추가해 관련 관계만 제한적으로 조회.
- DES의 Design Readiness는 Route에서, 실제 구현과 설계의 정합성 검토는 Verify에서 수행하도록 분리.
- GitHub 직접 실행 패키지(run.py)에 DES 계약과 새 문서 템플릿 포함.
- AI가 일반적인 저위험 구현 선택을 자율적으로 처리하고 판단 근거를 기록하는 HITL 정책 정의.
- 사용자 의도·업무 정책·보안·파괴적 변경 등 인간 결정 게이트와 Draft PR 기준 문서화.
- 작업자 계층, 작업 단위 브랜치, PR 기반 인간 최종 검토 흐름 문서화.
- Worktree 자동화는 보류하고, 현재 v0.9.0에 멀티 워커/PR 자동화 런타임이 포함되지 않음을 명시.

## [0.9.0] - 2026-12-04
- BDD·SDD·DDD·TDD·EDD를 method.json 계약과 procedure.md 절차로 분리.
- 공통 계약 구조 검사 추가. 의미적 판단이나 실제 테스트 실행을 대신하지 않음.
- Skill 설치·안전 갱신·원격 실행 패키지에 방법론 모듈 반영.

## [0.8.0] - 2026-12-04
- 사용자 진입점은 /dd start로 통일하고 상태 안내는 Route로 흡수.
- Route/Implement/Verify/Record와 BDD·SDD·DDD·TDD·EDD 지침 분리.
- Verify 실제 검사와 Record 증거 기반 평가 안내. 코드 기반 FSM은 미구현.
- README에서 AI 채팅 사용법과 터미널 관리 CLI를 분리.
- 신규 Flow 파일 설치·갱신 및 배포 테스트 보강.

## [0.7.1] - 2026-12-04
- 업무·요구사항 작업에서 명시적 Skill 호출 없이 단계 지침을 활용하도록 라우팅 규칙 보완(호스트 AI의 자동 선택은 보장되지 않음).
- 요구사항 문서와 프로젝트 목표가 없으면 start가 한 가지 핵심 질문을 하고, 문서 없이도 자유 형식의 업무 목표로 시작 가능.
- 읽기 전용 /dd next(Codex: $dd next)를 추가해 현재 상태와 다음 단계를 추천. CLI의 check 및 EDD 평가와 역할 분리.
- 단계별 자동 진행은 막힘 없는 범위로 제한하며, 의미적 승인·독립 실행 FSM은 계속 미구현.

## [0.7.0] - 2026-12-04
- /dd start로 업무 맥락 탐색 단계 호출명을 변경하고 기존 business 호출 예시 제거.
- 공통 Skill은 짧은 진입점으로 정리하고 단계별 지침은 references/*.md로 분리해 필요한 단계만 읽도록 구성.
- Verify(요구사항 충족 검증)와 EDD(성과·개발 품질 평가)의 책임을 별도 참조 지침으로 명시.
- 기존 dd-business-discovery 관리 Skill은 검증된 원본에 한해 /dd로 안전하게 이전하고 변경된 파일은 보존.
- Windows/Linux 테스트와 원격 run.py에서 단계별 참조 파일을 설치하도록 보강.

## [0.6.2] - 2026-12-04
- 단계별 DD Business Discovery Skill 사용 지침을 영어로 정리하고 실제 단계별 실행과 미구현 자동 실행을 구분.
- AI 간 문서는 영어, 사람 검토용 문서는 한국어로 작성하도록 AGENTS.md 생성 규칙 변경.
- README에 단계별 Skill 적용 예시 및 현재/향후 구조 다이어그램 복원.

## [0.6.1] - 2026-12-04
- 사람이 읽는 한국어 문서는 korean-humanizer 실제 지침에 따라 윤문하도록 AGENTS.md 규칙 추가.
- 신규 프로젝트의 AGENTS.md 관리 블록에도 같은 작성 방침 반영. AI 지침·코드·정본 데이터는 적용 제외.

## [0.6.0] - 2026-12-04
- dd-agent update [--here|--project PATH] [--dry-run]로 관리 Skill/템플릿 해시 기반 안전 갱신.
- docs/dd/.dd-agent-install.json에 관리 파일별 기준 SHA-256 저장, 사용자 변경 및 모델 정본 보존.
- v0.5.1 Skill을 변경하지 않은 기존 프로젝트에 대한 갱신 호환.
- Windows PowerShell 사용 가이드 및 GitHub Actions Windows/Python 버전 매트릭스 추가.

## [0.5.1] - 2026-12-04
- DD-AGENT 이름의 배경과 BDD/SDD/DDD/TDD/EDD 역할, Business Context 우선 이유 기록.
- 그래프·단일 정본·개발 FSM의 선택 과정 및 agentic-core 변경 이력과 참고 구조 문서화.
- DD별 실제 구현/미구현 상태를 독립 문서로 정리하고 README에 연결.

## [0.5.0] - 2026-12-04
- GitHub raw run.py 직접 실행 진입점 추가 (패키지 설치 없이 임시 코드 실행).
- README의 사전 도구 설치 지침을 제거하고 uvx/원격 Python 두 방식으로 단순화.
- 원격 아카이브 검증과 CLI 실행 회귀 테스트 추가.

## [0.4.1] - 2026-12-04
- 프로젝트별 독립 적용 방식을 중심으로 README 표현 정리.
- uvx 이외에 uv tool, pipx, Git 클론, ZIP 직접 다운로드, 로컬 Python 실행 및 가상환경 설치 방법 문서화.
- ZIP 소스에서 설치 없이 Python 모듈로 대상 프로젝트를 초기화하는 경로를 회귀 테스트에 추가.

## [0.4.0] - 2026-12-04
- 단일 레코드 정본 model.json 도입 및 기본 참조·상태·출처 무결성 검사.
- dd-agent graph로 저장 없이 관계 그래프를 필요할 때 계산.
- BDD 데이터 모델과 개발 Flow/FSM의 책임 구분, 필요 시 DAG만 사용하도록 아키텍처 정리.
- 초기화 Skill·문서 인덱스·README·로드맵·검증 테스트 동기화.
- 의미적 검증, 개발 Flow 및 변경 영향도 자동 분석은 아직 미구현.

## [0.3.0] - 2026-12-04
- 새 프로젝트 생성과 기존 프로젝트에 대한 독립 적용.
- GitHub에서 직접 CLI 실행하여 하네스 저장소 클론 불필요.
- 기존 파일을 보존하고 프로젝트별 이름으로 README 생성.
- AI Skill 설치 대상 선택과 CLI 회귀 테스트 추가.

## [0.2.0] - 2026-12-04
- Phase 1 요구사항 문서 등록 및 AI Skill 프로젝트 초기화.
- 업무 정의·BDD·SDD·DDD·TDD 검증·EDD 문서의 근거 ID 연결 템플릿.
- 원문 비추적 스냅샷, SHA-256 검증, 테스트 및 CI.

## [0.1.0] - 2026-12-04
- BDD 중심 아키텍처, Behavior Clarify, 그래프·버전 정책 초안.
