"""Use-case tests for classify_documents (deterministic fake provider)."""

from llm_workflow.adapters.persistence.memory_sink import InMemoryResultSink
from llm_workflow.adapters.prompts.file_repository import PackagePromptRepository
from llm_workflow.adapters.providers.fake import FakeProvider
from llm_workflow.application.classify_documents.usecase import classify_documents
from llm_workflow.core.domain import Document

LABELS = ["positive", "negative", "neutral"]


async def test_classifies_and_aggregates() -> None:
    documents = [
        Document("1", "I love this, it is good"),
        Document("2", "this is bad"),
    ]
    provider = FakeProvider({"good": "positive", "bad": "negative"})
    report = await classify_documents(
        documents, labels=LABELS, provider=provider, prompts=PackagePromptRepository()
    )
    assert report.total == 2
    assert dict(report.counts) == {"positive": 1, "negative": 1}


async def test_retries_transient_failures() -> None:
    documents = [Document("1", "good")]
    provider = FakeProvider({"good": "positive"}, fail_first=2)
    report = await classify_documents(
        documents,
        labels=LABELS,
        provider=provider,
        prompts=PackagePromptRepository(),
        max_attempts=3,
    )
    assert dict(report.counts) == {"positive": 1}
    assert provider.calls == 3


async def test_persists_report_to_sink() -> None:
    documents = [Document("1", "good")]
    sink = InMemoryResultSink()
    await classify_documents(
        documents,
        labels=LABELS,
        provider=FakeProvider({"good": "positive"}),
        prompts=PackagePromptRepository(),
        sink=sink,
    )
    assert len(sink.reports) == 1
    assert sink.reports[0].total == 1
