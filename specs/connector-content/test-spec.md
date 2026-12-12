# CONN-CADDY-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |

## Rows awaiting bound tests
- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: the route recording validates against its contract and columns routeHostname and upstreamAddress match ontology property names. Refusal: a contract whose column is not an ontology property, or lacking ac:keyField id, fails certification.

## Row test entries

- `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004`: `tests/test_surface_contracts.py::test_admin_api_surface_is_complete` (planned; the pinning change adds the test): the client's `(verb, path)` set covers the pinned admin API operation set, every served tool carries its contract, link and location, and the config-path template fragments are absent from both the client and the served surface.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` | n/a: the comparison validates the pinned admin spec before it measures anything | n/a: the comparison input is the pinned admin spec; a missing or unparsable spec refuses the measurement before any claim is made | n/a: the comparison is a single test pass over the client and registry; no runtime state | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (a partially regenerated surface fails the comparison; completeness is all-or-nothing) | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (the comparison is deterministic: same spec and client, same result) | n/a: no runtime limit; the pinned spec is bounded by the admin API | n/a: the tool surface is the boundary; the admin API listens on localhost by default and auth stays with the existing handling | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004` (a new admin API version re-points the pinned spec and re-proves the row) |
