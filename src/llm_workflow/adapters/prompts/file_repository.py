"""Prompt repository that loads templates bundled as package resources."""

from __future__ import annotations

import importlib.resources as resources


class PackagePromptRepository:
    """Loads prompt templates from package data via ``importlib.resources``.

    Keys use the form ``"<namespace>/<name>"`` (optionally ``"<name>@<version>"``).
    The ``"shared"`` namespace maps to ``llm_workflow.prompts.shared``; any other
    namespace maps to ``llm_workflow.application.<namespace>.prompts``.

    Args:
        root_package: Top-level package containing the prompt resources.
    """

    def __init__(self, root_package: str = "llm_workflow") -> None:
        self._root = root_package

    def get(self, key: str) -> str:
        """Return the prompt template registered under a key.

        Args:
            key: Prompt identifier, e.g. ``"classify_documents/classify"``.

        Returns:
            The raw template text.
        """
        namespace, name = key.rsplit("/", 1)
        if "@" in name:
            base, version = name.split("@", 1)
            filename = f"{base}.{version}.txt"
        else:
            filename = f"{name}.txt"
        if namespace == "shared":
            package = f"{self._root}.prompts.shared"
        else:
            package = f"{self._root}.application.{namespace}.prompts"
        return resources.files(package).joinpath(filename).read_text(encoding="utf-8")
