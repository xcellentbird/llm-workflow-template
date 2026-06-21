"""Offline evaluation gate for the classify_documents workflow.

Runs the workflow over a fixed dataset and exits non-zero if accuracy falls
below ``THRESHOLD``. Uses a deterministic fake provider by default so it can run
in CI without API keys; swap in ``LiteLLMProvider`` to evaluate a real model.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

from llm_workflow.adapters.prompts.file_repository import PackagePromptRepository
from llm_workflow.adapters.providers.fake import FakeProvider
from llm_workflow.evaluation.harness import EvalExample, evaluate_classification

LABELS = ["positive", "negative", "neutral"]
THRESHOLD = 0.6
DATASET = Path(__file__).parent / "classify_documents" / "dataset.jsonl"


def load_examples(path: Path) -> list[EvalExample]:
    """Load evaluation examples from a JSONL file.

    Args:
        path: Path to the JSONL dataset.

    Returns:
        The parsed evaluation examples.
    """
    examples: list[EvalExample] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped:
            continue
        row = json.loads(stripped)
        examples.append(EvalExample(text=row["text"], expected=row["expected"]))
    return examples


def main() -> int:
    """Run the offline evaluation and return a process exit code.

    Returns:
        0 if accuracy meets the threshold, 1 otherwise.
    """
    examples = load_examples(DATASET)
    provider = FakeProvider({"good": "positive", "bad": "negative", "ok": "neutral"})
    report = asyncio.run(
        evaluate_classification(
            examples,
            labels=LABELS,
            provider=provider,
            prompts=PackagePromptRepository(),
        )
    )
    print(f"accuracy={report.accuracy:.3f} (n={report.total}, threshold={THRESHOLD})")
    if report.accuracy < THRESHOLD:
        print("FAIL: accuracy below threshold", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
