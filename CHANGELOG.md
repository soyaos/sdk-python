# Changelog

All notable changes to the `soyaos` PyPI package will be documented in this file.

The format is based on [Keep a Changelog v1.1.0](https://keepachangelog.com/en/1.1.0/),
and this package adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
The pre-release suffix follows [PEP 440](https://peps.python.org/pep-0440/).

## [Unreleased]

## [0.1.0a0] — 2026-05-19

### Added

- Initial Python SDK scaffold, published to PyPI as `soyaos`. Built with
  `hatchling`, linted with `ruff`, type-checked with `mypy`.
- Sync + async `SoyaOSClient` in `soyaos.openai_compat`, a typed thin
  wrapper over any OpenAI-compatible base URL.
- `ControlClient` in `soyaos.control` targeting the SoyaOS control-plane
  RPCs (`agents.list`, `auth.keys.create`).
- Zero runtime dependencies — talks HTTP over `urllib` (sync) and
  `asyncio` (async); third-party HTTP libs are optional.

[Unreleased]: https://github.com/soyaos/sdk-python/compare/v0.1.0a0...HEAD
[0.1.0a0]: https://github.com/soyaos/sdk-python/releases/tag/v0.1.0a0
