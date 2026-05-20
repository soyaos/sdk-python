"""OpenAI-compatible inference clients (sync + async).

SoyaOS exposes an OpenAI-compatible inference surface — you can point any
OpenAI SDK at ``https://<your-node>/v1`` and it Just Works. This thin
wrapper exists for callers who want typed access to the ``soya:*``
virtual-model metadata (cost, trace id, scope id) without pulling in the
full ``openai`` Python package.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass(slots=True)
class ChatMessage:
    role: Literal["system", "user", "assistant", "tool"]
    content: str
    name: str | None = None


@dataclass(slots=True)
class ChatCompletionRequest:
    model: str
    messages: list[ChatMessage]
    temperature: float | None = None
    max_tokens: int | None = None
    stream: bool = False


@dataclass(slots=True)
class ChatCompletionChoice:
    index: int
    message: ChatMessage
    finish_reason: Literal["stop", "length", "tool_calls"] | None


@dataclass(slots=True)
class ChatCompletionUsage:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


@dataclass(slots=True)
class ChatCompletionResponse:
    id: str
    model: str
    created: int
    choices: list[ChatCompletionChoice]
    usage: ChatCompletionUsage
    soya_trace_id: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)


class _Completions:
    def __init__(self, client: SoyaOSClient) -> None:
        self._client = client

    def create(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        raise NotImplementedError(
            "SoyaOSClient.chat.completions.create is not implemented in 0.1.0a0 — "
            "see https://github.com/soyaos/sdk-python for the alpha.1 roadmap."
        )


class _Chat:
    def __init__(self, client: SoyaOSClient) -> None:
        self.completions = _Completions(client)


class SoyaOSClient:
    """Sync OpenAI-compatible client for ``soya:*`` virtual models."""

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        timeout: float = 60.0,
    ) -> None:
        if not base_url:
            raise ValueError("base_url is required")
        if not api_key:
            raise ValueError("api_key is required")
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.chat = _Chat(self)


class _AsyncCompletions:
    def __init__(self, client: AsyncSoyaOSClient) -> None:
        self._client = client

    async def create(
        self, request: ChatCompletionRequest
    ) -> ChatCompletionResponse:
        raise NotImplementedError(
            "AsyncSoyaOSClient.chat.completions.create is not implemented in 0.1.0a0."
        )


class _AsyncChat:
    def __init__(self, client: AsyncSoyaOSClient) -> None:
        self.completions = _AsyncCompletions(client)


class AsyncSoyaOSClient:
    """Async OpenAI-compatible client for ``soya:*`` virtual models."""

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        timeout: float = 60.0,
    ) -> None:
        if not base_url:
            raise ValueError("base_url is required")
        if not api_key:
            raise ValueError("api_key is required")
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.chat = _AsyncChat(self)
