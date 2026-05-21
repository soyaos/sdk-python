"""Import smoke tests for ``soyaos``.

These confirm the public API stays importable while we land the real
RPC layer in 0.1.0a1.
"""

from __future__ import annotations

import pytest

import soyaos


def test_version_is_exported() -> None:
    assert soyaos.__version__ == "0.0.0.dev1"


def test_public_api_imports() -> None:
    assert soyaos.SoyaOSClient is not None
    assert soyaos.AsyncSoyaOSClient is not None
    assert soyaos.ControlClient is not None


def test_soyaos_client_requires_base_url() -> None:
    with pytest.raises(ValueError, match="base_url is required"):
        soyaos.SoyaOSClient(base_url="", api_key="sk-test")


def test_soyaos_client_requires_api_key() -> None:
    with pytest.raises(ValueError, match="api_key is required"):
        soyaos.SoyaOSClient(base_url="https://api.soyaos.ai/v1", api_key="")


def test_control_client_requires_base_url() -> None:
    with pytest.raises(ValueError, match="base_url is required"):
        soyaos.ControlClient(base_url="", api_key="sk-test")


def test_chat_completions_raises_not_implemented() -> None:
    client = soyaos.SoyaOSClient(
        base_url="https://api.soyaos.ai/v1",
        api_key="sk-test",
    )
    from soyaos.openai_compat import ChatCompletionRequest, ChatMessage

    with pytest.raises(NotImplementedError):
        client.chat.completions.create(
            ChatCompletionRequest(
                model="soya:echo",
                messages=[ChatMessage(role="user", content="hi")],
            )
        )
