# 2026-12-04 · AI 코딩 도구 범용성 및 호환성 점검

- 날짜: 2026-12-04 (KST)
- 유형: 기술 점검 / 후속 개선 제안
- 상태: 저장소 코드·외부 공식 문서 검토 완료, 실제 도구별 실행 실험 미실시
- 기준: DD-AGENT v0.5.1, main의 `ddagent/bootstrap.py`, `ddagent/cli.py`, `tests/test_bootstrap.py`
- 이전 결정: [히스토리 운영 원칙](2026-12-04-history-policy-and-next-steps.md)

## 질문
DD-AGENT를 Cursor, ChatGPT, Gemini, Claude 등 여러 코딩 AI에서 범용적으로 사용할 수 있도록 구현했는가?

## 확인한 사실
- 공통 비즈니스 문서·모델·Skill의 내용은 AI 공급자 SDK/API에 종속되지 않는다.
- CLI 초기화의 `--ai`는 `all|claude|cursor|generic`; 기본값 `all`.
- `all`은 동일한 Skill을 `.agents/skills/dd-business-discovery/SKILL.md`, `.claude/skills/dd-business-discovery/SKILL.md`, `.cursor/skills/dd-business-discovery/SKILL.md` 세 군데 복사한다.
- `AGENTS.md`에는 공통 경로를 읽도록 짧은 지시문을 삽입한다. `CLAUDE.md`, `GEMINI.md`는 생성하지 않는다.
- 테스트는 이 파일들의 생성·보존과 기본 구조 검사 중심이며 도구별 실제 Skill 발견·활성화·BDD 산출 성공을 검증하지 않는다.
- 현재 CLI는 LLM을 직접 호출하는 실행기가 아니다. 따라서 해당 도구가 프로젝트 파일을 볼 수 있고, Skill을 활성화할 수 있어야 한다.

## 도구별 평가

| 대상 | 현재 적용 경로 | 평가 | 주의점 |
|---|---|---|---|
| Cursor | `.cursor/skills/`, 공통 `.agents/skills/` | Skill 구조 대응 | 실제 활성화/E2E 미검증 |
| Claude Code | `.claude/skills/` | Skill 구조 대응 | `CLAUDE.md`는 미생성. Skill 발견 자체에 필수는 아님 |
| OpenAI Codex (CLI/IDE) | `.agents/skills/` + `AGENTS.md` | Skill 구조 대응 | 실제 활성화/E2E 미검증 |
| Gemini CLI | 공통 `.agents/skills/` | **공식 별칭 경로로 대응** | `.gemini/skills/` 미생성은 필수 결함이 아님. `GEMINI.md`는 미생성 |
| ChatGPT 웹 채팅 | 로컬 파일을 자동 참조하는 연동 없음 | **자동 적용 불가** | 연결 저장소/Work, 업로드, 별도 Skill·Plugin 등 채널별 통합 필요 |

**정정:** 초기에 `.gemini/skills/` 폴더가 없으므로 Gemini CLI가 미지원이라고 판단할 수 있지만, 공식 문서는 `.agents/skills/`를 workspace Skill 경로의 **별칭**으로 지원한다. 따라서 현재 `all`의 공통 Skill 경로가 Gemini CLI에서도 인식될 수 있다.

## 결론 및 제안

**범용적인 데이터·Skill 규격을 선택한 것은 맞지만, 모든 AI 클라이언트에서 동일하게 동작한다는 보장은 아직 없다.**

1. 도구별로 따로 구현하지 말고 **`SKILL.md` 단일 원본**과 공통 `.agents/skills/`를 우선 유지한다. 필요한 도구에만 어댑터/진입점 파일을 생성한다.
2. `CLAUDE.md`와 `GEMINI.md` 추가는 Skill 동작의 필수조건이 아니므로 **선택적 편의 기능**으로 평가한다. 같은 정책을 여러 파일에 복제해 불일치를 만들지 않는다.
3. `--ai all`에서 복제한 세 파일은 설치 후 각자 수정되면 버전이 달라질 수 있다. 단일 원본·해시/버전 추적 및 안전한 업데이트 방법을 검토한다.
4. 도구별 최소 E2E: **Skill 발견 → 업무 원문 읽기 → GOAL/SCN/REQ/CHK 작성 → `model.json` 관계 검증 → 모호한 규칙을 OPEN으로 보존** 순서로 실행해 동일 Fixture와 비교한다.
5. ChatGPT 웹은 별도 배포·연결 방식이 필요한 **다른 실행 환경**으로 분리하고, 로컬 프로젝트 자동 인식을 보장하는 것처럼 안내하지 않는다.

## 판정 기준
- 지원: 도구가 Skill을 발견하고 활성화 가능한지
- 실행: 사용자가 원문 요구사항을 넣었을 때 BDD/명세와 구조화 정본을 실제 생성하는지
- 품질: 동일 Fixture에서 요구사항 근거 누락·임의 정책 확정·정합성 오류가 없는지
- 효율: 파일 복제/컨텍스트 비용과 업그레이드 유지보수 비용이 수용 가능한지

## 공식 참고 자료
- [Gemini CLI Agent Skills: `.agents/skills/` 별칭](https://geminicli.com/docs/cli/skills/)
- [Claude Code Skills: 프로젝트 디렉터리](https://code.claude.com/docs/en/skills)
- [OpenAI Codex: 프로젝트 지침과 Skill](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Cursor Skill 사용 예시](https://docs.cursor.com/context/rules)
- [OpenAI ChatGPT/ Codex Skill 및 Plugin](https://developers.openai.com/plugins/concepts/skills)

**이 문서는 호환성 조사 결과이며 실제 도구별 E2E 테스트 통과를 뜻하지 않는다.**
