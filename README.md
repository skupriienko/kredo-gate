# kredo-constitution-veto-gate

[![CI](https://github.com/skupriienko/kredo-constitution-veto-gate/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/kredo-constitution-veto-gate/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Constitutional governance gate: KREDO-LINTER v8.0, Project Constitution charter verifier, Bicameral Veto Gate, Gettier/Gawande preflight checklist, and Gracian-Valet Step-0 alignment.

## Why It Exists

Autonomous agents and CI pipelines need hard, deterministic constitutional boundaries before irreversible actions execute. `kredo-constitution-veto-gate` implements a 5-pillar governance gate with zero runtime dependencies.

## First-Principles Architecture

- **KREDO-LINTER v8.0 (`engine.py`)**: Enforces policy rules (`lint_kredo_v8`) returning typed `RuleFinding` diagnostics.
- **Project Constitution & Bicameral Veto Gate**: Verifies charter invariants (`check_project_constitution`) and enforces two-chamber approval (`check_bicameral_veto`) for high-risk `GateDecision` transitions.
- **Gettier/Gawande Preflight & Gracian-Valet Step-0**: Proves justified-true-belief evidence (`prove_gettier_checklist`), checks Step-0 alignment (`check_gracian_step0`), and aggregates into `evaluate_constitutional_gate`.

## Installation

```bash
pip install "git+https://github.com/skupriienko/kredo-constitution-veto-gate.git"
```

## CLI Quickstart

Available subcommands: `checklist`, `evaluate`, `kredo-lint`, `license`, `veto`

```bash
kredo-constitution-veto-gate --help
kredo-constitution-veto-gate evaluate --help
```

## Python API Quickstart

```python
from kredo_constitution_veto_gate import lint_kredo_v8

findings = lint_kredo_v8("Always verify checksums before deployment.")
print(findings)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `kredo-constitution-veto-gate-mcp`.

Available MCP tools: `evaluate_constitutional_gate`, `lint_kredo_v8`, `check_bicameral_veto`, `prove_gettier_checklist`, `check_license_status`

```json
{
  "mcpServers": {
    "kredo-constitution-veto-gate": {
      "command": "kredo-constitution-veto-gate-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under the **Apache-2.0** License. See [LICENSE](LICENSE) for full details.
