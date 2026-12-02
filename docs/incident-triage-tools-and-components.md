# IT Incident Triage — Tools and Components Analysis

**Project Name**: IT Incident Triage — Intelligent Automation
**Project Directory**: `incident-triage-wxo-agents/`
**Analysis Date**: 2026-11-30
**Analyzed By**: wxo-analyzer skill

---

## Component Inventory

| Component | Type | File | Used By |
|---|---|---|---|
| `create_support_ticket` | Python Tool | `tools/create_support_ticket.py` | `first_responder` |
| `execute_remediation_action` | Python Tool | `tools/execute_remediation_action.py` | `remediation_engineer` |
| `incident_triage_orchestration` | Flow Tool (`@flow`) | `tools/incident_triage_orchestration.py` | `incident_triage_coordinator` |
| `incident_runbooks` | Knowledge Base | `knowledge-bases/incident_runbooks.yaml` | `runbook_specialist` |

**Connections**: 0 (no external system connections — all actions mocked for demo)

---

## Component Dependency Diagram

```mermaid
flowchart LR
    subgraph Agents
        coord["incident_triage_coordinator"]
        fr["first_responder"]
        rb["runbook_specialist"]
        re["remediation_engineer"]
        ss["summary_specialist"]
    end

    subgraph Tools
        orch["incident_triage_orchestration\n@flow"]
        cst["create_support_ticket\nPython Tool"]
        era["execute_remediation_action\nPython Tool"]
    end

    subgraph DataSources ["Knowledge"]
        kb[("incident_runbooks KB\n• network_vpn_runbook.txt\n• scada_application_runbook.txt\n• billing_access_runbook.txt")]
    end

    coord --> orch
    fr --> cst
    rb --> kb
    re --> era

    style orch fill:#fef9c3
    style cst fill:#fef9c3
    style era fill:#fef9c3
    style kb fill:#e8f5e9
    style coord fill:#dbeafe
    style fr fill:#dbeafe
    style rb fill:#dbeafe
    style re fill:#dbeafe
    style ss fill:#dbeafe
```

---

## Python Tools

---

### Python Tool: `create_support_ticket`

**File**: `tools/create_support_ticket.py`
**Purpose**: Generates a unique mock support ticket identifier and URL for every IT incident. No real ITSM system is connected — the ticket ID is a randomly generated hex value.

**Parameters**:

| Parameter | Type | Required | Description |
|---|---|---|---|
| `incident_description` | str | Yes | Original free-text incident description |
| `affected_system` | str | Yes | The system or service affected |
| `user_impact` | str | Yes | Description of how users are affected |
| `category` | str | Yes | Incident category (Network / Application / Access / Infrastructure) |
| `severity` | str | Yes | Severity level (Critical / High / Medium / Low) |

**Returns**: `SupportTicket(ticket_id: str, ticket_url: str)`
- `ticket_id`: Format `TKT-<4-byte HEX>` (e.g. `TKT-A3F1C2D4`)
- `ticket_url`: Format `https://itsm.example.com/tickets/TKT-<HEX>`

**Permission**: `WRITE_ONLY`

**Dependencies**:
- Python standard library: `secrets`
- Pydantic: `BaseModel`
- No external APIs or connections required

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Data volume (output size) | ✅ Minimal — 2 short string fields |
| Idempotency | ⚠️ No — each call generates a different ticket ID (`secrets.token_hex`) |
| Destructiveness | ✅ None (mock only, no real system writes) |
| Error handling | ⚠️ None — always succeeds (mock) |
| Production readiness | 🔴 Demo-grade — requires real ITSM integration for production |

**Used By**: `first_responder`

---

### Python Tool: `execute_remediation_action`

**File**: `tools/execute_remediation_action.py`
**Purpose**: Simulates execution of an IT remediation action and returns a fixed success confirmation. No real infrastructure calls are made — the tool always returns `status: "Auto-resolved"` regardless of the input action.

**Parameters**:

| Parameter | Type | Required | Description |
|---|---|---|---|
| `remediation_action` | str | Yes | The specific remediation action to execute (e.g. "VPN gateway service restarted") |

**Returns**: `RemediationResult(status: str, confirmation: str)`
- `status`: Always `"Auto-resolved"` (mock)
- `confirmation`: `"Remediation action completed successfully: <action>. The affected system has been restored to normal operation."`

**Permission**: `WRITE_ONLY`

**Dependencies**:
- Pydantic: `BaseModel`
- No external APIs or connections required

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Data volume | ✅ Minimal — 2 short string fields |
| Idempotency | ✅ Yes — same input always produces the same output (mock) |
| Destructiveness | ✅ None (mock only) |
| Error handling | ⚠️ None — always succeeds (no real execution) |
| Production readiness | 🔴 Demo-grade — requires real infrastructure integration for production |

**Used By**: `remediation_engineer`

---

## Flow Tool

---

### Flow Tool: `incident_triage_orchestration`

**File**: `tools/incident_triage_orchestration.py`
**Type**: `@flow` (watsonx Orchestrate native flow)
**Purpose**: The mandatory end-to-end coordinator for incident triage. Calls each of the 4 specialist agents in strict sequential order, wires structured data between steps via typed Pydantic schemas and explicit `map_input` calls, and returns the final resolution summary. Invoked by `incident_triage_coordinator`.

**Input Schema**:
```
TriageInput:
  incident_description: str
```

**Flow Steps** (sequential, no branching):

| Step | Node Name | Agent Called | Inputs Received | Outputs Produced |
|---|---|---|---|---|
| 1 | `first_responder_step` | `first_responder` | `incident_description` | `category`, `severity`, `affected_system`, `user_impact`, `ticket_id`, `ticket_url` |
| 2 | `runbook_specialist_step` | `runbook_specialist` | `incident_description`, `category`, `severity` | `root_cause`, `resolution_steps[]`, `remediation_action` |
| 3 | `remediation_engineer_step` | `remediation_engineer` | `remediation_action` | `status`, `confirmation` |
| 4 | `summary_specialist_step` | `summary_specialist` | `ticket_id`, `ticket_url`, `category`, `severity`, `affected_system`, `root_cause`, `remediation_action`, `confirmation` | Final plain-language resolution summary |

**Key Configuration**:
- `suppress_agent_summarization: True` — flow output is returned verbatim to the calling agent (bypasses coordinator LLM re-formatting)
- All agent nodes use typed `output_schema` (Pydantic models) for field-level output extraction
- All inter-step data wired via explicit `.map_input()` calls — no implicit state

**Output Schema**: Free-text (final `summary_specialist_step` output — no structured output schema defined)

**Anti-Pattern Check**:
| Check | Result |
|---|---|
| Sequential vs. branching | ✅ Fully sequential — deterministic execution |
| State management | ✅ Explicit Pydantic schemas + map_input |
| Output schema (Steps 1–3) | ✅ Typed output schemas defined |
| Output schema (Step 4) | ⚠️ Advisory — `summary_specialist_step` has no `output_schema`; output is free text |
| suppress_agent_summarization | ✅ Correctly set — avoids double-formatting |
| Error handling | ⚠️ No `NodeErrorHandlerConfig` — any step failure propagates as unhandled |

**Used By**: `incident_triage_coordinator`

---

## Knowledge Base

---

### Knowledge Base: `incident_runbooks`

**Spec File**: `knowledge-bases/incident_runbooks.yaml`
**Purpose**: Provides resolution guidance — root cause, resolution steps, and remediation action — for the three demonstration incident types. Queried exclusively by `runbook_specialist`.

**Provider**: Built-in Milvus (watsonx Orchestrate platform default — no external infrastructure required)

**Configuration**:
```yaml
name: incident_runbooks
kind: knowledge_base
documents:
  - runbooks/network_vpn_runbook.txt
  - runbooks/scada_application_runbook.txt
  - runbooks/billing_access_runbook.txt
```

**Documents**:

| File | Scenario | Category | Severity | Remediation Action |
|---|---|---|---|---|
| `network_vpn_runbook.txt` | VPN connection failure | Network | High | VPN gateway service restarted |
| `scada_application_runbook.txt` | SCADA dashboard unavailable | Application | Critical | SCADA web service restarted |
| `billing_access_runbook.txt` | Billing system access issue | Access | High | User account unlocked |

**Status**: Ready (indexed, `Ready: True`, `built_in_index_status: ready`)
**Total Size**: ~4.5 KB across 3 documents

**Retrieval Configuration**:
- `top_k` / passage limit: **Not configured** — platform default applied
- Risk: Acceptable for 3-document demo KB; must configure limit before expanding the library

**Used By**: `runbook_specialist` (Step 2 of the orchestration flow)

---

## Scripts

| Script | Purpose |
|---|---|
| `scripts/import-all.sh` | Imports all resources in dependency order: KB → Python tools → Specialist agents → Flow → Coordinator |
| `scripts/delete-all.sh` | Removes all resources in reverse order: Coordinator → Flow → Specialist agents → Python tools → KB |

---

## Connections

**No connections defined.** All tools are mocked for the demo — no external system credentials are required.

For a production implementation, the following connections would be required:

| Connection | Purpose | Required By |
|---|---|---|
| ITSM Connection | Real ticket creation (ServiceNow, Jira, etc.) | `create_support_ticket` replacement |
| Infrastructure API | Real remediation actions (VPN restart, service restart, IAM) | `execute_remediation_action` replacement |
