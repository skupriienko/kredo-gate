# kredo-gate Technical Specification

**Package:** `kredo-gate` (`kredo_gate`) · **Version:** `0.1.1`

## Problem Statement

Autonomous agents and CI pipelines risk executing irreversible actions without verifiable policy and separation-of-powers checks.

## Architecture & Modules

- `engine.py` — 5-pillar governance engine (`lint_kredo_v8`, `check_project_constitution`, `check_bicameral_veto`, `prove_gettier_checklist`, `check_gracian_step0`, `evaluate_constitutional_gate`).
- `models.py` — Typed `GateDecision`, `GovernanceReport`, `RuleFinding`, `Severity`.
- `cli.py` & `mcp_server.py` — CLI subcommands (`evaluate`, `kredo-lint`, `veto`, `checklist`, `license`) and stdio MCP server.

## Invariants & Verification

- Bicameral veto rejects self-approval (`proposer == reviewer`) or unapproved high-risk transitions.
- Every `GovernanceReport` emits a deterministic `receipt_sha256`.
