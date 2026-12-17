# CONN-CADDY-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-003 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `caddy-mcp-ingress-administrator` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R007` | `tests/test_agent_rows.py` | The prompt `caddy-mcp-operator` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `caddy-mcp-platform-observer` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R009` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Rows awaiting bound tests
- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: the route recording validates against its contract and columns routeHostname and upstreamAddress match ontology property names. Refusal: a contract whose column is not an ontology property, or lacking ac:keyField id, fails certification.

## Row test entries

- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004`: `tests/test_surface_contracts.py::test_admin_api_surface_is_complete` (planned; the pinning change adds the test): the client's `(verb, path)` set covers the pinned admin API operation set, every served tool carries its contract, link and location, and the config-path template fragments are absent from both the client and the served surface.
- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R005`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.
- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R009`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` | n/a: the comparison validates the pinned admin spec before it measures anything | n/a: the comparison input is the pinned admin spec; a missing or unparsable spec refuses the measurement before any claim is made | n/a: the comparison is a single test pass over the client and registry; no runtime state | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (a partially regenerated surface fails the comparison; completeness is all-or-nothing) | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (the comparison is deterministic: same spec and client, same result) | n/a: no runtime limit; the pinned spec is bounded by the admin API | n/a: the tool surface is the boundary; the admin API listens on localhost by default and auth stays with the existing handling | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (a new admin API version re-points the pinned spec and re-proves the row) |
| `CONN-CADDY-MCP-CONNECTOR-CONTENT-R005` | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R005` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R005` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-CADDY-MCP-CONNECTOR-CONTENT-R006` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-CADDY-MCP-CONNECTOR-CONTENT-R010` | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R010` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R010` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
