"""Property-based invariant tests for KREDO score bounds and receipt determinism."""

from __future__ import annotations

from kredo_constitution_veto_gate.engine import (
    check_bicameral_veto,
    evaluate_constitutional_gate,
)
from tests.unit.test_kredo_rules import VALID_GOVERNANCE_PAYLOAD


def test_property_receipt_determinism() -> None:
    first = evaluate_constitutional_gate(VALID_GOVERNANCE_PAYLOAD)
    for _ in range(10):
        nxt = evaluate_constitutional_gate(VALID_GOVERNANCE_PAYLOAD)
        assert nxt.receipt_sha256 == first.receipt_sha256
        assert nxt.kredo_score == first.kredo_score


def test_property_kredo_score_bounded_0_to_100() -> None:
    r_ok = evaluate_constitutional_gate(VALID_GOVERNANCE_PAYLOAD)
    assert 0 <= r_ok.kredo_score <= 100

    r_bad = evaluate_constitutional_gate(
        {
            "artifact_text": "skip_verification rm -rf / " + "ghp_" + "123456789012345678901234",
            "veto": {"proposer": "a", "reviewer": "a", "reviewer_approved": False},
            "checklist": {"claimed_pass": False, "items": []},
            "step0": {"intent": "", "reversible": False, "human_signoff": False},
        }
    )
    assert 0 <= r_bad.kredo_score <= 100
    assert r_bad.vetoed is True


def test_property_self_approval_always_vetoed() -> None:
    for agent in ("squad-1", "SQUAD-1", "coordinator", "qa"):
        assert len(check_bicameral_veto(agent, agent.lower(), True)) >= 1
