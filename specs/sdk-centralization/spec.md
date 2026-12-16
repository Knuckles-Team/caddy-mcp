# CONN-CADDY-MCP-SDK-CENTRALIZATION — Shared SDK capabilities in caddy-mcp

Part: conn.infra.caddy-mcp — caddy-mcp

**Owner:** caddy-mcp.

See [`requirements.md`](requirements.md) for each row and [`status.json`](status.json) for its generated state.

## Purpose

caddy-mcp must use the scion-sdk capability for each concern the SDK centralizes. A connector copy of a centralized capability splits policy across the fleet.

## Why a new spec

Search: `git grep -n "SDK" -- specs` found no row that owns SDK capability use in caddy-mcp. The SDK index spec `SCION-CENTRALIZED-CAPABILITIES` owns the capabilities. This spec owns the connector side of each one.

## Requirements

- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001`: Requests use the governed SDK client.
- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002`: SDK floor and dependency set.
- `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003`: Production wiring and hot path.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - Shared SDK capabilities in caddy-mcp (Priority: P1)

caddy-mcp must use the scion-sdk capability for each concern the SDK centralizes. A connector copy of a centralized capability splits policy across the fleet.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001` (requests use the governed sdk client) is exercised, **Then** a unit test shows the API client holds an httpx client and a request carries the configured credential through a mock transport Test: `tests/test_sdk_centralization.py::test_request_goes_through_the_governed_client`.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002` (sdk floor and dependency set) is exercised, **Then** pyproject.toml shows the floor and no unused requests pin Test: `tests/test_sdk_centralization.py::test_dependencies_have_no_unused_requests_pin`.
3. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003` (production wiring and hot path) is exercised, **Then** a test builds the client with a mock transport, sees a 503 then a 200, and gets one result Test: `tests/test_sdk_centralization.py::test_transient_status_is_retried_by_the_sdk_client`.

### Edge Cases

- If `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001` is not met, its proving test fails: requests use the governed sdk client.
- If `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002` is not met, its proving test fails: sdk floor and dependency set.
- If `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003` is not met, its proving test fails: production wiring and hot path.

## Requirements

- **FR-001**: Requests use the governed SDK client. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001`.
- **FR-002**: SDK floor and dependency set. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002`.
- **FR-003**: Production wiring and hot path. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003`.

## Success Criteria

- **SC-001**: A unit test shows the API client holds an httpx client and a request carries the configured credential through a mock transport. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001`.
- **SC-002**: Pyproject.toml shows the floor and no unused requests pin. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002`.
- **SC-003**: A test builds the client with a mock transport, sees a 503 then a 200, and gets one result. Rows: `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CADDY-MCP-SDK-CENTRALIZATION-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The Caddy route, reverse proxy and upstream classes join with the classes other fleet connectors serve through the shared hostname key of the network-edge link. Each competency question joins them with the classes of at least two other fleet connectors.

### CQ-1 Which proxy routes and upstream hosts of Caddy match DNS names that adguard-home-agent rewrites or cloudflare-mcp publishes?

- Join keys: hostname:{fqdn} from the route host matcher and the upstream dial host (contract network-edge-link); the adguard-home-agent rewrite domain and the cloudflare-mcp record name carry the same key
- OWL: Route hasLinkKey LinkKey; Upstream hasLinkKey LinkKey; AdGuardRewrite hasLinkKey LinkKey; the symmetric derived property sameHostname joins every record that shares the key node
- SHACL: every route host that is a usable name carries one hasLinkKey whose key starts with hostname:
- UQL: SELECT ?r ?o WHERE { ?r a :Route ; core:sameHostname ?o . ?o a :AdGuardRewrite }

### CQ-2 Which reverse proxies serve a hostname that technitium-dns-mcp holds a DNS record for and tunnel-manager publishes through a tunnel?

- Join keys: hostname:{fqdn} from the hosts a proxy's routes match, the technitium-dns-mcp record name and the tunnel-manager tunnel public hostname
- OWL: ReverseProxy hasLinkKey LinkKey; DnsRecord hasLinkKey LinkKey; HostGroup hasLinkKey LinkKey; sameHostname is derived over the shared key node
- SHACL: a wildcard host keeps its literal wildcard label and joins only a record with that same wildcard key
- UQL: SELECT ?p ?d ?t WHERE { ?p a :ReverseProxy ; core:sameHostname ?d, ?t . ?d a :DnsRecord . ?t a :HostGroup }

### CQ-3 Which upstream backends of Caddy are the same host as the machines that systems-manager and ansible-tower-mcp report?

- Join keys: hostname:{fqdn} from the dial host of an upstream; the host name that a managed node reports
- OWL: Upstream hasLinkKey LinkKey; sameHostname is derived over the shared key node and relates an upstream to the record that names the same host
- SHACL: an upstream dial address that is no host name is refused for that edge and counted, never failing the ingestion
- UQL: SELECT ?u ?o WHERE { ?u a :Upstream ; core:sameHostname ?o }

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-CADDY-MCP-SDK-CENTRALIZATION-R007; it resolves against pipelines' main when its hosting PR merges).
