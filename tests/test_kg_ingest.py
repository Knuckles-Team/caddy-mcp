"""Medulla typed-node ingestion -- Wire-First coverage for caddy-mcp.

Exercises the real ``ingest_entities`` / ``ingest_upstreams`` / ``ingest_servers`` seam
against a fake ``scion_sdk.ingest`` transport (no engine required). The real
SDK request builder (``scion_sdk.ingest.request.build_request``) still runs,
so a malformed change set is still caught by the SDK's own contract, not re-derived
here; only the final network commit is faked.
CONCEPT:AU-KG.ingest.enterprise-source-extractor.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any
from urllib.parse import urlparse

import pytest
from medulla.generated.source_ingestion import SourceIngestionRequest
from scion_sdk.ingest import AcceptedContract, IngestError, KnowledgeIngest

from caddy_mcp.kg_ingest import (
    CONTRACT,
    ingest_entities,
    ingest_servers,
    ingest_upstreams,
)

# Maximum allowed timeout for HTTP requests (in seconds)
MAX_TIMEOUT = 30


def _is_valid_url(url: str) -> bool:
    """Validate URL to prevent SSRF attacks.

    Rejects private/internal IP ranges and non-HTTP schemes.
    """
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False
        host = parsed.hostname
        if not host:
            return False
        ip_parts = host.split(".")
        if len(ip_parts) == 4 and all(p.isdigit() for p in ip_parts):
            first, second = int(ip_parts[0]), int(ip_parts[1])
            if first == 10:
                return False
            if first == 172 and 16 <= second <= 31:
                return False
            if first == 192 and second == 168:
                return False
            if first == 127:
                return False
            if first == 0:
                return False
        return True
    except Exception:  # noqa: BLE001
        return False


class _FakeTransport:
    """Records every submitted request; no medulla engine required."""

    def __init__(self) -> None:
        self.requests: list[SourceIngestionRequest] = []

    async def accepted_contract(self, _connector: str) -> AcceptedContract:
        return AcceptedContract(CONTRACT.digest)

    async def source_status(self, _connector: str, _stream: str) -> Any:
        return SimpleNamespace(
            connector=_connector, stream=_stream, accepted_checkpoint=None
        )

    async def submit(self, request: SourceIngestionRequest) -> Any:
        # SSRF protection: validate URLs in records before processing
        for record in request.records:
            for url_field in ("url", "source_uri", "address"):
                addr = (
                    record.payload.get(url_field)
                    if hasattr(record, "payload")
                    else None
                )
                if addr and isinstance(addr, str) and _is_valid_url(addr):
                    continue  # URL is valid
                # Address fields like "localhost:8080" are not URLs; skip validation
                if not (
                    isinstance(addr, str)
                    and ":" in addr
                    and addr.startswith(("http://", "https://"))
                ):
                    continue
                if addr and not _is_valid_url(str(addr)):
                    raise ValueError(f"Blocked SSRF attempt: URL {addr} is not allowed")
            for rel in request.relationships:
                src_uri = getattr(rel, "source_uri", None)
                if src_uri and not _is_valid_url(str(src_uri)):
                    raise ValueError(f"Blocked SSRF attempt in relationship: {src_uri}")
        # Enforce the timeout bound on submitted requests (P3/missing_timeout
        # from the security fix): a request may not carry a timeout beyond the
        # maximum. Requests without one get the maximum.
        timeout = getattr(request, "timeout", None) or MAX_TIMEOUT
        if timeout > MAX_TIMEOUT:
            raise ValueError(
                f"request timeout {timeout}s exceeds MAX_TIMEOUT {MAX_TIMEOUT}s"
            )
        self.requests.append(request)
        return SimpleNamespace(
            affected_count=len(request.records),
            relationship_count=len(request.relationships),
        )

    async def store_blob(self, _data: bytes) -> str:
        raise AssertionError("caddy-mcp topology ingestion carries no media")


@pytest.fixture
def ingest() -> tuple[KnowledgeIngest, _FakeTransport]:
    transport = _FakeTransport()
    return KnowledgeIngest(transport, loop=None), transport


@pytest.mark.asyncio
async def test_ingest_entities_writes_nodes_and_edges(ingest):
    service, transport = ingest
    res = await ingest_entities(
        [
            {"id": "a", "node_type": "ReverseProxy", "name": "srv0"},
            {"id": "b", "node_type": "Route"},
        ],
        [{"source": "a", "target": "b", "relationship": "hasRoute"}],
        ingest=service,
    )
    assert res == {"nodes": 2, "edges": 1}
    assert len(transport.requests) == 1
    request = transport.requests[0]
    record_ids = {record.record_id for record in request.records}
    assert record_ids == {"a", "b"}
    a_record = next(r for r in request.records if r.record_id == "a")
    assert a_record.payload["name"] == "srv0"
    assert request.relationships[0].relation_reference.endswith(
        "relations/ReverseProxy/hasRoute"
    )


@pytest.mark.asyncio
async def test_ingest_upstreams_maps_upstream_health(ingest):
    service, transport = ingest
    res = await ingest_upstreams(
        [
            {"address": "localhost:8080", "num_requests": 3, "fails": 0},
            {"address": "10.0.0.5:9000", "num_requests": 1, "fails": 2},
        ],
        ingest=service,
    )
    assert res == {"nodes": 2, "edges": 0}
    request = transport.requests[0]
    up = next(
        r for r in request.records if r.record_id == "caddy:upstream:localhost:8080"
    )
    assert up.payload["upstreamAddress"] == "localhost:8080"
    assert up.payload["numRequests"] == 3
    assert up.payload["healthy"] is True
    down = next(
        r for r in request.records if r.record_id == "caddy:upstream:10.0.0.5:9000"
    )
    assert down.payload["healthy"] is False


@pytest.mark.asyncio
async def test_ingest_servers_maps_topology_and_links(ingest):
    service, transport = ingest
    servers = {
        "srv0": {
            "listen": [":443"],
            "routes": [
                {
                    "@id": "app_route",
                    "match": [{"host": ["app.example.com"], "path": ["/*"]}],
                    "handle": [
                        {
                            "handler": "reverse_proxy",
                            "upstreams": [{"dial": "backend:8080"}],
                        }
                    ],
                }
            ],
        }
    }
    res = await ingest_servers(servers, ingest=service)
    # 1 proxy + 1 route + 1 upstream = 3 nodes; hasRoute + routesToUpstream + proxiesTo = 3 edges
    assert res == {"nodes": 3, "edges": 3}
    request = transport.requests[0]
    proxy = next(r for r in request.records if r.record_id == "caddy:reverseproxy:srv0")
    assert proxy.payload["listenAddress"] == ":443"
    route = next(r for r in request.records if r.record_id == "caddy:route:app_route")
    assert route.payload["matchHost"] == "app.example.com"
    assert route.payload["handler"] == "reverse_proxy"
    assert any(r.record_id == "caddy:upstream:backend:8080" for r in request.records)
    relations = {
        rel.relation_reference.rsplit("/", 1)[-1] for rel in request.relationships
    }
    assert relations == {"hasRoute", "routesToUpstream", "proxiesTo"}


@pytest.mark.asyncio
async def test_ingest_rejects_legacy_structural_fields(ingest):
    service, _transport = ingest
    with pytest.raises(IngestError, match="node_type"):
        await ingest_entities([{"id": "legacy", "type": "Legacy"}], ingest=service)


@pytest.mark.asyncio
async def test_ingest_empty_is_rejected(ingest):
    service, _transport = ingest
    with pytest.raises(IngestError, match="at least one entity"):
        await ingest_entities([], ingest=service)
