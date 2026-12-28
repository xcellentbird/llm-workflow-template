# Project Constitution (project DNA)

> Non-negotiable principles for this repository. Spec Kit reads this as governing
> context. Keep it short and stable. Full rationale lives in `요구사항_정의서.md`.

## Architecture (non-negotiable)
- Hexagonal (Ports & Adapters) + Functional Core / Imperative Shell.
- `core/` is pure FP: no IO, no LLM, no framework imports. Side effects live in adapters.
- Dependency direction: `core <- application <- adapters`. Core never imports adapters.
- Providers, persistence, queues, and protocols are adapters behind ports.

## Quality gates (enforced by hooks + CI; not optional)
- `ruff format` + `ruff check` clean; `mypy src` clean; `pytest` green.
- Type hints everywhere; Google-style docstrings on public APIs.
- TDD: write a failing test first; tests encode the acceptance criteria.

## LLM specifics
- Multi-provider via the `LLMProvider` port; default adapter is LiteLLM (Gateway).
- Prompts are versioned resources accessed by key via `PromptRepository` (never hardcoded).
- Tests are deterministic: `FakeProvider` / temperature 0 / recorded responses.

## Process
- Spec-Driven Development (Spec Kit): spec -> plan -> tasks -> implement -> analyze.
- Independent review (worker != grader): a subagent and/or cross-model review (Codex).
- Escalate to a human when a change deviates from, or is not covered by, the spec.

## Forbidden
- IO/LLM imports inside `core/`. Committing secrets. Bypassing gates. Direct push to `main`.
