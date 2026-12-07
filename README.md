# kredo-constitution-veto-gate

Consolidated 5-in-1 Open-Source (Apache-2.0) **Constitutional Governance & Veto Gate**:

1. **KREDO-LINTER v8.0**: Value-alignment linter (#270 rules: truthfulness, non-deception, zero-leakage, no destructive bypass).
2. **Project Constitution (GREEN #22)**: Social-contract invariant charter verifier.
3. **Bicameral Veto Gate (GREEN #18)**: Separation-of-powers veto preventing self-approval and unreviewed mutations.
4. **Gettier/Gawande Checklist (YELLOW #82)**: Anti-lucky-pass preflight prover requiring justified, independent evidence.
5. **Gracian-Valet (#244)**: Step-0 principle alignment and reversibility check.

## Quick Start

```bash
PYTHONPATH=src python3 -m kredo_constitution_veto_gate.cli evaluate proposal.json
PYTHONPATH=src python3 -m kredo_constitution_veto_gate.mcp_server
PYTHONPATH=src pytest -W error
```

## License

Apache License 2.0 (`LICENSE`).
