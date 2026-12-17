# Caddy

[Pages](https://knuckles-team.github.io/caddy-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=caddy-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/caddy-mcp)](https://pypi.org/project/caddy-mcp/) [![License](https://img.shields.io/pypi/l/caddy-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/caddy-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/caddy-mcp/actions/workflows/connector.yml)

Inspect and change a running Caddy reverse proxy: its configuration, routes, upstreams, certificates and metrics.

## What you can ask

- What is the current Caddy configuration for the HTTP servers?
- Which reverse proxy upstreams are up right now?
- Add a route that sends app.example.com to the backend on port 8080.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Caddy tools")`. Arbora serves this connector as the fleet server `caddy-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `caddy-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install caddy-mcp
CADDY_URL=http://localhost:2019 caddy-mcp --transport stdio
```

## Example

Returns the status of each configured reverse proxy upstream; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "caddy-mcp",
        "tool": "caddy_get_reverse_proxy_upstreams",
        "arguments": {},
    },
)
```

## Tools by purpose

22 tools; 9 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Read configuration | Export the configuration at a path or at an @id tag, and list the route mappings. | none |
| Change configuration | Load, set, create, replace or patch configuration at a path or @id tag, and delete values. | `caddy_delete_config`, `caddy_delete_id`, `caddy_load_config`, `caddy_patch_config`, `caddy_patch_id`, `caddy_post_config`, `caddy_post_id`, `caddy_put_config`, `caddy_put_id`, `caddy_set_config` |
| Adapt a config | Convert a Caddyfile or other config to Caddy JSON without loading it. | `caddy_adapt_config` |
| Upstreams | See the live health status of reverse proxy upstreams. | none |
| Certificates | Read information and the certificate chain of a certificate authority managed by Caddy. | none |
| Metrics and debugging | Scrape Prometheus metrics and read Go expvar and pprof diagnostics. | none |
| Server control | Shut the running Caddy server down gracefully. | `caddy_stop_server` |
| Knowledge graph | Load the live proxy topology into the knowledge graph as typed nodes. | `caddy_ingest_topology` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `CADDY_URL` | yes | Address of the Caddy admin API (CADDY_MCP_BASE_URL is read as a fallback). |
| `CADDY_TOKEN` | no | Bearer token, if the admin endpoint sits behind one. |
| `CADDY_MCP_USERNAME` | no | User name for basic authentication. |
| `CADDY_MCP_PASSWORD` | no | Password for basic authentication. |
| `CADDY_TLS_PROFILE` | no | Name of the TLS profile used to verify the admin endpoint. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
