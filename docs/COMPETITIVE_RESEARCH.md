# Competitive Research — `kredo-gate`

## Executive Summary

AI agent safety and verification frameworks fall into three primary categories: (1) **programmable dialog/tool guardrails** (**`NVIDIA NeMo Guardrails`**), (2) **output-schema validators with re-prompting** (**`Guardrails AI`**), and (3) **commercial runtime security gateways** (**`Lakera Guard`**). Recent academic work (**`PAVE`**, **`EVIA`**, **`VEX-Bench`**) also highlights the danger of *epistemic shortcuts*—agents arriving at plausible outputs without verified evidence.

**`kredo-gate`** (`v0.1.2`, `Apache-2.0`, `dependencies = []`) targets the **deterministic, zero-LLM pre-action governance layer**: `KREDO-LINTER v8.0`, constitution charter verification, a bicameral veto gate, a Gettier preflight checklist, and Step-0 alignment via CLI and Stdio MCP (`kredo-gate-mcp`).

## Key Research Findings (With Verified Primary Citations)

1. **`NVIDIA NeMo Guardrails` Controls Multi-Turn Dialog & Retrieval Rails via Colang:** Open-source (`Apache-2.0`) middleware supporting input, output, retrieval (RAG grounding), and execution/tool rails ([NVIDIA/NeMo-Guardrails GitHub](https://github.com/NVIDIA/NeMo-Guardrails)).
2. **`Guardrails AI` Enforces Output Schema & Validator Loops:** Open-source Python framework (`Apache-2.0`) using RAIL/validator hubs with automated re-prompting when LLM output fails constraints ([guardrails-ai/guardrails GitHub](https://github.com/guardrails-ai/guardrails)).
3. **`Lakera Guard` Intercepts Prompt Injections & Jailbreaks at the Edge:** Commercial security gateway designed for real-time threat filtering and centralized enterprise DLP policies ([Lakera Guard](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlXKWrhbT6CLzwpRIEg7ivEhU7oLg2MjRMb8xCoIn3IIE-5W7GbRFhyWBQozeCbOuWeKmdVTbuBDMfo9CErXkZul0ZMM8vIlUhRsWhUMyqSf5Ld3Dket-QbCM=)).
4. **Epistemic Monitors (`EVIA`) Curb Shortcuts in Interactive Agents:** OpenReview research shows interactive agents can skip verification steps and succeed by chance unless action-level evidence sufficiency is monitored ([EVIA OpenReview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlpom1KV4zyVTddAsdS05H3njNXq8CA--dWfZjrVoXXyx6zCW3ltRUfGfnlh6816f1sNpAfHfIZhIfDyHse7FmTJADJQXdt0ie6K1_6b-6g0TT4bwAfRKa1DFBSm-AclWDPmUpTM1k4KQ6O6n6Mii15Yx0zvoTj47yFPaCPPp2iGciqLoPir5Wec6iIwd8IbctSF8mhd6MK-uEq7kDVSnPbYca6Z98l3xu)).
5. **`PAVE` & `VEX-Bench` Expose "Trust, But Don't Verify" Blind Spots:** Models frequently accept misleading evidence or rely on stylistic cues rather than verifying claims before acting ([PAVE arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEtO5FDE1WbCBHRFGIkW89rjpS6M3ZYqmLPSSuIb4Dt87tcRx80NN2ReT7m9Y0_-jjRk9scobok7jClib0cxbFjckMn5os6J8VLt3LZa5wjYEmDwwAly1zHrA==); [VEX-Bench arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZvSufQlWk3TfKrk8fjve3WHm6ZBcY8UagHh6buwXSW1jMG2GQ62dT1snnkQ0M_nI9AH9si4CpPfbqZqzrymDp1_i4PYTApwU3ja8ZsqWYcaIR3kFdnaqM0Q==)).
6. **Zero-LLM Policy Gates Complement Probabilistic Defenses:** Combining deterministic charter/veto gates (`kredo-gate`) with runtime classifiers (`Lakera Guard` / `NeMo`) eliminates single-point-of-failure policy evasion.

## Named Competitor Profiles

### 1. `NVIDIA NeMo Guardrails`
- **Architecture:** Programmable Python middleware (`Apache-2.0`) using Colang dialog flows across input, output, retrieval, and execution rails.
- **Strengths:** Mature multi-turn conversation control and built-in RAG fact-checking rails.
- **Weaknesses:** Heavier runtime footprint; does not package `KREDO-LINTER v8.0`, bicameral veto gates, or Gettier preflight checklists.

### 2. `Guardrails AI`
- **Architecture:** Python validation framework (`Apache-2.0`) applying Hub validators and structured re-prompting loops.
- **Strengths:** Strong structured-output enforcement and rich community validator catalog.
- **Weaknesses:** Focused on output schemas rather than Step-0 alignment, constitution charters, or bicameral veto gating.

### 3. `Lakera Guard`
- **Architecture:** Enterprise API gateway detecting prompt injections, jailbreaks, and PII leakage in real time.
- **Strengths:** Fast ML-backed threat detection against novel zero-day prompt injections.
- **Weaknesses:** Proprietary commercial API; requires network calls and does not enforce repo-local constitution charters.

### 4. `EVIA` / Research Epistemic Monitors
- **Architecture:** Academic evidence-grounded monitoring frameworks checking action-level evidence sufficiency.
- **Strengths:** Theoretically rigorous prevention of epistemic shortcuts in interactive loops.
- **Weaknesses:** Research prototypes rather than packaged zero-dependency CLI/MCP tools.

## 10-Dimension Competitive Comparison Matrix

| Dimension | **`kredo-gate` (`v0.1.2`)** | **`NeMo Guardrails`** | **`Guardrails AI`** | **`Lakera Guard`** | **`EVIA` (Research)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. `KREDO-LINTER v8.0` / Charter** | Yes (built-in) | Colang rails | No | No | No |
| **2. Bicameral Veto Gate** | Yes (built-in) | No | No | No | No |
| **3. Gettier Preflight Checklist** | Yes (built-in) | No | No | No | Evidence monitor |
| **4. Step-0 Alignment Check** | Yes (built-in) | Input rail | No | No | No |
| **5. Zero-Day Prompt Injection ML** | No | Partial | Hub validator | Yes (core) | No |
| **6. Structured Output Re-Prompt** | No | Partial | Yes (core) | No | No |
| **7. Zero Runtime Python Deps** | Yes (`dependencies = []`) | Heavy | Moderate | SaaS API | Research deps |
| **8. Offline / Zero-Egress CI** | Yes | Configurable | Configurable | No (API) | Local |
| **9. Stdio MCP Server** | Yes (`kredo-gate-mcp`) | No | No | No | No |
| **10. License** | `Apache-2.0` | `Apache-2.0` | `Apache-2.0` | Commercial | Research |

## Detailed Trade-Off Analysis

### 1. Deterministic Governance vs. ML Threat Filtering
- `kredo-gate` enforces exact, auditable policy invariants (`Step-0`, `KREDO-LINTER v8.0`, bicameral veto, Gettier preflight) with zero LLM calls and zero network latency.
- Pair it with **`Lakera Guard`** or **`NeMo Guardrails`** when defending untrusted public chat endpoints against adversarial prompt injections.

### 2. Defense-in-Depth Agent Stack
- **Edge Security:** `Lakera Guard` (jailbreak / prompt-injection filter).
- **Schema Integrity:** `Guardrails AI` (structured output parsing).
- **Pre-Action Governance:** `kredo-gate` (charter, veto, Gettier evidence, Step-0 alignment).

## When Competitors Are Strictly Superior

- **Choose `NVIDIA NeMo Guardrails`** when governing complex multi-turn conversational dialog flows via Colang.
- **Choose `Guardrails AI`** when enforcing structured JSON/XML output schemas with automated re-prompting loops.
- **Choose `Lakera Guard`** when blocking live zero-day prompt injections and jailbreaks at an enterprise API gateway.

## References Index

- [NVIDIA/NeMo-Guardrails (GitHub)](https://github.com/NVIDIA/NeMo-Guardrails)
- [guardrails-ai/guardrails (GitHub)](https://github.com/guardrails-ai/guardrails)
- [Lakera Guard](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlXKWrhbT6CLzwpRIEg7ivEhU7oLg2MjRMb8xCoIn3IIE-5W7GbRFhyWBQozeCbOuWeKmdVTbuBDMfo9CErXkZul0ZMM8vIlUhRsWhUMyqSf5Ld3Dket-QbCM=)
- [EVIA — OpenReview](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlpom1KV4zyVTddAsdS05H3njNXq8CA--dWfZjrVoXXyx6zCW3ltRUfGfnlh6816f1sNpAfHfIZhIfDyHse7FmTJADJQXdt0ie6K1_6b-6g0TT4bwAfRKa1DFBSm-AclWDPmUpTM1k4KQ6O6n6Mii15Yx0zvoTj47yFPaCPPp2iGciqLoPir5Wec6iIwd8IbctSF8mhd6MK-uEq7kDVSnPbYca6Z98l3xu)
- [PAVE — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEtO5FDE1WbCBHRFGIkW89rjpS6M3ZYqmLPSSuIb4Dt87tcRx80NN2ReT7m9Y0_-jjRk9scobok7jClib0cxbFjckMn5os6J8VLt3LZa5wjYEmDwwAly1zHrA==)
- [VEX-Bench — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZvSufQlWk3TfKrk8fjve3WHm6ZBcY8UagHh6buwXSW1jMG2GQ62dT1snnkQ0M_nI9AH9si4CpPfbqZqzrymDp1_i4PYTApwU3ja8ZsqWYcaIR3kFdnaqM0Q==)

## Appendix: Package & Verification Metadata

- **Version:** `0.1.2` (`pyproject.toml`, `Apache-2.0`, `dependencies = []`).
- **Python Support:** `3.11`, `3.12`.
- **CLI Entrypoint:** `kredo-gate = "kredo_gate.cli:main"`.
- **MCP Entrypoint:** `kredo-gate-mcp = "kredo_gate.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/kredo-gate`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/kredo-gate/issues`.
- **Keywords:** `kredo`, `constitution`, `veto`, `governance`, `checklist`, `alignment`, `mcp`.
- **Mutation Target:** `src/kredo_gate` via `mutmut`.
- **Static Checks:** `ruff` (`E/F/I/UP/B/SIM`), `mypy --strict`.
- **Zero Egress:** Evaluates charters and veto gates locally with zero external calls.
- **Defense-in-Depth:** Pair with `Lakera Guard` and `NeMo Guardrails` at untrusted edges.
- **Step-0 Principle:** Verify authority and reversibility before mutating state.
- **Bicameral Principle:** Separate proposal generation from independent veto approval.
- **Gettier Principle:** Require justified, verified evidence rather than accidental confidence.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with this file.
- **Review Cadence:** Re-evaluate `NeMo Guardrails`, `Guardrails AI`, and `Lakera` on release.
- **Audit Status:** Grounded directly in `pyproject.toml` and `src/kredo_gate/`.
- **Source Verification:** Primary links verified via web search against GitHub, OpenReview, and arXiv.
- **Build Backend:** `setuptools>=75.0.0`.
- **Typing Marker:** `kredo_gate = ["py.typed"]`.
- **Test Options:** `pytest -q` (`testpaths = ["tests"]`).
- **License Posture:** Permissive `Apache-2.0`.
- **Non-Goal:** Does not replace OS-level sandboxing or runtime ML prompt-injection WAFs.
- **Next Milestone:** Track new agentic governance standards and MCP policy extensions.
- **CI Integration:** Deterministic `ALLOW`/`VETO` exit codes block unapproved actions.
- **Reproducibility:** Pure stdlib execution ensures identical verdicts across environments.
- **Community:** Open-source contributions welcome under `Apache-2.0`.
- **Governance Note:** Human sign-off remains mandatory for irreversible production operations.
- **Step-0 Gate:** Checks scope, authority, and reversibility before side effects.
- **Charter Linting:** `KREDO-LINTER v8.0` flags ambiguous or missing invariants.
- **Bicameral Check:** Prevents proposals from self-approving without veto review.
- **Gettier Check:** Rejects ungrounded pass-by-chance readiness claims.
- **NeMo Pair:** Use `NVIDIA NeMo Guardrails` for multi-turn Colang dialog rails.
- **Guardrails AI Pair:** Use `Guardrails AI` for structured output schema re-prompting.
- **Lakera Pair:** Use `Lakera Guard` for edge ML prompt-injection detection.
- **EVIA Research:** Highlights action-level epistemic monitoring for interactive agents.
- **PAVE Research:** Benchmarks verifier arbitration under conflicting priors and evidence.
- **VEX-Bench Research:** Evaluates verification complexity of generated misinformation.
- **Zero-LLM Gate:** Policy decisions stay fast, repeatable, and jailbreak-resistant.
- **Offline CI:** Runs with zero external API keys or network dependencies.
- **MCP Integration:** `kredo-gate-mcp` exposes checks over Stdio JSON-RPC 2.0.
- **Python Stack:** `requires-python = ">=3.11"`, `dependencies = []`.
- **Mutation Testing:** `mutmut` targets `src/kredo_gate`.
- **Strict Typing:** `mypy --strict` with `py.typed` exported.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).

