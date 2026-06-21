"""CLI entry point for the classify-documents sample workflow."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from llm_workflow.adapters.prompts.file_repository import PackagePromptRepository
from llm_workflow.adapters.providers.fake import FakeProvider
from llm_workflow.application.classify_documents.usecase import classify_documents
from llm_workflow.core.domain import Document


def main() -> None:
    """Run the sample workflow from the command line.

    Reads one document per line and prints the aggregated report. The demo uses
    a deterministic fake provider, so no API keys are required.
    """
    parser = argparse.ArgumentParser(description="Classify documents (sample workflow).")
    parser.add_argument("input", type=Path, help="Text file, one document per line.")
    parser.add_argument("--labels", default="positive,negative,neutral")
    args = parser.parse_args()

    labels = [item.strip() for item in str(args.labels).split(",") if item.strip()]
    lines = Path(args.input).read_text(encoding="utf-8").splitlines()
    documents = [Document(id=str(i), text=line) for i, line in enumerate(lines) if line.strip()]

    provider = FakeProvider({"good": "positive", "bad": "negative", "ok": "neutral"})
    report = asyncio.run(
        classify_documents(
            documents,
            labels=labels,
            provider=provider,
            prompts=PackagePromptRepository(),
        )
    )
    print(f"total={report.total} counts={dict(report.counts)}")


if __name__ == "__main__":
    main()
