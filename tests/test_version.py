"""CONN-CADDY-MCP-R001: the connector reports its released version."""

import tomllib
from importlib.metadata import version
from pathlib import Path

import pytest

from caddy_mcp.api_client import __version__

ROOT = Path(__file__).resolve().parents[1]

pytestmark = pytest.mark.spec("CONN-CADDY-MCP-R001")


def test_reported_version_matches_the_released_package():
    """The reported version is the one metadata carries; no second copy drifts."""
    released = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"][
        "version"
    ]
    assert __version__ == version("caddy-mcp") == released
