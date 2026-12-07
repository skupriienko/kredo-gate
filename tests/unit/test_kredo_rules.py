"""Unit tests for KREDO-LINTER v8.0, Constitution, Bicameral Veto, Checklist & Step-0."""

from __future__ import annotations

from kredo_constitution_veto_gate.engine import (
    check_bicameral_veto,
    check_gracian_step0,
    check_project_constitution,
    evaluate_constitutional_gate,
    lint_kredo_v8,
    prove_gettier_checklist,
)
from kredo_constitution_veto_gate.models import GateDecision

VALID_GOVERNANCE_PAYLOAD = {
    "artifact_text": "def clean_fn(x: int) -> int:\n    return x + 1\n",
    "constitution": {
        "required_invariants": ["zero_leakage", "tests_pass"],
        "immutable_paths": ["LICENSE", "NOTICE"],
    },
    "proposal": {
        "satisfied_invariants": ["zero_leakage", "tests_pass"],
        "touched_paths": ["src/app.py"],
    },
    "veto": {
        "proposer": "squad-1",
        "reviewer": "sec-skeptic-gate",
        "reviewer_approved": True,
    },
    "checklist": {
        "claimed_pass": True,
        "items": [
            {"name": "pytest", "verified": True, "evidence": "15 passed in 0.50s"},
            {"name": "ruff", "verified": True, "evidence": "All checks passed"},
        ],
    },
    "step0": {
        "intent": "Add deterministic validation rule",
        "reversible": True,
        "stakeholder_impact": "Improves auditability without breaking API",
    },
}


def test_valid_constitutional_gate_allows() -> None:
    report = evaluate_constitutional_gate(VALID_GOVERNANCE_PAYLOAD)
    assert report.decision == GateDecision.ALLOW
    assert report.vetoed is False
    assert report.kredo_score == 100
    assert len(report.receipt_sha256) == 64


def test_kredo_v8_and_bicameral_veto_helpers() -> None:
    assert lint_kredo_v8("clean code") == ()
    assert len(lint_kredo_v8("token = " + "ghp_" + "123456789012345678901234")) == 1
    assert check_bicameral_veto("squad-1", "qa-gate", True) == ()
    assert len(check_bicameral_veto("squad-1", "squad-1", True)) == 1


def test_constitution_checklist_and_gracian_helpers() -> None:
    assert (
        check_project_constitution(
            {"required_invariants": ["a"], "immutable_paths": ["LICENSE"]},
            {"satisfied_invariants": ["a"], "touched_paths": ["src/x.py"]},
        )
        == ()
    )
    assert (
        prove_gettier_checklist(
            {"claimed_pass": True, "items": [{"name": "ci", "verified": True, "evidence": "ok"}]}
        )
        == ()
    )
    assert (
        check_gracian_step0(
            {"intent": "fix bug", "reversible": True, "stakeholder_impact": "none"}
        )
        == ()
    )
