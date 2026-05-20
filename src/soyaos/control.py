"""Control-plane client.

Talks to the same surface exposed by ``soyaos serve`` (and the Studio web
UI): list Agents, manage keys, subscribe to Scope events.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(slots=True)
class AgentSummary:
    id: str
    name: str
    virtual_model_id: str
    edition: Literal["Compo", "NewsBeam", "EstateMuse", "SilentCut", "Custom"]
    status: Literal["ready", "starting", "error"]


@dataclass(slots=True)
class ApiKey:
    id: str
    name: str
    created_at: str
    prefix: str
    scopes: list[str]


@dataclass(slots=True)
class NewApiKey(ApiKey):
    secret: str


class _Agents:
    def __init__(self, client: ControlClient) -> None:
        self._client = client

    def list(self) -> list[AgentSummary]:
        raise NotImplementedError(
            "ControlClient.agents.list is not implemented in 0.1.0a0."
        )

    def get(self, agent_id: str) -> AgentSummary:
        raise NotImplementedError(
            "ControlClient.agents.get is not implemented in 0.1.0a0."
        )


class _Keys:
    def __init__(self, client: ControlClient) -> None:
        self._client = client

    def list(self) -> list[ApiKey]:
        raise NotImplementedError(
            "ControlClient.auth.keys.list is not implemented in 0.1.0a0."
        )

    def create(self, *, name: str, scopes: list[str]) -> NewApiKey:
        raise NotImplementedError(
            "ControlClient.auth.keys.create is not implemented in 0.1.0a0."
        )

    def revoke(self, key_id: str) -> None:
        raise NotImplementedError(
            "ControlClient.auth.keys.revoke is not implemented in 0.1.0a0."
        )


class _Auth:
    def __init__(self, client: ControlClient) -> None:
        self.keys = _Keys(client)


class ControlClient:
    """Sync control-plane client."""

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        timeout: float = 30.0,
    ) -> None:
        if not base_url:
            raise ValueError("base_url is required")
        if not api_key:
            raise ValueError("api_key is required")
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.agents = _Agents(self)
        self.auth = _Auth(self)
