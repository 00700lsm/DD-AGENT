# 버전 및 커밋 정책

SemVer 2.0.0 (https://semver.org/)과 Conventional Commits (https://www.conventionalcommits.org/)를 기반으로 한다.

- MAJOR: 안정 공개 인터페이스의 비호환 변경.
- MINOR: 하위 호환 기능 추가.
- PATCH: 하위 호환 수정.
- 0.x는 초기 개발 단계이며 안정 API를 보장하지 않는다.

VERSION이 현재 버전 정본이다. 릴리스 커밋에서 VERSION과 CHANGELOG.md를 함께 갱신하고 vX.Y.Z 태그를 생성한다. 모든 커밋이 새 릴리스일 필요는 없다.

모든 신규 커밋 제목은 다음 형식을 사용한다.

```text
type(scope): [vX.Y.Z] description
chore: [v0.1.0] initialize repository
feat(behavior): [v0.2.0] add scenario model
fix(verify): [v0.2.1] reject stale evidence
```

버전은 해당 변경의 목표 릴리스 버전이며 병렬 브랜치에서는 통합 시 조정할 수 있다. 릴리스 태그는 재작성하지 않는다. 기존 최초 커밋은 소급 수정하지 않는다.
