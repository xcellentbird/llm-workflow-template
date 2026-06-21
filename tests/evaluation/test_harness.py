"""Tests for the offline evaluation harness (deterministic fake provider)."""

from llm_workflow.adapters.prompts.file_repository import PackagePromptRepository
from llm_workflow.adapters.providers.fake import FakeProvider
from llm_workflow.evaluation.harness import EvalExample, evaluate_classification

LABELS = ["positive", "negative", "neutral"]


async def test_evaluate_classification_accuracy() -> None:
    examples = [
        EvalExample("this is good", "positive"),
        EvalExample("this is bad", "negative"),
        EvalExample("no keyword here", "neutral"),
    ]
    provider = FakeProvider({"good": "positive", "bad": "negative", "ok": "neutral"})
    report = await evaluate_classification(
        examples, labels=LABELS, provider=provider, prompts=PackagePromptRepository()
    )
    assert report.total == 3
    # good->positive, bad->negative correct; "no keyword" -> unknown (miss) => 2/3
    assert abs(report.accuracy - (2 / 3)) < 1e-9
