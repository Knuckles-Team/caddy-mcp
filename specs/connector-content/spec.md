# CONN-CADDY-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.infra.caddy-mcp — caddy-mcp

Owner: caddy-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `caddy-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `caddy-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002` (declare access contracts for the competency reads of caddy-mcp) is exercised, **Then** declare access contracts for the competency reads of caddy-mcp.
3. **Given** the connector is configured, **When** the behaviour of row `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- If `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: declare access contracts for the competency reads of caddy-mcp.
- If `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Declare access contracts for the competency reads of caddy-mcp. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: Pack extends only the core ontology. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003`.
- **FR-004**: Ingress administrator agent: publish, change and retire service routes on the edge proxy on request. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R006`.
- **FR-005**: Caddy ingress operator agent. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R007`.
- **FR-006**: Platform observer agent. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: Declare access contracts for the competency reads of caddy-mcp. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003`.
- **SC-004**: The prompt `caddy-mcp-ingress-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `caddy-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `caddy-mcp-platform-observer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R008`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-CADDY-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The caddy-mcp connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served reverse proxy records reference a route through the hasRoute link?

- Join keys: the served reverse proxy identity and the route it references through hasRoute.
- OWL: infra:ReverseProxy :hasRoute core:Route.
- SHACL: every served reverse proxy that follows hasRoute resolves to a declared core:Route.
- UQL: SELECT ?d ?c WHERE { ?d a infra:ReverseProxy ; caddy:hasRoute ?c . ?c a core:Route }.

### CQ-2 Which served upstream records do the fleet's interface queries cover?

- Join keys: the served upstream identity to the interface catalog it rolls up onto.
- OWL: :Upstream rdfs:subClassOf core:Interface.
- SHACL: every served upstream resolves to its declared core:Interface parent.
- UQL: SELECT ?x WHERE { ?x a caddy:Upstream }.

### CQ-3 Which served certificate authority records do the fleet's resource queries cover?

- Join keys: the served certificate authority identity to the resource catalog it rolls up onto.
- OWL: :CertificateAuthority rdfs:subClassOf core:Resource.
- SHACL: every served certificate authority resolves to its declared core:Resource parent.
- UQL: SELECT ?x WHERE { ?x a caddy:CertificateAuthority }.
