"""Official Python SDK for SoyaOS.

Two clients live here:

- :class:`SoyaOSClient` — an OpenAI-compatible inference client. Use it
  with any ``soya:*`` virtual model exposed by a SoyaOS node.
- :class:`ControlClient` — a typed control-plane client (Agents, keys,
  Scope events).

Both clients are stubs in ``0.1.0a0``; methods raise
:class:`NotImplementedError`.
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

__version__ = "0.1.0a0"
