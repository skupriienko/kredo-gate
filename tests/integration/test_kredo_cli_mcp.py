"""Integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from kredo_constitution_veto_gate.cli import main as cli_main
from kredo_constitution_veto_gate.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio
from tests.unit.test_kredo_rules import VALID_GOVERNANCE_PAYLOAD


def test_integration_cli_end_to_end(tmp_path: Path) -> None:
    prop_file = tmp_path / "proposal.json"
    prop_file.write_text(json.dumps(VALID_GOVERNANCE_PAYLOAD), encoding="utf-8")
    assert cli_main(["evaluate", str(prop_file), "--format", "json"]) == 0

    art_file = tmp_path / "artifact.txt"
    art_file.write_text("clean artifact\n", encoding="utf-8")
    assert cli_main(["kredo-lint", str(art_file)]) == 0

    assert cli_main(["veto", "--proposer", "a", "--reviewer", "b", "--approved"]) == 0
    assert cli_main(["veto", "--proposer", "a", "--reviewer", "a", "--approved"]) == 1

    chk_file = tmp_path / "checklist.json"
    chk_file.write_text(json.dumps(VALID_GOVERNANCE_PAYLOAD["checklist"]), encoding="utf-8")
    assert cli_main(["checklist", str(chk_file)]) == 0
    assert cli_main(["license"]) == 0


def test_integration_mcp_stdio_2026_07_28() -> None:
    requests = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {"protocolVersion": MCP_PROTOCOL_VERSION},
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "evaluate_constitutional_gate",
                "arguments": VALID_GOVERNANCE_PAYLOAD,
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "check_bicameral_veto",
                "arguments": {
                    "proposer": "squad-1",
                    "reviewer": "sec-skeptic-gate",
                    "reviewer_approved": True,
                },
            },
        },
    ]
    stdin_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    lines = [json.loads(line) for line in stdout_buf.getvalue().splitlines() if line.strip()]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(lines[2]["result"]["tools"]) >= 4
    assert json.loads(lines[3]["result"]["content"][0]["text"])["decision"] == "allow"
    assert json.loads(lines[4]["result"]["content"][0]["text"])["vetoed"] is False
