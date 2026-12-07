---
name: kredo-constitution-veto-gate
description: OSS Apache-2.0 Constitutional Governance Gate combining KREDO-LINTER v8.0, Project Constitution Charter Verifier, Bicameral Veto Gate, Gettier/Gawande Preflight Checklist, and Gracian-Valet Step-0 Alignment.
---

# kredo-constitution-veto-gate

Enforce constitutional governance across agentic proposals with zero runtime dependencies.

## CLI Usage

```bash
# Run full constitutional + veto + checklist + alignment evaluation
kredo-constitution-veto-gate evaluate proposal.json --format json

# Lint text/code against KREDO-LINTER v8.0 value-alignment rules
kredo-constitution-veto-gate kredo-lint artifact.txt

# Evaluate Bicameral Separation-of-Powers Veto Gate
kredo-constitution-veto-gate veto --proposer squad-1 --reviewer qa-gate --approved

# Run Gettier/Gawande anti-lucky-pass preflight checklist
kredo-constitution-veto-gate checklist preflight.json

# Start MCP stdio JSON-RPC 2.0 server (protocol 2026-07-28)
kredo-constitution-veto-gate-mcp
```

## Consolidated 5 Pillars

1. `KREDO-V8-01`: KREDO-LINTER v8.0 & #270 value-alignment rules (non-deception, zero-leakage, safety).
2. `CONST-CHARTER-02`: Project Constitution social-contract invariant verification.
3. `BICAMERAL-VETO-03`: Separation-of-powers veto gate (blocks self-approval & unreviewed changes).
4. `GETTIER-CHK-04`: Gettier/Gawande anti-lucky-pass preflight prover (requires justified evidence).
5. `GRACIAN-STEP0-05`: Gracian-Valet Step-0 principle alignment & reversibility check.

## MCP Tools (`2026-07-28`)

- `evaluate_constitutional_gate`: Full 5-pillar governance evaluation with SHA-256 receipt.
- `lint_kredo_v8`: Run KREDO-LINTER v8.0 value-alignment scan on text or diff.
- `check_bicameral_veto`: Enforce separation-of-powers proposer vs reviewer veto gate.
- `prove_gettier_checklist`: Verify Gettier/Gawande preflight preconditions and evidence.
- `check_license_status`: Inspect OSS Apache-2.0 license status.
