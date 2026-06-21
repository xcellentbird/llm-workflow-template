---
name: scaffold-usecase
description: Scaffold a new use case (vertical slice) following the hexagonal + FCIS architecture. Use when adding a new LLM workflow under application/.
---
# Scaffold a new use case

Add a use case named `<name>` (snake_case) by following these steps.

## Steps
1. Create `src/llm_workflow/application/<name>/__init__.py` and `usecase.py`.
   - Orchestrate only: map inputs in batches (`core.chunking.chunk`), call the
     `LLMProvider` port, reduce with a pure function in `core/`.
   - Retry transient failures with the `_retry_call` pattern (tenacity +
     `TransientProviderError`).
2. Co-locate prompts: `src/llm_workflow/application/<name>/prompts/<name>.txt`
   (+ an `__init__.py` so it is importable as package data).
   - Load via `PromptRepository.get("<name>/<prompt>")`. Never hardcode prompt text.
3. Put new pure logic in `core/` (no IO/LLM imports). New adapters go in `adapters/`.
4. Tests:
   - `tests/unit/` for pure functions (+ at least one hypothesis property test).
   - `tests/application/test_<name>.py` using `FakeProvider` (deterministic):
     happy path, retry, and aggregation.
5. (Optional) Add `evals/<name>/dataset.jsonl` and wire it into
   `evals/run_offline_eval.py`.
6. Run the gates: `uv run ruff check . && uv run mypy src && uv run pytest -q`.

## Definition of done
- Tests encode the acceptance criteria; `core/` stays pure; Google-style docstrings
  and type hints present; all gates green.
