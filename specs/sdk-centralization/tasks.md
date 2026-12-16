# CONN-CADDY-MCP-SDK-CENTRALIZATION — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [ ] T001 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R001 Requests use the governed SDK client.
- [ ] T002 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R002 SDK floor and dependency set.
- [ ] T003 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R003 Production wiring and hot path.
- [ ] T004 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R004 Adopt scion-sdk 0.10.0 import paths. Size: S, 1 PR, 30 minutes.
- [x] T005 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R005 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T006 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R006 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T007 [US1] CONN-CADDY-MCP-SDK-CENTRALIZATION-R007 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
