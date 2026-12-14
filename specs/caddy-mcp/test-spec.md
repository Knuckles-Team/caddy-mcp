# CONN-CADDY-MCP — Test specification

| Case | Fixture/action | Expected result |
| --- | --- | --- |
| VER-T1 | Read `caddy_mcp.__version__` and the `pyproject.toml` project version | They are equal |

Proof: `tests/test_version.py::test_reported_version_matches_the_released_package` (`CONN-CADDY-MCP-R001`).

| Case | Fixture/action | Expected result |
| --- | --- | --- |
| CONF-T1 | stdio, no auth, no elicitation: call load, put, patch, put_id, patch_id, post_id, post_config, set_config without confirm | Typed refusal naming confirm=true; Caddy not called |
| CONF-T2 | stdio, no auth: call with confirm=true | Call runs |
| CONF-T3 | HTTP: call without then with confirm=true | Refused, then runs |

Proof: `tests/test_config_confirm.py` (`CONN-CADDY-MCP-R002`).

## Row test entries

- `CONN-CADDY-MCP-R003`: `tests/test_link_emission.py::test_routes_proxies_and_upstreams_mint_the_contract_keys` — builds the change set of recorded servers and upstreams and asserts the key node ids, the `hasLinkKey` relationships by record type and the normalization of case, trailing dot and wildcard; `::test_an_unusable_host_is_refused_for_that_edge_not_the_run` asserts the per-edge refusal and replay stability; `::test_the_upstream_source_declares_a_peer_edge_of_the_contract` and `::test_an_upstream_source_record_mints_the_key_of_its_dial_host` assert the declared source; `::test_the_served_declaration_reads_back_with_its_edge` reads the served `connector://resources` declaration end to end and asserts the edge survives the round trip.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CADDY-MCP-R003` | `CONN-CADDY-MCP-R003` (a value that is no key is refused for that edge) | n/a: the row reads only the record the source tool already returned | n/a: the key is a pure function of one record and holds no shared state | `CONN-CADDY-MCP-R003` (one refused key leaves the record's other edges and every other record) | `CONN-CADDY-MCP-R003` (the same record mints the same key node on every replay) | n/a: the sync budget of the SDK bounds the run and the row adds one key per record | n/a: the edge reads fields of records the read-only source tool already returned | `CONN-CADDY-MCP-R003` (the bound test fails when the contract stops taking the declared class and role) |
