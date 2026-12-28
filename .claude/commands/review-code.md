---
description: Independent review of the current diff (worker != grader) + cross-model check + gates.
---
Review the changes for: $ARGUMENTS

Act as an INDEPENDENT reviewer (assume you did not write this code):
- Correctness and edge cases; security; error handling.
- Architecture rules (AGENTS.md / constitution): `core/` stays pure (no IO/LLM),
  dependency direction core <- application <- adapters, OOP adapters / FP core.
- Test quality: do the tests actually prove the acceptance criteria? Are pure paths
  unit/property-tested? Is determinism preserved (FakeProvider / temperature 0)?
- Clean Code, Google-style docstrings, type hints.

Run the gates and report results:
`uv run ruff check . && uv run mypy src && uv run pytest -q`

Then get a cross-model review from Codex (Bash timeout: 10 minutes) and reconcile findings:
```bash
codex exec --sandbox read-only - <<'PROMPT'
<what to review, which diff, and the criteria above>
PROMPT
```
If Codex cannot run, do not substitute your own review: report "교차 검토 미실시" with the error.

Output: blocking issues, suggestions, and a clear verdict (approve / request changes).
