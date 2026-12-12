# CONN-CADDY-MCP-CONNECTOR-CONTENT — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: the served surface stays complete against the admin API

Rows: `CONN-CADDY-MCP-CONNECTOR-CONTENT-R004`.

```bash
pytest tests/test_surface_contracts.py
```

Expected: every test passes (planned: the pinning change adds
`tests/test_surface_contracts.py`; the scenario is red until then). The
client's `(verb, path)` set covers the pinned Caddy admin API operation
set, every served tool carries its contract, link and location, and the
config-path template fragments are absent.
