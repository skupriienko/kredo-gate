"""Fuzz tests for governance engine robustness and MCP 4 MiB payload guard."""

from __future__ import annotations

from kredo_constitution_veto_gate.engine import (
    evaluate_constitutional_gate,
    prove_gettier_checklist,
)
from kredo_constitution_veto_gate.mcp_server import MAX_PAYLOAD_BYTES, handle_raw_line


def test_fuzz_empty_and_malformed_payloads_never_crash() -> None:
    for bad in ({}, {"veto": "bad", "checklist": 123, "step0": None}):
        report = evaluate_constitutional_gate(bad)
        assert len(report.receipt_sha256) == 64

    findings = prove_gettier_checklist({"claimed_pass": True, "items": ["bad-item"]})
    assert len(findings) >= 1


def test_fuzz_mcp_oversized_payload_guard() -> None:
    oversized = '{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"' + (
        "A" * (MAX_PAYLOAD_BYTES + 64)
    ) + '"}}'
    resp = handle_raw_line(oversized)
    assert resp is not None
    assert resp["error"]["code"] == -32600
