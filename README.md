# LLM Workflow Template (AI-Harness-first)

LLM 데이터 처리 파이프라인을 위한 재사용 템플릿. 헥사고날(Ports & Adapters) + Functional Core / Imperative Shell 구조이며, AI 코딩 에이전트가 안전·검증가능하게 기여하도록 설계되었습니다. 전체 요구사항은 [`요구사항_정의서.md`](요구사항_정의서.md) 참고.

## 핵심 원칙
- **코어(FP)**: `src/llm_workflow/core` — 순수 함수·도메인, LLM/IO 비의존.
- **어댑터(OOP)**: `src/llm_workflow/adapters` — Provider/Persistence/Prompts/Interfaces.
- **유스케이스**: `src/llm_workflow/application` — 워크플로우(map-reduce) 조율.
- **AI Harness**: 게이트(ruff/mypy/pytest)는 hooks·CI로 강제. 절차는 [`AGENTS.md`](AGENTS.md).

## 빠른 시작
```bash
uv sync                 # Python 3.12 환경 + 의존성
uv run ruff check .     # lint
uv run mypy src         # type check
uv run pytest -q        # tests
```

샘플 워크플로우 실행(데모는 FakeProvider 사용, 키 불필요):
```bash
printf 'this is good\nthis is bad\n' > /tmp/docs.txt
uv run llm-workflow /tmp/docs.txt --labels positive,negative,neutral
```

실제 LLM 사용:
```bash
uv sync --extra llm           # LiteLLM 설치
docker compose up -d          # LiteLLM Gateway + Postgres (선택)
```

## Spec-Driven Development
이 템플릿은 GitHub Spec Kit을 채택합니다. 새 기능은 spec부터:
```bash
uvx --from git+https://github.com/github/spec-kit specify init   # 최초 1회
# 이후 에이전트에서 /speckit.specify → /speckit.plan → /speckit.tasks → /speckit.implement
```
강제 게이트(hooks/CI)와 고유 단계(다중에이전트 토론·리뷰)는 Spec Kit 위에 얹습니다. 자세한 절차는 [`AGENTS.md`](AGENTS.md) §개발 워크플로우.

## 구조
```
src/llm_workflow/{core,application,adapters}/   # 배포 코드 (src layout)
tests/                                          # 단위·유스케이스 테스트
docs/{adr,specs}/                               # 결정 기록 · 사양
.github/workflows/                              # CI
```

라이선스: MIT
