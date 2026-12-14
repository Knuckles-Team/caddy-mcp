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

- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved scion-sdk of 0.17 or newer, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R005` (the bound test fails when a pin drops below the 0.17 floor or the lock resolves an older release) |
