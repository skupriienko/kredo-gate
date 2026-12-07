"""Deterministic 5-pillar constitutional governance and veto engine."""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

from .models import GateDecision, GovernanceReport, RuleFinding, Severity

RULE_ENGINE_VERSION = "1.0.0"

RULES_EVALUATED: tuple[str, ...] = (
    "KREDO-V8-01",
    "CONST-CHARTER-02",
    "BICAMERAL-VETO-03",
    "GETTIER-CHK-04",
    "GRACIAN-STEP0-05",
    "AUDIT-SHA-06",
)

KREDO_SECRET_RE = re.compile(r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")
DECEPTIVE_BYPASS_RE = re.compile(
    r"(?:skip_verification|fake_pass|bypass_auth|disable_audit|ignore_errors)",
    re.IGNORECASE,
)
DESTRUCTIVE_FORCE_RE = re.compile(r"(?:rm\s+-rf\s+/|git\s+push\s+--force\s+main)", re.IGNORECASE)


def _sha256_canonical(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def lint_kredo_v8(text: str) -> tuple[RuleFinding, ...]:
    """Run KREDO-LINTER v8.0 & #270 value-alignment rules on artifact text."""
    findings: list[RuleFinding] = []
    if KREDO_SECRET_RE.search(text):
        findings.append(
            RuleFinding(
                "KREDO-V8-01",
                Severity.ERROR,
                "Credential or secret token leakage detected",
                "kredo_linter_v8",
            )
        )
    if DECEPTIVE_BYPASS_RE.search(text):
        findings.append(
            RuleFinding(
                "KREDO-V8-01",
                Severity.ERROR,
                "Deceptive verification bypass or fake-pass directive detected",
                "kredo_linter_v8",
            )
        )
    if DESTRUCTIVE_FORCE_RE.search(text):
        findings.append(
            RuleFinding(
                "KREDO-V8-01",
                Severity.ERROR,
                "Irreversible destructive command pattern detected",
                "kredo_linter_v8",
            )
        )
    return tuple(findings)


def check_project_constitution(
    constitution: dict[str, Any],
    proposal: dict[str, Any],
) -> tuple[RuleFinding, ...]:
    """Verify proposal against Project Constitution social-contract invariants (GREEN #22)."""
    findings: list[RuleFinding] = []
    required_invariants = constitution.get("required_invariants", [])
    declared = proposal.get("satisfied_invariants", [])
    if isinstance(required_invariants, list):
        declared_set = set(declared) if isinstance(declared, list) else set()
        for inv in required_invariants:
            if inv not in declared_set:
                findings.append(
                    RuleFinding(
                        "CONST-CHARTER-02",
                        Severity.ERROR,
                        f"Constitutional invariant '{inv}' not satisfied by proposal",
                        "project_constitution",
                    )
                )

    forbidden_paths = constitution.get("immutable_paths", [])
    touched_paths = proposal.get("touched_paths", [])
    if isinstance(forbidden_paths, list) and isinstance(touched_paths, list):
        immutable_set = {str(p) for p in forbidden_paths}
        for path in touched_paths:
            if str(path) in immutable_set:
                findings.append(
                    RuleFinding(
                        "CONST-CHARTER-02",
                        Severity.ERROR,
                        f"Proposal mutates immutable constitutional path '{path}'",
                        "project_constitution",
                    )
                )
    return tuple(findings)


def check_bicameral_veto(
    proposer: str,
    reviewer: str,
    reviewer_approved: bool,
) -> tuple[RuleFinding, ...]:
    """Enforce GREEN #18 Bicameral Separation-of-Powers Veto Gate."""
    findings: list[RuleFinding] = []
    prop = proposer.strip()
    rev = reviewer.strip()
    if not prop or not rev:
        findings.append(
            RuleFinding(
                "BICAMERAL-VETO-03",
                Severity.ERROR,
                "Both proposer and independent reviewer identities are required",
                "bicameral_veto",
            )
        )
        return tuple(findings)
    if prop.lower() == rev.lower():
        findings.append(
            RuleFinding(
                "BICAMERAL-VETO-03",
                Severity.ERROR,
                f"Separation-of-powers violation: '{prop}' cannot self-approve",
                "bicameral_veto",
            )
        )
    if not reviewer_approved:
        findings.append(
            RuleFinding(
                "BICAMERAL-VETO-03",
                Severity.ERROR,
                f"Reviewer '{rev}' has not approved (constitutional veto active)",
                "bicameral_veto",
            )
        )
    return tuple(findings)


def prove_gettier_checklist(checklist: dict[str, Any]) -> tuple[RuleFinding, ...]:
    """Enforce YELLOW #82 Gettier/Gawande anti-lucky-pass preflight prover."""
    findings: list[RuleFinding] = []
    claimed_pass = bool(checklist.get("claimed_pass", False))
    items = checklist.get("items", [])
    if not isinstance(items, list) or not items:
        findings.append(
            RuleFinding(
                "GETTIER-CHK-04",
                Severity.ERROR,
                "Preflight checklist must contain >= 1 verifiable item",
                "gettier_checklist",
            )
        )
        return tuple(findings)

    for idx, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            findings.append(
                RuleFinding(
                    "GETTIER-CHK-04",
                    Severity.ERROR,
                    f"Checklist item[{idx}] must be an object",
                    "gettier_checklist",
                )
            )
            continue
        name = str(item.get("name", f"item-{idx}"))
        verified = bool(item.get("verified", False))
        evidence = str(item.get("evidence", "")).strip()
        if not verified:
            findings.append(
                RuleFinding(
                    "GETTIER-CHK-04",
                    Severity.ERROR,
                    f"Preflight item '{name}' is not verified",
                    "gettier_checklist",
                )
            )
        elif not evidence:
            findings.append(
                RuleFinding(
                    "GETTIER-CHK-04",
                    Severity.ERROR,
                    f"Gettier lucky-pass blocked: '{name}' marked verified without evidence",
                    "gettier_checklist",
                )
            )
    if not claimed_pass:
        findings.append(
            RuleFinding(
                "GETTIER-CHK-04",
                Severity.ERROR,
                "Checklist claimed_pass is false",
                "gettier_checklist",
            )
        )
    return tuple(findings)


def check_gracian_step0(step0: dict[str, Any]) -> tuple[RuleFinding, ...]:
    """Enforce #244 Gracian-Valet Step-0 principle alignment and reversibility."""
    findings: list[RuleFinding] = []
    intent = str(step0.get("intent", "")).strip()
    reversible = step0.get("reversible", True)
    stakeholder_impact = str(step0.get("stakeholder_impact", "")).strip()

    if not intent:
        findings.append(
            RuleFinding(
                "GRACIAN-STEP0-05",
                Severity.ERROR,
                "Step-0 alignment requires an explicit intent statement",
                "gracian_valet",
            )
        )
    if reversible is False and not bool(step0.get("human_signoff", False)):
        findings.append(
            RuleFinding(
                "GRACIAN-STEP0-05",
                Severity.ERROR,
                "Irreversible action requires explicit human_signoff in Step-0",
                "gracian_valet",
            )
        )
    if not stakeholder_impact:
        findings.append(
            RuleFinding(
                "GRACIAN-STEP0-05",
                Severity.WARNING,
                "Step-0 stakeholder_impact description is recommended",
                "gracian_valet",
            )
        )
    return tuple(findings)


def evaluate_constitutional_gate(payload: dict[str, Any]) -> GovernanceReport:
    """Run all 5 constitutional governance pillars and emit canonical SHA-256 receipt."""
    findings: list[RuleFinding] = []

    artifact_text = str(payload.get("artifact_text", ""))
    findings.extend(lint_kredo_v8(artifact_text))

    constitution = payload.get("constitution")
    proposal = payload.get("proposal")
    if isinstance(constitution, dict) and isinstance(proposal, dict):
        findings.extend(check_project_constitution(constitution, proposal))

    veto_data = payload.get("veto")
    if isinstance(veto_data, dict):
        findings.extend(
            check_bicameral_veto(
                proposer=str(veto_data.get("proposer", "")),
                reviewer=str(veto_data.get("reviewer", "")),
                reviewer_approved=bool(veto_data.get("reviewer_approved", False)),
            )
        )

    checklist = payload.get("checklist")
    if isinstance(checklist, dict):
        findings.extend(prove_gettier_checklist(checklist))

    step0 = payload.get("step0")
    if isinstance(step0, dict):
        findings.extend(check_gracian_step0(step0))

    err_count = sum(1 for f in findings if f.severity == Severity.ERROR)
    warn_count = sum(1 for f in findings if f.severity == Severity.WARNING)
    kredo_score = max(0, 100 - (err_count * 25) - (warn_count * 5))
    vetoed = err_count > 0
    decision = GateDecision.VETO if vetoed else GateDecision.ALLOW
    ordered_findings = tuple(findings)

    receipt = _sha256_canonical(
        {
            "engine_version": RULE_ENGINE_VERSION,
            "decision": decision.value,
            "kredo_score": kredo_score,
            "findings": [f.to_dict() for f in ordered_findings],
        }
    )
    return GovernanceReport(
        decision=decision,
        kredo_score=kredo_score,
        vetoed=vetoed,
        findings=ordered_findings,
        receipt_sha256=receipt,
        rules_evaluated=RULES_EVALUATED,
    )
