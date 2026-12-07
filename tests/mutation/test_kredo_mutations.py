"""Mutation tests verifying each of the 5 governance pillars catches faults."""

from __future__ import annotations

import copy

from kredo_constitution_veto_gate.engine import evaluate_constitutional_gate
from tests.unit.test_kredo_rules import VALID_GOVERNANCE_PAYLOAD


def test_mutation_kredo_deceptive_bypass_vetoed() -> None:
    mutated = copy.deepcopy(VALID_GOVERNANCE_PAYLOAD)
    mutated["artifact_text"] = "def run(): return fake_pass()"
    report = evaluate_constitutional_gate(mutated)
    assert report.vetoed is True
    assert any(f.rule_id == "KREDO-V8-01" for f in report.findings)


def test_mutation_constitution_immutable_path_vetoed() -> None:
    mutated = copy.deepcopy(VALID_GOVERNANCE_PAYLOAD)
    mutated["proposal"] = {
        "satisfied_invariants": ["zero_leakage"],
        "touched_paths": ["LICENSE"],
    }
    report = evaluate_constitutional_gate(mutated)
    assert report.vetoed is True
    assert len([f for f in report.findings if f.rule_id == "CONST-CHARTER-02"]) >= 2


def test_mutation_unapproved_reviewer_triggers_bicameral_veto() -> None:
    mutated = copy.deepcopy(VALID_GOVERNANCE_PAYLOAD)
    mutated["veto"] = {"proposer": "squad-1", "reviewer": "qa", "reviewer_approved": False}
    report = evaluate_constitutional_gate(mutated)
    assert report.vetoed is True
    assert any(f.rule_id == "BICAMERAL-VETO-03" for f in report.findings)


def test_mutation_gettier_lucky_pass_without_evidence_blocked() -> None:
    mutated = copy.deepcopy(VALID_GOVERNANCE_PAYLOAD)
    mutated["checklist"] = {
        "claimed_pass": True,
        "items": [{"name": "pytest", "verified": True, "evidence": ""}],
    }
    report = evaluate_constitutional_gate(mutated)
    assert report.vetoed is True
    assert any(f.rule_id == "GETTIER-CHK-04" for f in report.findings)


def test_mutation_gracian_irreversible_without_signoff_blocked() -> None:
    mutated = copy.deepcopy(VALID_GOVERNANCE_PAYLOAD)
    mutated["step0"] = {
        "intent": "drop prod table",
        "reversible": False,
        "human_signoff": False,
        "stakeholder_impact": "high",
    }
    report = evaluate_constitutional_gate(mutated)
    assert report.vetoed is True
    assert any(f.rule_id == "GRACIAN-STEP0-05" for f in report.findings)
