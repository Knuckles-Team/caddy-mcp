"""What Caddy provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Inspect and change a running Caddy reverse proxy: its configuration, routes, upstreams, certificates and metrics.",
    asks=(
        "What is the current Caddy configuration for the HTTP servers?",
        "Which reverse proxy upstreams are up right now?",
        "Add a route that sends app.example.com to the backend on port 8080.",
    ),
    example=ProfileExample(
        tool="caddy_get_reverse_proxy_upstreams",
        arguments={},
        text="Returns the status of each configured reverse proxy upstream; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Read configuration",
            can_do="Export the configuration at a path or at an @id tag, and list the route mappings.",
            tools=("caddy_get_config", "caddy_get_id", "caddy_get_routes"),
        ),
        ProfilePurpose(
            purpose="Change configuration",
            can_do="Load, set, create, replace or patch configuration at a path or @id tag, and delete values.",
            tools=(
                "caddy_load_config",
                "caddy_set_config",
                "caddy_post_*",
                "caddy_put_*",
                "caddy_patch_*",
                "caddy_delete_*",
            ),
        ),
        ProfilePurpose(
            purpose="Adapt a config",
            can_do="Convert a Caddyfile or other config to Caddy JSON without loading it.",
            tools=("caddy_adapt_config",),
        ),
        ProfilePurpose(
            purpose="Upstreams",
            can_do="See the live health status of reverse proxy upstreams.",
            tools=("caddy_get_reverse_proxy_upstreams",),
        ),
        ProfilePurpose(
            purpose="Certificates",
            can_do="Read information and the certificate chain of a certificate authority managed by Caddy.",
            tools=("caddy_get_pki_*",),
        ),
        ProfilePurpose(
            purpose="Metrics and debugging",
            can_do="Scrape Prometheus metrics and read Go expvar and pprof diagnostics.",
            tools=("caddy_get_metrics", "caddy_get_debug_*"),
        ),
        ProfilePurpose(
            purpose="Server control",
            can_do="Shut the running Caddy server down gracefully.",
            tools=("caddy_stop_server",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the live proxy topology into the knowledge graph as typed nodes.",
            tools=("caddy_ingest_topology",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="CADDY_URL",
            required=True,
            meaning="Address of the Caddy admin API (CADDY_MCP_BASE_URL is read as a fallback).",
            example="http://localhost:2019",
        ),
        ProfileSetting(
            name="CADDY_TOKEN",
            required=False,
            meaning="Bearer token, if the admin endpoint sits behind one.",
            example="your-token",
        ),
        ProfileSetting(
            name="CADDY_MCP_USERNAME",
            required=False,
            meaning="User name for basic authentication.",
            example="admin",
        ),
        ProfileSetting(
            name="CADDY_MCP_PASSWORD",
            required=False,
            meaning="Password for basic authentication.",
            example="your-password",
        ),
        ProfileSetting(
            name="CADDY_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the admin endpoint.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Caddy",
    profile=PROFILE,
    dashboard=DashboardCard(
        widget_type="caddy",
        name="Caddy",
        category="Infrastructure",
        icon="shield-check",
        env_prefix="CADDY",
    ),
)
