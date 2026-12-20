"""Every command the MCP server sends must exist in the daemon (source-level check, no deps)."""

import re
from pathlib import Path

import flipper_ble_mcp

PKG = Path(flipper_ble_mcp.__file__).parent


def test_every_server_command_exists_in_daemon():
    server = (PKG / "server.py").read_text()
    daemon = (PKG / "flipper_bled.py").read_text()
    used = set(re.findall(r'(?:_run_worker|_text_call)\(\s*\[\s*"(\w+)"', server))
    have = set(re.findall(r'^    "(\w+)": h_', daemon, re.M))
    assert "scan" in used
    assert used <= have, f"daemon is missing: {used - have}"
