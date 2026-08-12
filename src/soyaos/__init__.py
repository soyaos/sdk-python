"""Official Python SDK for SoyaOS.

Two clients live here:

- :class:`SoyaOSClient` — an OpenAI-compatible inference client. Use it
  with any ``soya:*`` virtual model exposed by a SoyaOS node.
- :class:`ControlClient` — a typed control-plane client (Agents, keys,
  Scope events).

The ``0.0.0.dev0`` release is a PyPI namespace placeholder; the real
SDK ships starting from ``0.1.0a0``. Both clients are still stubs and
methods raise :class:`NotImplementedError`.
"""

from __future__ import annotations

from .control import ControlClient
from .openai_compat import AsyncSoyaOSClient, SoyaOSClient

__all__ = [
    "AsyncSoyaOSClient",
    "ControlClient",
    "SoyaOSClient",
    "__version__",
]

__version__ = "0.0.0.dev2"
