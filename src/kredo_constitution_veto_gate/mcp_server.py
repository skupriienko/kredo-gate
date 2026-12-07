"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for kredo-constitution-veto-gate."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .engine import (
    check_bicameral_veto,
    evaluate_constitutional_gate,
    lint_kredo_v8,
    prove_gettier_checklist,
)
from .license_guard import check_license_status

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "kredo-constitution-veto-gate-mcp"
SERVER_VERSION = "0.1.0"
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "evaluate_constitutional_gate",
        "description": (
            "Run full 5-pillar constitutional governance evaluation (KREDO v8, Charter, "
            "Bicameral Veto, Gettier Checklist, Gracian Step-0)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "artifact_text": {"type": "string"},
                "constitution": {"type": "object"},
                "proposal": {"type": "object"},
                "veto": {"type": "object"},
                "checklist": {"type": "object"},
                "step0": {"type": "object"},
            },
        },
    },
    {
        "name": "lint_kredo_v8",
        "description": "Scan artifact text for KREDO-LINTER v8.0 value-alignment violations.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"],
        },
    },
    {
        "name": "check_bicameral_veto",
        "description": "Enforce separation-of-powers proposer vs reviewer veto gate.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "proposer": {"type": "string"},
                "reviewer": {"type": "string"},
                "reviewer_approved": {"type": "boolean"},
            },
            "required": ["proposer", "reviewer", "reviewer_approved"],
        },
    },
    {
        "name": "prove_gettier_checklist",
        "description": "Verify Gettier/Gawande anti-lucky-pass preflight checklist and evidence.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "claimed_pass": {"type": "boolean"},
                "items": {"type": "array"},
            },
            "required": ["claimed_pass", "items"],
        },
    },
    {
        "name": "check_license_status",
        "description": "Inspect OSS Apache-2.0 license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "evaluate_constitutional_gate":
        report = evaluate_constitutional_gate(arguments)
        return _tool_text_response(report.to_dict(), is_error=report.vetoed)

    if name == "lint_kredo_v8":
        txt = arguments.get("text")
        if not isinstance(txt, str):
            return _tool_text_response({"error": "'text' string required"}, is_error=True)
        findings = lint_kredo_v8(txt)
        return _tool_text_response(
            {"valid": len(findings) == 0, "findings": [f.to_dict() for f in findings]},
            is_error=len(findings) > 0,
        )

    if name == "check_bicameral_veto":
        findings = check_bicameral_veto(
            proposer=str(arguments.get("proposer", "")),
            reviewer=str(arguments.get("reviewer", "")),
            reviewer_approved=bool(arguments.get("reviewer_approved", False)),
        )
        return _tool_text_response(
            {"vetoed": len(findings) > 0, "findings": [f.to_dict() for f in findings]},
            is_error=len(findings) > 0,
        )

    if name == "prove_gettier_checklist":
        findings = prove_gettier_checklist(arguments)
        return _tool_text_response(
            {"passed": len(findings) == 0, "findings": [f.to_dict() for f in findings]},
            is_error=len(findings) > 0,
        )

    if name == "check_license_status":
        return _tool_text_response(check_license_status().to_dict())

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
