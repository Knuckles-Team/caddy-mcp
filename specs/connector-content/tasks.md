# CONN-CADDY-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R002 Declare access contracts for the competency reads of caddy-mcp.
- [x] T003 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [ ] T004 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R004 Pin the completeness measurement: `tests/test_surface_contracts.py` compares the client's `(verb, path)` set with the pinned Caddy admin API operation set and asserts the config-path template fragments are absent; bound test `tests/test_surface_contracts.py::test_admin_api_surface_is_complete` (planned).
- [ ] T005 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R006 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T007 [US1] CONN-CADDY-MCP-CONNECTOR-CONTENT-R007 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
