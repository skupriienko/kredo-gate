# kredo-gate

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/kredo-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/kredo-gate/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)


`kredo-gate` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem
Autonomous agents and CI pipelines can trigger irreversible changes when policy checks are advisory or self-approved. `kredo-gate` enforces deterministic constitutional boundaries before execution: KREDO-LINTER v8.0 rules, charter verification, a bicameral proposer/reviewer veto gate, Gettier preflight evidence checks, and Step-0 alignment.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

See below for `kredo-gate` details and runnable verification examples.


### Python API (`examples/quickstart.py`)

```python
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
    assert isinstance(findings, tuple)

    veto = check_bicameral_veto(proposer="agent-a", reviewer="agent-b", reviewer_approved=True)
    assert veto == ()

    checklist = prove_gettier_checklist(
        {"evidence": ["ci-pass"], "verified": True, "reversible": True}
    )
    assert isinstance(checklist, tuple)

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
    assert isinstance(report.decision, GateDecision)
    print("kredo-gate quickstart passed:", report.decision.value, report.kredo_score)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
kredo-gate --help
```

Available subcommands: `evaluate`, `kredo-lint`, `veto`, `checklist`, `license`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "kredo-gate": {
      "command": "kredo-gate-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## Competitive Comparison Matrix

| Capability | `kredo-gate` | Advisory Prompts | Manual PR Approval |
| :--- | :---: | :---: | :---: |
| Deterministic bicameral veto gate | Yes | No | Manual |
| KREDO-LINTER v8.0 + Gettier checklist | Yes | No | No |
| CLI + stdio MCP server | Yes | No | No |

- `engine.py` — 5-pillar governance engine (`lint_kredo_v8`, `check_project_constitution`, `check_bicameral_veto`, `prove_gettier_checklist`, `check_gracian_step0`, `evaluate_constitutional_gate`).
- `models.py` — Typed `GateDecision`, `GovernanceReport`, `RuleFinding`, `Severity`.
- `cli.py` & `mcp_server.py` — CLI subcommands (`evaluate`, `kredo-lint`, `veto`, `checklist`, `license`) and stdio MCP server.

### Verification

```bash
pytest -q
```

## When NOT to Use

Do not use `kredo-gate` as a runtime network firewall or a substitute for OS-level RBAC and IAM permissions.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
