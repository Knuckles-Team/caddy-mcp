# CONN-CADDY-MCP-SDK-CENTRALIZATION test specification

Tests use synthetic credentials and mock transports. They need no network.

| Scenario | Requirements | Expected result |
|---|---|---|
| Requests use the governed SDK client | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001` | A unit test shows the API client holds an httpx client and a request carries the configured credential through a mock transport |
| SDK floor and dependency set | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002` | pyproject.toml shows the floor and no unused requests pin |
| Production wiring and hot path | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003` | A test builds the client with a mock transport, sees a 503 then a 200, and gets one result |

## Adoption of scion-sdk 0.10.0 (`CONN-CADDY-MCP-SDK-CENTRALIZATION-R004`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-CADDY-MCP-SDK-CENTRALIZATION-R004` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R006`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R007`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved scion-sdk of 0.17 or newer, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005` (the bound test fails when a pin drops below the 0.17 floor or the lock resolves an older release) |
| `CONN-CADDY-MCP-SDK-CENTRALIZATION-R006` | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R006` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-CADDY-MCP-SDK-CENTRALIZATION-R007` | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R007` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
