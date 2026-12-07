# DD-AGENT 히스토리 관리 규칙

이 폴더는 설계/구현/검증 과정의 결정과 논의 맥락을 보존한다. [전체 설계 배경](../design-history.md), [로드맵](../roadmap.md)과 함께 읽는다.

## 기본 원칙

1. **DD-AGENT 관련 논의와 작업을 계속 기록한다.** 아키텍처 선택, 대안 비교, 단순 기술 질문에서 확립된 개념, 요구사항 변경, 구현·테스트 결과, 보류·철회 결정이 대상이다. 프로젝트와 무관한 일반 대화는 여기 남기지 않는다.
2. **날짜 + 주제**로 Markdown 파일을 생성한다. 같은 날 다른 주제를 논의했다면 파일을 분리한다. 예: \`YYYY-MM-DD-fsm-knowledge-graph-ontology.md\`.
3. **과거 기록을 사후에 덮어쓰지 않는다.** 정정이나 결정 변경이 생기면 새 기록을 작성하고 이전 기록을 교차 링크한다. 사실 오류 수정 시에는 정정 사실과 근거를 명시한다.
4. 결론이 없더라도 검토한 대안, 남은 질문, 현재 상태를 기록한다. 제안·승인·실제 구현을 혼동하지 않는다.
5. 기록에는 **배경, 질문, 대안, 선택한 결론, 이유, 영향 범위, 구현 여부, 남은 과제와 검증 기준**을 가능한 범위에서 포함한다. 근거가 있는 GitHub 이슈·PR·커밋도 연결한다.
6. 기능·문서·설계 변경을 저장소에 반영할 때는 해당 작업의 히스토리를 **같은 커밋에서 추가**하는 것을 기본으로 한다. 개념적 질의만 있는 경우에도 DD-AGENT의 향후 설계에 영향을 주는 논의를 기록한다.
7. 실험값과 성능 수치를 추정해 사실처럼 적지 않는다. 공개 히스토리에 개인정보·고객 데이터·원문 기밀을 복사하지 않는다.
8. 히스토리는 의사결정 이력이다. **현재 유효한 설계의 정본은 \`docs/architecture.md\`, 미완료 과제 정본은 \`docs/roadmap.md\`**이다. 대상 프로젝트의 업무/요구사항 정본은 \`docs/dd/model.json\`으로 별개다.

## 기록 템플릿

[기록 템플릿](TEMPLATE.md)을 복사해 작성한다. 불필요한 절은 비워두거나 생략해도 된다.

## 날짜별 기록

- [2026-12-07 · Route 유지, 기술 설계 단계와 선택적 컨텍스트 로딩](2026-12-07-design-phase-and-context-loading.md)

- [2026-12-06 · 질문 최소화 원칙 유지와 PR 종속성 관리 보류](2026-12-06-question-minimization.md)
- [2026-12-04 · 방법론 계약과 절차 모듈 구현](2026-12-04-method-contracts.md)

- [2026-12-04 · 단일 진입점과 개발 Flow 적용](2026-12-04-single-entry-flow.md)
- [2026-12-04 · 단일 진입점과 내부 개발 규칙 분리 제안](2026-12-04-single-entry-methodology-proposal.md)
- [2026-12-04 · 명시적 호출 최소화와 next 안내](2026-12-04-implicit-routing-and-next.md)
- [2026-12-04 · start 호출과 단계별 참조 파일 분리](2026-12-04-start-and-stage-references.md)
- [2026-12-04 · 단계별 Skill 사용법 및 AI 간 영어 지침 규칙](2026-12-04-stage-skill-language-policy.md)
- [2026-12-04 · README GitHub 화면 구성 및 가독성 개선](2026-12-04-readme-layout.md)
- [2026-12-04 · README korean-humanizer 실제 윤문 반영](2026-12-04-readme-humanizer-applied.md)
- [2026-12-04 · 사람이 읽는 문서에 korean-humanizer 윤문 규칙 적용](2026-12-04-human-facing-document-style-rule.md)
- [2026-12-04 · 안전 업데이트와 Windows 지원](2026-12-04-safe-update-windows.md)
- [2026-12-04 · uvx 업데이트 한계와 향후 update 명령](2026-12-04-uvx-update-limitation.md)
- [2026-12-04 · uvx 초기화 결과와 하네스 구현 범위 점검](2026-12-04-uvx-scaffold-review.md)
- [2026-12-04 · AI 코딩 도구 범용성 및 호환성 점검](2026-12-04-ai-tool-compatibility-audit.md)
- [2026-12-04 · FSM / 지식 그래프 / 온톨로지의 역할 분리](2026-12-04-fsm-knowledge-graph-ontology.md)
- [2026-12-04 · 앞으로의 히스토리 운영 및 다음 작업 우선순위](2026-12-04-history-policy-and-next-steps.md)

※ 이 목록은 탐색용 색인이다. 새 기록은 파일 생성과 함께 링크를 추가한다.
