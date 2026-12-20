"""Tool registration and approval annotations (needs the mcp package; no Bluetooth)."""

import asyncio

import pytest

pytest.importorskip("mcp.server.mcpserver")

from flipper_ble_mcp import server  # noqa: E402


def _tools():
    return {t.name: t for t in asyncio.run(server.mcp.list_tools())}


def test_all_tools_registered():
    tools = _tools()
    assert len(tools) == 38
    assert server._RO | server._DESTRUCTIVE <= set(tools), "annotation set names a tool that doesn't exist"


def test_annotations():
    for name, t in _tools().items():
        a = t.annotations
        if name in server._RO:
            assert a and a.read_only_hint is True, name
        elif name in server._DESTRUCTIVE:
            assert a and a.read_only_hint is False and a.destructive_hint is True, name
        else:
            assert a is None, name


def test_server_reports_version():
    from flipper_ble_mcp import __version__

    assert server.mcp.version == __version__
