# CLAUDE.md

규칙의 정본은 **[AGENTS.md](AGENTS.md)** 다. 먼저 읽고 그대로 따른다.

## Claude Code 사용 팁
- 3단계 이상 작업은 **plan mode**로 계획부터.
- 검토는 **분리된 컨텍스트**에서: 서브에이전트 또는 교차모델 `with-codex` 스킬(작업자 ≠ 채점자).
- 게이트(format/lint/type/test)는 **hooks(PostToolUse)**·CI로 강제. Edit/Write를 작업 중간에 차단하지 말 것.
- 반복 작업은 `.claude/skills/`로.
