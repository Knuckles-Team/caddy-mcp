"""Routes, proxies and upstreams join the network-edge link by host (CONN-CADDY-MCP-R003)."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any

import pytest
from link_support import sync_source
from scion_sdk.ingest import load_declaration
from scion_sdk.links import get_contract, normalize_key

from caddy_mcp.kg_ingest import ingest_link_keys, link_change_set

PACKAGE = "caddy_mcp"
CONTRACT = "network-edge-link"

SERVERS = {
    "srv0": {
        "listen": [":443"],
        "routes": [
            {
                "@id": "app_route",
                "match": [{"host": ["App.Example.COM.", "*.Example.com"]}],
                "handle": [
                    {
                        "handler": "reverse_proxy",
                        "upstreams": [{"dial": "Backend.Example.NET:8080"}],
                    }
                ],
            },
            {
                "@id": "placeholder_route",
                "match": [{"host": ["{http.request.host}"]}],
                "handle": [{"handler": "static_response"}],
            },
        ],
    }
}
UPSTREAMS = [{"address": "Backend.Example.NET:8080", "num_requests": 1, "fails": 0}]


def _node(key: str) -> str:
    return f"linkkey:{CONTRACT}:{key}"


@pytest.mark.spec("CONN-CADDY-MCP-R003")
def test_the_upstream_source_declares_a_peer_edge_of_the_contract() -> None:
    spec = load_declaration("caddy_mcp").source("caddy-upstreams")
    assert spec is not None and spec.record_type == "Upstream"
    (edge,) = spec.edges
    assert (edge.contract, edge.role) == (CONTRACT, "peer")
    assert (edge.relationship, edge.target_field) == ("hasLinkKey", "address")


@pytest.mark.spec("CONN-CADDY-MCP-R003")
@pytest.mark.asyncio
async def test_an_upstream_source_record_mints_the_key_of_its_dial_host() -> None:
    report, batches = await sync_source(
        "caddy_mcp", "caddy-upstreams", [{"address": "Backend.Example.NET:8080"}]
    )
    assert report.state == "completed" and report.link_refusals == 0
    (changes,) = batches
    assert [(r.source.id, r.target) for r in changes.relationships] == [
        ("Backend.Example.NET:8080", _node("hostname:backend.example.net"))
    ]


@pytest.mark.spec("CONN-CADDY-MCP-R003")
def test_routes_proxies_and_upstreams_mint_the_contract_keys() -> None:
    contract = get_contract(CONTRACT)
    assert normalize_key(contract, "App.Example.COM.") == "hostname:app.example.com"
    change_set, refused = link_change_set(SERVERS, UPSTREAMS)
    assert change_set is not None
    assert {e.id: e.properties for e in change_set.entities} == {
        _node(key): {"contract": CONTRACT, "key": key}
        for key in (
            "hostname:app.example.com",
            "hostname:*.example.com",
            "hostname:backend.example.net",
        )
    }
    edges = {
        (r.source.id, r.source.node_type, r.target)
        for r in change_set.relationships
        if r.relationship == "hasLinkKey"
    }
    assert edges == {
        (record, kind, _node(key))
        for key in ("hostname:app.example.com", "hostname:*.example.com")
        for record, kind in (
            ("caddy:route:app_route", "Route"),
            ("caddy:reverseproxy:srv0", "ReverseProxy"),
        )
    } | {
        (
            "caddy:upstream:Backend.Example.NET:8080",
            "Upstream",
            _node("hostname:backend.example.net"),
        )
    }
    # The placeholder host is no key: refused for that edge alone, twice (route and proxy).
    assert refused == 2


@pytest.mark.spec("CONN-CADDY-MCP-R003")
@pytest.mark.asyncio
async def test_an_unusable_host_is_refused_for_that_edge_not_the_run() -> None:
    submitted: list[Any] = []

    class _Ingest:
        async def submit(self, binding: Any, change_set: Any) -> Any:
            submitted.append(change_set)
            return SimpleNamespace(
                affected_count=len(change_set.entities),
                relationship_count=len(change_set.relationships),
            )

    result = await ingest_link_keys(SERVERS, UPSTREAMS, ingest=_Ingest())
    assert result == {"nodes": 3, "edges": 5, "link_refusals": 2}
    (change_set,) = submitted
    replay = link_change_set(SERVERS, UPSTREAMS)[0]
    assert replay is not None
    assert [e.id for e in replay.entities] == [e.id for e in change_set.entities]

    nothing = await ingest_link_keys(
        {"s": {"routes": [{"match": [{"host": ["bad host"]}]}]}}, [], ingest=_Ingest()
    )
    assert nothing == {"nodes": 0, "edges": 0, "link_refusals": 2}
    assert len(submitted) == 1


@pytest.mark.spec("CONN-CADDY-MCP-R003")
def test_the_served_declaration_reads_back_with_its_edge() -> None:
    """``connector://resources`` serves the declaration, edge included, and it parses again."""
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server
    from scion_sdk.manifest.sources import IngestSourceDeclaration

    async def read() -> str:
        server = build_server(
            PACKAGE, command_args=["--transport", "stdio", "--auth-type", "none"]
        )[1]
        async with Client(server) as client:
            return (await client.read_resource("connector://resources"))[0].text

    declaration = IngestSourceDeclaration.model_validate(
        json.loads(asyncio.run(read()))
    )
    served = declaration.source("caddy-upstreams")
    assert served is not None
    assert [(e.contract, e.role, e.relationship) for e in served.edges] == [
        ("network-edge-link", "peer", "hasLinkKey")
    ]
