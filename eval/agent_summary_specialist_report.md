# Agent Evaluation Report — `summary_specialist`

**Analysis Mode**: Direct Analysis
**Evaluated**: 2026-11-30
**Source**: `agents/summary_specialist.yaml`

---

## Metadata

| Field | Value |
|---|---|
| Kind | `native` |
| LLM | `groq/openai/gpt-oss-120b` |
| Style | `react_core` |
| Tools | None |
| Collaborators | None |
| Skills | None |
| Knowledge Bases | None |
| Instructions (lines) | 15 |
| Guidelines | None |

---

## Dimension Scores

| Dimension | Score | Rating |
|---|---|---|
| 1 — Task Understanding | 5 / 5 | Excellent |
| 2 — Scope & Applicability | 5 / 5 | Excellent |
| 3 — Execution & Tool Grounding | 5 / 5 | Excellent |
| 4 — Instruction Followability | 4 / 5 | Good |
| 5 — State & Conflict Manageability | 4 / 5 | Good |

**Overall Achievability: 4.6 / 5 — Highly Achievable**

---

## Findings

### Finding 1 — "Root Cause" Field Requires Upstream Data Not Verifiable at Agent Level (Judgment)
**Dimension**: 5 — State & Conflict Manageability | **Severity**: Low

**Evidence**:
> "**Root Cause**: A brief plain-language explanation of what caused the incident."

`summary_specialist` is instructed to include Root Cause, but it has no tool or KB — it depends entirely on the `root_cause` field being passed in via `map_input` from the flow. If the upstream `runbook_specialist` agent returns an empty or incomplete `root_cause` (e.g. a KB miss), the summary will silently omit or fabricate the field. This is an upstream dependency risk, not an instruction bug.

**Recommended change**: Add a guard: *"If Root Cause is not provided or is empty, write: 'Root cause not identified — manual investigation may be required'."*

---

### Finding 2 — 9-Field Output Checklist Risk (Judgment)
**Dimension**: 4 — Instruction Followability | **Severity**: Low

**Evidence**:
> "produce a resolution summary that includes ALL of the following, clearly labelled: Ticket ID, Ticket URL, Category, Severity, Affected System, Root Cause, Action Taken, Status, Explanation"

9 required fields with the qualifier "ALL of the following" creates a checklist the LLM must maintain through its entire generation. Missing a field is a subtle failure — the user gets an incomplete report with no error. In practice `react_core` style agents handle this well for static lists, but the risk is non-zero for longer responses.

**Recommended change**: Consider using `structured_output` with a JSON schema defining the 9 fields. This enforces completeness deterministically rather than relying on LLM instruction following.

---

### Finding 3 — "Explanation" Field Defined Too Broadly (Judgment)
**Dimension**: 4 — Instruction Followability | **Severity**: Low

**Evidence**:
> "**Explanation**: A plain-language explanation of why the incident was classified as it was and what was done about it."

"Why the incident was classified as it was" requires the agent to reason about the classification decision — but it was not the classifier. It is composing a summary from structured fields. The agent will synthesise an explanation from the passed-in category/severity values, which is correct behaviour, but the instruction implies original reasoning rather than synthesis.

**Recommended change**: Reword to: *"**Explanation**: Summarise, in plain language, what category and severity were assigned and what remediation action was taken, based on the fields provided."*

---

## Summary
`summary_specialist` is a well-scoped, no-tool synthesis agent with a clear and complete output specification. Its main risk is upstream data dependency (empty fields from prior agents) and the LLM checklist risk of maintaining 9 required fields. Neither is blocking for the demo. Using `structured_output` would eliminate the checklist risk entirely for production use.
