"""Quickstart example for kredo-gate."""

from kredo_gate import (
    GateDecision,
    check_bicameral_veto,
    evaluate_constitutional_gate,
    lint_kredo_v8,
    prove_gettier_checklist,
)


def main() -> None:
    findings = lint_kredo_v8("Always verify checksums before deployment.")
    assert isinstance(findings, tuple)  # noqa: S101

    veto = check_bicameral_veto(proposer="agent-a", reviewer="agent-b", reviewer_approved=True)
    assert veto == ()  # noqa: S101

    checklist = prove_gettier_checklist(
        {"evidence": ["ci-pass"], "verified": True, "reversible": True}
    )  # noqa: E501
    assert isinstance(checklist, tuple)  # noqa: S101

    report = evaluate_constitutional_gate(
        {
            "text": "Verify checksums and run tests.",
            "proposer": "agent-a",
            "reviewer": "agent-b",
            "reviewer_approved": True,
            "checklist": {"evidence": ["ci-pass"], "verified": True},
            "constitution": {"require_tests": True},
            "proposal": {"require_tests": True},
            "step0": {"goal": "safe release", "reversible": True},
        }
    )
    assert isinstance(report.decision, GateDecision)  # noqa: S101
    print("kredo-gate quickstart passed:", report.decision.value, report.kredo_score)


if __name__ == "__main__":
    main()
