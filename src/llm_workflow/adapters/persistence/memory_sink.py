"""Result sinks: in-memory (tests) and JSON file (simple persistence)."""

from __future__ import annotations

import json
from pathlib import Path

from llm_workflow.core.domain import ClassificationReport


class InMemoryResultSink:
    """Collects reports in memory; useful for tests and demos."""

    def __init__(self) -> None:
        self.reports: list[ClassificationReport] = []

    def save(self, report: ClassificationReport) -> None:
        """Append a report to the in-memory list.

        Args:
            report: The report to store.
        """
        self.reports.append(report)


class JsonFileResultSink:
    """Writes the latest report to a JSON file.

    Args:
        path: Destination file path.
    """

    def __init__(self, path: Path) -> None:
        self._path = path

    def save(self, report: ClassificationReport) -> None:
        """Write the report as JSON.

        Args:
            report: The report to store.
        """
        payload = {"total": report.total, "counts": dict(report.counts)}
        self._path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
