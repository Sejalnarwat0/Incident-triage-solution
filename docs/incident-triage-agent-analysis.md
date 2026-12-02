# IT Incident Triage — Agent Analysis

**Project Name**: IT Incident Triage — Intelligent Automation
**Project Directory**: `incident-triage-wxo-agents/`
**Analysis Date**: 2026-11-30
**Analyzed By**: wxo-analyzer skill

---

## Agent Inventory

| Agent | Kind | LLM | Tools | KB | Instructions |
|---|---|---|---|---|---|
| `incident_triage_coordinator` | native | groq/openai/gpt-oss-120b | 1 (flow) | — | 10 lines |
| `first_responder` | native | groq/openai/gpt-oss-120b | 1 (python) | — | 22 lines |
| `runbook_specialist` | native | groq/openai/gpt-oss-120b | — | 1 | 15 lines |
| `remediation_engineer` | native | groq/openai/gpt-oss-120b | 1 (python) | — | 11 lines |
| `summary_specialist` | native | groq/openai/gpt-oss-120b | — | — | 15 lines |

---

## Agent Collaboration Diagram

```mermaid
flowchart LR
    coord["incident_triage_coordinator"]
    orch(["incident_triage_orchestration\n@flow"])
    fr["first_responder"]
    rb["runbook_specialist"]
    re["remediation_engineer"]
    ss["summary_specialist"]

    coord -- "invokes" --> orch
    orch -- "Step 1: incident_description" --> fr
    fr -- "category, severity, affected_system\nuser_impact, ticket_id, ticket_url" --> rb
    rb -- "root_cause, resolution_steps\nremediation_action" --> re
    re -- "status, confirmation" --> ss
    ss -- "plain-language summary" --> coord

    style coord fill:#dbeafe
    style fr fill:#dbeafe
    style rb fill:#dbeafe
    style re fill:#dbeafe
    style ss fill:#dbeafe
    style orch fill:#fef9c3
```

---

## Agent Detail

---

### Agent: `incident_triage_coordinator`

**Type**: native | **Style**: react_core | **LLM**: groq/openai/gpt-oss-120b

**Purpose**:
The user-facing entry and exit point for the entire triage system. Accepts a free-text incident description from the user, immediately invokes the `incident_triage_orchestration` flow, and presents the returned resolution summary to the user. Handles greetings and "what do you do" questions but does not perform any triage reasoning itself.

**Configuration**:
- Hidden: false
- Welcome message: "IT Incident Triage — Automated Support"
- Starter prompts: 3 (one per demo scenario)
- `is_default_message: false` (custom welcome active)

**Capabilities**:
- **Tools**: `incident_triage_orchestration` (flow) — single input: `incident_description: str`
- **Collaborators**: None
- **Knowledge Bases**: None

**Instructions Summary** (10 lines):
1. Acknowledge the incident and confirm triage is starting
2. Call `incident_triage_orchestration` with the user's description
3. Present the full summary returned by the flow, exactly as provided
4. Do not classify, search runbooks, or execute remediation
5. Greeting handler: explain the system if asked

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Instruction length (10 lines) | ✅ Optimal (≤100) |
| Tool count (1) | ✅ Optimal (≤10) |
| State management | ✅ No hidden state — all data in flow |
| Autonomy controls | ✅ Passes through to flow; no independent actions |
| Business process logic | ✅ None — flow handles this |
| Failure handling | ⚠️ Warning — no error handler if flow fails |

**Relationships**:
- **Invokes**: `incident_triage_orchestration` (flow)
- **Presented to**: End user (IT staff / operations)

---

### Agent: `first_responder`

**Type**: native | **Style**: react_core | **LLM**: groq/openai/gpt-oss-120b

**Purpose**:
Fulfils BRD requirements BR-01 (Incident Classification) and BR-02 (Ticket Creation) in a single step. Reads the free-text incident description, assigns a category and severity, identifies the affected system and user impact, then calls `create_support_ticket` to generate a unique mock ticket ID and URL. Returns 6 structured fields to the flow.

**Configuration**:
- Hidden: false
- No welcome content (specialist agent — not user-facing)

**Capabilities**:
- **Tools**: `create_support_ticket` — 5 params: `incident_description`, `affected_system`, `user_impact`, `category`, `severity`
- **Collaborators**: None
- **Knowledge Bases**: None

**Instructions Summary** (22 lines):
1. Classify category — choose one of: Network, Application, Access, Infrastructure
2. Classify severity — Critical / High / Medium / Low with explicit rubric
3. Identify affected system from the description
4. Identify user impact
5. Call `create_support_ticket` with all five fields
6. Return structured output: `category`, `severity`, `affected_system`, `user_impact`, `ticket_id`, `ticket_url`
7. Boundary: "Do not ask for clarification. Do not search for runbooks."

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Instruction length (22 lines) | ✅ Optimal |
| Tool count (1) | ✅ Optimal |
| State management | ✅ All outputs returned as structured fields |
| Severity rubric | ✅ Explicit, deterministic |
| Ambiguous category fallback | ⚠️ Advisory — no default for edge cases |
| Tool parameter phrasing | ⚠️ Advisory — "four fields" should read "five fields" |

**Relationships**:
- **Invoked by**: `incident_triage_orchestration` (Step 1)
- **Calls**: `create_support_ticket`
- **Outputs to**: `runbook_specialist_step` (category, severity) + `summary_specialist_step` (ticket_id, ticket_url, category, severity, affected_system)

---

### Agent: `runbook_specialist`

**Type**: native | **Style**: react_core | **LLM**: groq/openai/gpt-oss-120b

**Purpose**:
Fulfils BRD requirement BR-03 (Runbook Lookup). Receives the incident description, category, and severity from Step 1 and searches the `incident_runbooks` knowledge base to identify the root cause, resolution steps, and the specific remediation action to be executed. Returns 3 structured fields.

**Configuration**:
- Hidden: false
- Knowledge base: `incident_runbooks` (3 documents, status: ready)

**Capabilities**:
- **Tools**: None
- **Collaborators**: None
- **Knowledge Bases**: `incident_runbooks` — 3 runbooks covering Network VPN, SCADA Application, Billing Access

**Instructions Summary** (15 lines):
1. Search `incident_runbooks` KB using incident description, category, severity
2. Extract: root cause, resolution steps (list), remediation action
3. Return structured output: `root_cause`, `resolution_steps`, `remediation_action`
4. Boundary: "Do not create tickets. Do not execute remediation. Do not ask for clarification."

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Instruction length (15 lines) | ✅ Optimal |
| KB retrieval limit | ⚠️ Advisory — no `top_k` configured; unbounded for small demo KB |
| KB miss fallback | ⚠️ Warning — no instruction for when no runbook matches; will hallucinate |
| Tool data overload | ✅ Small KB (4.5 KB total), low risk |
| State management | ✅ No hidden state |

**Relationships**:
- **Invoked by**: `incident_triage_orchestration` (Step 2)
- **Accesses**: `incident_runbooks` KB
- **Inputs from**: `first_responder_step` (category, severity) + flow input (incident_description)
- **Outputs to**: `remediation_engineer_step` (remediation_action) + `summary_specialist_step` (root_cause, remediation_action)

---

### Agent: `remediation_engineer`

**Type**: native | **Style**: react_core | **LLM**: groq/openai/gpt-oss-120b

**Purpose**:
Fulfils BRD requirement BR-04 (Automated Remediation). Receives the remediation action string from `runbook_specialist` and calls `execute_remediation_action` to simulate execution, returning a status and confirmation string. The simplest and most precisely specified agent in the set.

**Configuration**:
- Hidden: false
- No welcome content

**Capabilities**:
- **Tools**: `execute_remediation_action` — 1 param: `remediation_action: str`
- **Collaborators**: None
- **Knowledge Bases**: None

**Instructions Summary** (11 lines):
1. Call `execute_remediation_action` with the exact remediation_action string provided
2. Return `status` and `confirmation` from the tool
3. Boundary: "Do not classify incidents. Do not search runbooks. Execute only the action provided — do not modify or interpret it."

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Instruction length (11 lines) | ✅ Optimal |
| Tool count (1) | ✅ Optimal |
| 1:1 tool parameter match | ✅ Perfect — 1 param, exact match |
| State management | ✅ None required |
| Failure handling | ⚠️ Advisory — tool always succeeds (mock); no error path documented |

**Relationships**:
- **Invoked by**: `incident_triage_orchestration` (Step 3)
- **Calls**: `execute_remediation_action`
- **Inputs from**: `runbook_specialist_step` (remediation_action)
- **Outputs to**: `summary_specialist_step` (confirmation)

---

### Agent: `summary_specialist`

**Type**: native | **Style**: react_core | **LLM**: groq/openai/gpt-oss-120b

**Purpose**:
Fulfils BRD requirements BR-05 (Resolution Summary) and BR-06 (Explainability). Receives 8 structured fields from prior steps and compiles them into a complete, plain-language resolution report covering all 9 required output dimensions. No tools, no KB — pure synthesis.

**Configuration**:
- Hidden: false
- No welcome content

**Capabilities**:
- **Tools**: None
- **Collaborators**: None
- **Knowledge Bases**: None

**Instructions Summary** (15 lines):
Produce a resolution summary including ALL of:
1. Ticket ID
2. Ticket URL
3. Category
4. Severity
5. Affected System
6. Root Cause
7. Action Taken
8. Status
9. Explanation (plain-language classification rationale + action description)

Boundary: "Do not perform any actions, call any tools, or ask questions."

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Instruction length (15 lines) | ✅ Optimal |
| Tool count (0) | ✅ No tools needed — synthesis only |
| 9-field output checklist | ⚠️ Advisory — LLM may silently omit a field; structured_output would enforce completeness |
| Upstream data dependency | ⚠️ Advisory — empty root_cause from KB miss will silently produce incomplete report |
| "Explanation" field scope | ⚠️ Advisory — implies original reasoning; reword to synthesis framing |

**Relationships**:
- **Invoked by**: `incident_triage_orchestration` (Step 4)
- **Inputs from**: `first_responder_step` (ticket_id, ticket_url, category, severity, affected_system) + `runbook_specialist_step` (root_cause, remediation_action) + `remediation_engineer_step` (confirmation)
- **Outputs to**: Flow final output → `incident_triage_coordinator` → User
