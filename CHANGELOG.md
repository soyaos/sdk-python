# Changelog

All notable changes to the `soyaos` PyPI package will be documented in this file.

The format is based on [Keep a Changelog v1.1.0](https://keepachangelog.com/en/1.1.0/),
and this package adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
The pre-release suffix follows [PEP 440](https://peps.python.org/pep-0440/).

## [Unreleased]

## [0.0.0.dev2] — 2026-08-12

### Changed

- Migrated PyPI publishing from a long-lived API token to GitHub Actions
  Trusted Publishing (OIDC). Package behavior is unchanged; this version
  verifies the secretless publish path end to end. See
  [APP-1683](https://linear.app/appforges/issue/APP-1683).

## [0.0.0.dev1] — 2026-05-21

### Changed

- Verification release for the rotated PyPI API token (account-scoped →
  project-scoped @ `soyaos`). Package contents are functionally identical
  to `0.0.0.dev0`; this version exists only to exercise the CI publish
  path end-to-end with the new credential. See [APP-433](https://linear.app/appforges/issue/APP-433).

### Planned for `0.1.0a0`

- Initial Python SDK scaffold built with `hatchling`, linted with `ruff`,
  type-checked with `mypy`.
- Sync + async `SoyaOSClient` in `soyaos.openai_compat`, a typed thin
  wrapper over any OpenAI-compatible base URL.
- `ControlClient` in `soyaos.control` targeting the SoyaOS control-plane
  RPCs (`agents.list`, `auth.keys.create`).
- Zero runtime dependencies — talks HTTP over `urllib` (sync) and
  `asyncio` (async); third-party HTTP libs are optional.

## [0.0.0.dev0] — 2026-05-20

### Added

- **PyPI namespace placeholder.** Reserves the `soyaos` project on PyPI so
  the name cannot be squatted before the real SDK ships. No usable API —
  importing the package raises nothing, but every method on the stub
  clients raises `NotImplementedError`. See [APP-433](https://linear.app/appforges/issue/APP-433).
- `pip install soyaos` will not resolve to this version by default: PEP 440
  treats `0.0.0.dev0` as a development release, which `pip` ignores unless
  `--pre` is passed. Real installs start at `0.1.0a0`.

[Unreleased]: https://github.com/soyaos/sdk-python/compare/v0.0.0.dev2...HEAD
[0.0.0.dev2]: https://github.com/soyaos/sdk-python/releases/tag/v0.0.0.dev2
[0.0.0.dev1]: https://github.com/soyaos/sdk-python/releases/tag/v0.0.0.dev1
[0.0.0.dev0]: https://github.com/soyaos/sdk-python/releases/tag/v0.0.0.dev0
