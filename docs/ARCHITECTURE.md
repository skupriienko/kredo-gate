# Architecture — `kredo-gate`

**`kredo-gate`** (`v0.1.2`, `Apache-2.0`, `requires-python = ">=3.11"`, `dependencies = []`) stops irreversible AI agent actions from bypassing policy checks. It bundles deterministic **`KREDO-LINTER v8.0`**, **constitution charter verification**, a **bicameral veto gate**, a **Gettier preflight checklist**, and **Step-0 alignment** via CLI (`kredo-gate`) and Stdio MCP server (`kredo-gate-mcp`).

## Dual-Plane System Topology

```text
+------------------------------------------------------------------------------+
|                       Client & Agent Entrypoints                             |
|   CLI: kredo-gate (kredo_gate.cli:main)  |  MCP: kredo-gate-mcp              |
+--------------------------------------+---------------------------------------+
                                       |
                                       v
+------------------------------------------------------------------------------+
|                  Python Governance Plane (src/kredo_gate/)                   |
|   Step-0 Alignment         — pre-execution intent & boundary check           |
|   KREDO-LINTER v8.0        — deterministic policy & charter linting          |
|   Constitution Charter     — hard invariant & constraint verification        |
|   Bicameral Veto Gate      — dual-chamber approval before irreversible ops   |
|   Gettier Preflight        — justified-true-belief evidence check            |
+--------------------+----------------------------------+----------------------+
                     |                                  |
                     v                                  v
+------------------------------------+  +--------------------------------------+
|   Zero-Dependency Stdlib Engine    |  |   Policy Verdict & Veto Receipt      |
|   requires-python = ">=3.11"       |  |   ALLOW | VETO | ESCALATE            |
|   `py.typed` exported              |  |   Deterministic exit code for CI     |
+--------------------+---------------+  +------------------+-------------------+
                     |                                     |
                     +------------------+------------------+
                                        v
+------------------------------------------------------------------------------+
|                 Guarded Irreversible Agent Action Boundary                   |
|   Zero LLM calls on the policy gate | Sub-millisecond local evaluation       |
+------------------------------------------------------------------------------+
```

## Core Governance Planes

### 1. `KREDO-LINTER v8.0` & Constitution Charter Verification
- Deterministically lints proposed agent actions and operating charters against non-negotiable policy invariants.
- Catches missing constraints, vague directives, or policy drift before execution begins.

### 2. Bicameral Veto Gate
- Separates proposal generation from independent policy veto review so irreversible actions cannot silently self-approve.

### 3. Gettier Preflight Checklist
- Ensures claimed readiness rests on verified evidence rather than accidental or ungrounded confidence (avoiding epistemic shortcuts before mutating state).

### 4. Step-0 Alignment
- Verifies scope, authority, and reversibility at the very start of a workflow (`Step-0`) prior to invoking tools with side effects.

### 5. Zero-Dependency CLI & Stdio MCP Server
- Ships with `dependencies = []` (`requires-python = ">=3.11"`), `py.typed`, CLI (`kredo-gate`), and Stdio MCP server (`kredo-gate-mcp`).

## Key Source Modules & Symbols

| Module / Path | Primary Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/kredo_gate/` | KREDO-LINTER v8.0, charter, veto, Gettier & Step-0 | `mutmut` target package |
| `src/kredo_gate/cli.py` | CLI entrypoint | `kredo_gate.cli:main` (`kredo-gate`) |
| `src/kredo_gate/mcp_server.py` | Stdio MCP server entrypoint | `kredo_gate.mcp_server:main` (`kredo-gate-mcp`) |
| `src/kredo_gate/py.typed` | PEP 561 strict typing marker | `mypy --strict` (`python_version = "3.11"`) |
| `tests/` | Unit & governance test suites | `pytest -q`, `pythonpath = ["src", "."]` |

## AIAG-VDA FMEA Failure Mode Matrix

| Failure Mode | Potential Effect | Severity | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Irreversible action skips policy check | Data loss or unauthorized mutation | High | Medium | High | Step-0 alignment & bicameral veto gate |
| Self-approved agent proposal | Bypassed separation of duties | High | Medium | High | Bicameral dual-chamber veto requirement |
| Ungrounded "Gettier" pass-by-chance | False confidence before prod change | High | Medium | Medium | Gettier preflight evidence checklist |
| Ambiguous constitution charter | Unenforceable policy rules | Medium | Medium | High | `KREDO-LINTER v8.0` deterministic checks |
| LLM-based guardrails bypassed via jailbreak | Policy evasion | High | Medium | Medium | Deterministic zero-LLM rule gate |
| Non-deterministic policy verdicts | Flaky CI/agent runs | Low | Low | High | Pure stdlib deterministic execution |
| Missing runtime prompt-injection WAF | Malicious external input enters loop | High | Medium | Medium | Pair with `Lakera Guard` or `NeMo Guardrails` |
| Misuse as OS container sandbox | Unisolated shell execution | High | Low | Medium | Pair with Docker/seccomp/sandbox boundaries |

## Verification & Quality Gates

- **Tests:** `pytest` (`testpaths = ["tests"]`, `pythonpath = ["src", "."]`, `addopts = "-q"`).
- **Static Checks:** `ruff` (`line-length = 100`, `target-version = "py311"`, `select = ["E", "F", "I", "UP", "B", "SIM"]`), `mypy` (`strict = true`, `python_version = "3.11"`).
- **Mutation Testing:** `mutmut` targeting `src/kredo_gate` (`tests_dir = ["tests"]`).
- **License:** `Apache-2.0`.

## Operational & Scope Boundaries

- `kredo-gate` is a **deterministic pre-action governance and epistemic preflight gate** for AI agents.
- It does **not** replace ML prompt-injection gateways (`Lakera Guard`), dialog-flow controllers (`NVIDIA NeMo Guardrails`), or schema re-prompting validators (`Guardrails AI`).

## Appendix: Package Metadata

- **Version:** `0.1.2` (`Development Status :: 4 - Beta`).
- **Python Support:** `3.11`, `3.12` (`dependencies = []`).
- **CLI Entrypoint:** `kredo-gate = "kredo_gate.cli:main"`.
- **MCP Entrypoint:** `kredo-gate-mcp = "kredo_gate.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/kredo-gate`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/kredo-gate/issues`.
- **Keywords:** `kredo`, `constitution`, `veto`, `governance`, `checklist`, `alignment`, `mcp`.
- **Build Backend:** `setuptools>=75.0.0`.
- **Typing Marker:** `kredo_gate = ["py.typed"]` (`mypy --strict`).
- **Linting:** `ruff` (`E`, `F`, `I`, `UP`, `B`, `SIM`).
- **Mutation Target:** `src/kredo_gate`.
- **Zero Egress:** Evaluates policies locally with zero external API calls.
- **Deterministic Guarantee:** Same inputs yield identical `ALLOW`/`VETO` verdicts.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with `docs/COMPETITIVE_RESEARCH.md`.
- **Review Cadence:** Re-check `KREDO-LINTER v8.0` and charter rules on release.
