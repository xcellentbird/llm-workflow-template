#!/usr/bin/env bash
# Non-blocking hint hook: auto-format and lint after edits.
# Never blocks the agent (always exits 0). CI is the hard gate.
set +e
if command -v uv >/dev/null 2>&1; then
  uv run ruff format . >/dev/null 2>&1
  uv run ruff check --fix . >/dev/null 2>&1
fi
exit 0
