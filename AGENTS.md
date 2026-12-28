# AGENTS.md — 코딩 에이전트 운영 지침 (정본)

> 이 파일이 에이전트 규칙의 **단일 출처(SSOT)** 다. 간결하게 유지한다(가능한 한 200줄 이내).
> 상세는 `요구사항_정의서.md`, `docs/specs/`, `.claude/skills/`를 참조한다.

## 1. 프로젝트
LLM 데이터 처리 파이프라인 템플릿. 헥사고날 + Functional Core / Imperative Shell.

## 2. 명령 (uv)
- 설치: `uv sync` (실제 LLM: `uv sync --extra llm`)
- lint: `uv run ruff check .` / 포맷: `uv run ruff format .`
- 타입: `uv run mypy src`
- 테스트: `uv run pytest -q`
- 머지 전 4개(format·lint·type·test) 모두 그린이어야 한다.

## 3. 아키텍처 규칙 (필수)
- `core/` = **FP**. 순수 함수·불변 데이터. LLM·IO·프레임워크 **비의존**. 부수효과 금지.
- `adapters/` = **OOP**(느슨한 SOLID). Provider/Persistence/Prompts/Interfaces. 포트 구현.
- `application/` = 유스케이스(워크플로우). 코어 + 포트를 조율. I/O는 어댑터로 위임.
- **의존성 방향**: `core ← application ← adapters`. 코어는 어댑터를 import하지 않는다.
- 프롬프트는 `application/<usecase>/prompts/`(공용은 `src/llm_workflow/prompts/shared/`).
  유스케이스는 경로가 아니라 **프롬프트 키**(`PromptRepository`)에 의존한다.

## 4. 코드 컨벤션
- **타입 힌트 필수** + `mypy` 통과.
- 공개 함수/클래스/모듈에 **Google 스타일 docstring**.
- Clean Code: 의미 있는 이름, 작은 함수, 매직넘버 금지, 부수효과 격리.

## 5. 개발 워크플로우 (Spec-Driven TDD)
GitHub Spec Kit + 강제 게이트 + 교차 에이전트 리뷰. 단계:
0. **Spec** — `/speckit-specify` → `specs/<feature>/spec.md`. 수용기준을 요구사항 ID에 매핑.
1. **Research** — 관련 코드·ADR·테스트 파악.
2. **요구사항 구체화** — 수용기준을 Given/When/Then으로.
3. **설계 토론(Multi-Agent Debate)** — 대안 ≥2개. 교차 모델 검토(Codex)로 다른 모델 의견을 받아 비교·선택 → **ADR**(`docs/adr/`).
4. **계획** — `/speckit-plan`·`/speckit-tasks`. 작업별 테스트 전략.
5. **계획 검토** — `/speckit-analyze` + 서브에이전트/교차 모델 검토(Codex) (작업자 ≠ 채점자).
6. **TDD 구현** — `/speckit-implement`. Red → Green → Refactor, 한 번에 한 작업.
7. **코드 검토** — 서브에이전트/교차 모델 검토(Codex) + 자동 게이트.
8. **휴먼 에스컬레이션** — 아래 트리거 시 **중단하고 사용자에게 질의**.
9. **PR** — main 보호, 필수 상태체크, 사람 최종 승인.

### 에스컬레이션 트리거 (반드시 멈추고 질문)
- 요구사항에서 벗어남 / 요구사항에 없는 내용 필요
- 사양 모호·충돌, 보안·권한 범위 변경, 아키텍처 규칙 예외

## 6. 테스트 전략
- core(순수): 단위 + property(hypothesis).
- adapters(IO): 계약/통합, 외부는 Fake/mock.
- 유스케이스: FakeProvider·결정론 모드(temperature=0)로 시나리오·골든 테스트.

## 7. Git
- 보호 브랜치 `main` 직접 push 금지. 기능 브랜치 → PR.
- Conventional Commits. PR 본문에 "이 테스트가 보장하는 것" 요약.

## 8. 금지
- 코어에 IO/LLM 의존 추가. 시크릿 커밋. 게이트 우회 머지. 광범위 권한 요구.
