# CONN-CADDY-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R002 Declare access contracts for the competency reads of caddy-mcp.
- [x] T003 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [ ] T004 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R004 Pin the completeness measurement: `tests/test_surface_contracts.py` compares the client's `(verb, path)` set with the pinned Caddy admin API operation set and asserts the config-path template fragments are absent; bound test `tests/test_surface_contracts.py::test_admin_api_surface_is_complete` (planned).
- [ ] T005 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R006 Ingress administrator agent: publish, change and retire service routes on the edge proxy on request.
- [ ] T007 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R007 Caddy ingress operator agent.
- [ ] T008 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R008 Platform observer agent.
- [ ] T009 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
- [ ] T010 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R010 Every hand-written tool states its effect: read, write or destructive.
