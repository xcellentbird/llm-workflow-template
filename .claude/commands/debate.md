---
description: Generate 2+ solution approaches, get a cross-model opinion via Codex, compare trade-offs, and record the decision as an ADR.
---
We need to decide how to solve: $ARGUMENTS

Do this, and do NOT write implementation code yet:

1. Propose at least TWO distinct approaches. For each: a short summary and trade-offs
   (complexity, testability, performance, fit with the hexagonal + FCIS rules in
   AGENTS.md / docs constitution).
2. Get a second opinion from a different model via the `with-codex` skill. Summarize
   where it agrees and disagrees.
3. Compare and choose one. Justify the choice against the acceptance criteria and constraints.
4. Record the decision in `docs/adr/NNNN-<slug>.md` (context, decision, consequences).

Output: the comparison table, the chosen approach with rationale, and the ADR path.
