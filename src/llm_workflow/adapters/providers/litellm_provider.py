"""LiteLLM-backed provider adapter (default call path: LiteLLM Gateway)."""

from __future__ import annotations


class LiteLLMProvider:
    """LLM provider backed by LiteLLM.

    By default, point ``api_base`` at the LiteLLM Gateway so that keys, budgets,
    usage and fallbacks are managed centrally.

    Args:
        model: Model name (as registered in the Gateway / LiteLLM).
        api_base: Base URL of the Gateway, e.g. ``http://localhost:4000``.
        api_key: Key used to authenticate against the Gateway.
    """

    def __init__(
        self, *, model: str, api_base: str | None = None, api_key: str | None = None
    ) -> None:
        self._model = model
        self._api_base = api_base
        self._api_key = api_key

    async def complete(self, prompt: str, *, temperature: float = 0.0) -> str:
        """Return a completion via LiteLLM.

        Args:
            prompt: Rendered prompt text.
            temperature: Sampling temperature.

        Returns:
            The model's text response (empty string if none).
        """
        import litellm  # lazy import: optional dependency (`uv sync --extra llm`)

        response = await litellm.acompletion(
            model=self._model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            api_base=self._api_base,
            api_key=self._api_key,
        )
        content: str | None = response.choices[0].message.content
        return content or ""
