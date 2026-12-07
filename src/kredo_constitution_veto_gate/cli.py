"""CLI entrypoint for kredo-constitution-veto-gate."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from .engine import (
    check_bicameral_veto,
    evaluate_constitutional_gate,
    lint_kredo_v8,
    prove_gettier_checklist,
)
from .license_guard import check_license_status


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kredo-constitution-veto-gate",
        description="Constitutional Governance, KREDO-LINTER v8.0 & Bicameral Veto Gate",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_eval = sub.add_parser("evaluate", help="Run full 5-pillar constitutional gate on JSON")
    p_eval.add_argument("proposal_json", type=Path)
    p_eval.add_argument("--format", choices=["json", "text"], default="json")

    p_kredo = sub.add_parser("kredo-lint", help="Lint artifact text against KREDO-LINTER v8.0")
    p_kredo.add_argument("artifact_file", type=Path)

    p_veto = sub.add_parser("veto", help="Evaluate Bicameral Separation-of-Powers Veto Gate")
    p_veto.add_argument("--proposer", required=True)
    p_veto.add_argument("--reviewer", required=True)
    p_veto.add_argument("--approved", action="store_true")

    p_chk = sub.add_parser("checklist", help="Run Gettier/Gawande preflight checklist prover")
    p_chk.add_argument("checklist_json", type=Path)

    sub.add_parser("license", help="Check OSS Apache-2.0 license status")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run CLI and return POSIX exit code."""
    parser = _build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "evaluate":
        path: Path = args.proposal_json
        if not path.is_file():
            print(json.dumps({"error": f"File not found: {path}"}), file=sys.stderr)
            return 2
        payload = json.loads(path.read_text(encoding="utf-8"))
        report = evaluate_constitutional_gate(payload)
        if args.format == "json":
            print(json.dumps(report.to_dict(), indent=2))
        else:
            print(
                f"{report.decision.value.upper()} score={report.kredo_score} "
                f"errors={report.error_count} receipt={report.receipt_sha256}"
            )
        return 0 if not report.vetoed else 1

    if args.command == "kredo-lint":
        path = args.artifact_file
        if not path.is_file():
            print(json.dumps({"error": f"File not found: {path}"}), file=sys.stderr)
            return 2
        findings = lint_kredo_v8(path.read_text(encoding="utf-8"))
        out = {"valid": len(findings) == 0, "findings": [f.to_dict() for f in findings]}
        print(json.dumps(out, indent=2))
        return 0 if not findings else 1

    if args.command == "veto":
        findings = check_bicameral_veto(args.proposer, args.reviewer, bool(args.approved))
        out = {"vetoed": len(findings) > 0, "findings": [f.to_dict() for f in findings]}
        print(json.dumps(out, indent=2))
        return 0 if not findings else 1

    if args.command == "checklist":
        path = args.checklist_json
        if not path.is_file():
            print(json.dumps({"error": f"File not found: {path}"}), file=sys.stderr)
            return 2
        data = json.loads(path.read_text(encoding="utf-8"))
        findings = prove_gettier_checklist(data)
        out = {"passed": len(findings) == 0, "findings": [f.to_dict() for f in findings]}
        print(json.dumps(out, indent=2))
        return 0 if not findings else 1

    if args.command == "license":
        print(json.dumps(check_license_status().to_dict(), indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
