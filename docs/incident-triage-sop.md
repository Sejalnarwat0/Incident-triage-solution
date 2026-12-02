# Intelligent Incident Triage — Standard Operating Procedure (SOP)

**Document Type**: SOP  
**Version**: 1.0  
**Date**: 2026  
**Author**: IT Operations, Energy & Utilities Business Unit  
**Source**: `docs/incident-triage-brd.md` — IT ServiceOps Automation BRD v0.5  
**Status**: Draft  

---

## Document Control

**Approvers**:
- Business Owner: IT Leadership
- Process Owner: IT Operations Team Lead
- Compliance: TBD

**Review Cycle**: As required during demo/proof-of-concept phase  
**Next Review Date**: TBD  

---

## 1. Executive Summary

**Procedure Name**: Intelligent Incident Triage — End-to-End Automated Resolution  

**Business Problem**: IT Operations first-line support teams manually classify, investigate, and resolve every incoming incident ticket. This manual triage process is slow, inconsistent across individuals, and forces experienced engineers to spend significant time on simple, repeatable tasks — particularly across critical systems such as SCADA, billing, and network infrastructure.

**Business Objective**: Automate the full incident lifecycle — from the moment a user submits a free-text description through to resolution and confirmation — with no manual intervention required. Every incident produces a consistent, structured resolution summary including ticket ID, category, severity, action taken, and status.

**Scope**:
- **In Scope**: Free-text incident submission, automatic classification, ticket creation, runbook lookup, automated remediation, and plain-language resolution summary. Covers three incident types: Network, Application, and Access.
- **Out of Scope**: Live integration with production systems, human escalation paths, audit logging infrastructure, and end-user portal or ticketing system integration.

**Key Benefits**:
1. Eliminates manual triage effort for known, repeatable incident types.
2. Produces consistent structured resolution records for every incident — not dependent on individual expertise.
3. Reduces resolution time by automating the lookup and execution of known fixes.
4. Preserves the accountability and transparency of the current role-based model while removing manual effort.
5. Demonstrates a working end-to-end proof of concept for stakeholder review.

**Stakeholders**:
- IT Operations Team Lead (owns coordination)
- First Responder (classification and ticketing)
- Knowledge & Runbook Specialist (root cause and resolution lookup)
- Remediation Engineer (fix execution)
- Summary Specialist (resolution reporting)
- IT Leadership (review audience)

**Success Criteria**:
- A user submits a free-text incident description and receives a full resolution summary with no manual steps.
- All three demo scenarios (Network, Application, Access) produce the expected classification, action, and summary.
- The system explains its classification and the action taken in plain language.

---

## 2. Business Process Flow Diagram

```mermaid
flowchart TD
    Start([User Submits Incident Description]) --> Coord["Team Lead\nReceives & coordinates incident"]
    Coord --> FR["First Responder\nClassifies incident\nCreates support ticket"]
    FR --> RB["Runbook Specialist\nSearches knowledge base\nIdentifies root cause & fix"]
    RB --> RE["Remediation Engineer\nExecutes the remediation action"]
    RE --> SS["Summary Specialist\nCompiles resolution report"]
    SS --> End([User Receives Resolution Summary])

    style Start fill:#22c55e,color:#fff
    style End fill:#ef4444,color:#fff
    style Coord fill:#3b82f6,color:#fff
    style FR fill:#3b82f6,color:#fff
    style RB fill:#3b82f6,color:#fff
    style RE fill:#3b82f6,color:#fff
    style SS fill:#3b82f6,color:#fff
```

**Legend**:
- 🟢 **Green oval** — Start / trigger event
- 🔴 **Red oval** — End / final output delivered to user
- 🔵 **Blue rectangle** — Automated specialist step (no manual action required)
- **Arrows** — Sequential, mandatory handoffs; each step feeds its outputs directly into the next
- **Flow characteristic** — Fully sequential; no branching or parallel execution

---

## 3. Business Context

### 3.1 Problem Statement

IT Operations currently handles a high volume of repetitive, low-complexity incidents across critical systems. Every incoming incident — regardless of how simple — requires a first-line agent to manually read it, determine what it is, search for the right runbook, apply the fix, and write up the outcome.

This creates four compounding problems:
1. **Inconsistency** — triage quality depends on the individual handling the ticket, not a standard process.
2. **Delay** — engineers must look up fixes in scattered runbooks before acting.
3. **Wasted capacity** — experienced engineers spend time on incidents with known, scriptable resolutions.
4. **Lack of traceability** — without a structured process, resolution records vary in completeness.

The business impact of not solving this problem is continued high manual effort on low-value tasks, inconsistent service quality, and slower resolution times for incidents affecting critical infrastructure such as SCADA and network operations.

### 3.2 Current State

Today, incident triage is handled by a small human team in clearly defined roles:
- A **Team Lead** receives every incoming incident, assesses its nature, and coordinates the response.
- A **First Responder** determines the incident category and severity and logs a support ticket.
- A **Knowledge & Runbook Specialist** consults internal documentation to find the root cause and resolution steps.
- A **Remediation Engineer** applies the fix and confirms the outcome.
- A **Summary Specialist** compiles the full resolution record and presents it to the requester.

Handoffs between these roles are deliberate and traceable, but they are entirely manual — each step waits on a person to complete their part before the next role can begin.

### 3.3 Desired Future State

The same five-role accountability model is preserved, but every step is performed automatically in strict sequence by a dedicated automated specialist. The user submits a free-text description; the system handles everything else and returns a complete resolution summary. No manual intervention is needed for known incident types. The transparency and role-based traceability of the current model are retained — each automated specialist owns exactly its designated step, with clear inputs and outputs.

---

## 4. Procedure Overview

### 4.1 Purpose and Scope

**Primary Purpose**: Accept a free-text incident description and automatically carry out the full triage lifecycle — classify, ticket, look up, remediate, and summarise — returning a structured resolution summary to the user.

**Secondary Purposes**:
- Demonstrate the feasibility of automated end-to-end incident triage to IT leadership and stakeholders.
- Establish a proof-of-concept architecture for future production use.

**In Scope**: Incident classification, ticket creation, runbook lookup, remediation execution, and resolution summary for Network, Application, and Access incident types.

**Out of Scope**: Live production system connections, human escalation or approval paths, audit logging, and integration with external ticketing portals.

**Dependencies**: The knowledge base must be pre-loaded with resolution guidance for the three demonstration scenarios before the procedure can operate correctly.

---

### 4.2 Roles and Responsibilities

**Team Lead (Coordinator)**
- Responsibilities: Receives the user's incident description; coordinates the full automated response; presents the final resolution summary back to the user.
- Decision Authority: Entry and exit point for every incident — does not make classification or remediation decisions.
- Escalation Path: Not applicable in this demonstration scope.

**First Responder**
- Responsibilities: Reads the incident description; determines the incident category (Network / Application / Access / Infrastructure), severity (Critical / High / Medium / Low), affected system, and user impact; creates a support ticket with a unique identifier.
- Decision Authority: Classification of incident type and severity.
- Escalation Path: Not applicable in this demonstration scope.

**Knowledge & Runbook Specialist**
- Responsibilities: Searches the internal knowledge base using the incident description, category, and severity; identifies the root cause, recommended resolution steps, and the specific remediation action to be taken.
- Decision Authority: Determination of root cause and resolution approach.
- Escalation Path: Not applicable in this demonstration scope.

**Remediation Engineer**
- Responsibilities: Executes the recommended remediation action; confirms the outcome.
- Decision Authority: Confirms remediation was carried out successfully.
- Escalation Path: Not applicable in this demonstration scope.

**Summary Specialist**
- Responsibilities: Compiles all outputs from previous steps into a plain-language resolution report covering ticket ID, ticket URL, category, severity, action taken, and confirmation status.
- Decision Authority: Format and presentation of the final resolution summary.
- Escalation Path: Not applicable in this demonstration scope.

---

### 4.3 Frequency and Timing

- **Trigger**: A user submits a free-text description of an IT incident.
- **Frequency**: On demand — whenever an incident is submitted.
- **Duration**: Not explicitly defined in source specification.
- **Business Hours**: Not explicitly defined in source specification.
- **Urgency**: Determined by the severity assigned during classification (Critical / High / Medium / Low).

---

## 5. Data Requirements

### 5.1 Input Data

**Incident Description**
- **Description**: A free-text narrative written by the person experiencing the IT problem, describing the symptoms, the affected system, and the impact on operations.
- **Source**: User submitting the incident (direct input).
- **Format**: Unstructured plain text.
- **Required**: Yes — the entire procedure depends on this input.
- **Validation Rules**: Must be a non-empty text description. No structural format is required.
- **Example**: *"VPN connection failed for multiple users. Network. Remote operations team is blocked."*

---

### 5.2 Data Used During the Procedure

**Knowledge Base — Incident Runbooks**
- **Description**: A pre-loaded collection of resolution guidance documents covering known incident types — specifically Network VPN outage, SCADA application unavailability, and billing access issues.
- **Purpose**: Enables the Runbook Specialist to identify the root cause and the correct remediation action without manual research.
- **Source**: Pre-loaded internal documentation provided as text files.
- **Access Frequency**: Queried once per incident, by the Runbook Specialist step only.
- **Update Frequency**: Updated when new incident types or resolution procedures are added.

---

### 5.3 Output Data

**Support Ticket Record**
- **Description**: A structured record of the incident, created at the time of classification.
- **Purpose**: Provides a unique reference for tracking and audit.
- **Destination**: Returned as part of the final resolution summary.
- **Format**: Ticket ID (unique identifier in format `TKT-<hex>`), Ticket URL, plus the incident details captured during classification.
- **Retention**: Not explicitly defined in source specification (mock data only in demonstration scope).

**Classification Record**
- **Description**: The incident's assigned category, severity, affected system, and user impact, determined from the free-text description.
- **Purpose**: Drives the runbook lookup and remediation steps; included in the final summary.
- **Destination**: Passed sequentially to the Runbook Specialist, Remediation Engineer, and Summary Specialist.
- **Format**: Structured fields — `category`, `severity`, `affected_system`, `user_impact`.

**Runbook Findings**
- **Description**: The identified root cause, list of resolution steps, and the specific remediation action recommended for this incident.
- **Purpose**: Instructs the Remediation Engineer on what action to take.
- **Destination**: Passed to the Remediation Engineer.
- **Format**: Structured fields — `root_cause`, `resolution_steps` (list), `remediation_action`.

**Remediation Confirmation**
- **Description**: A confirmation that the remediation action was carried out and the outcome.
- **Purpose**: Provides evidence that the fix was applied; feeds into the final resolution summary.
- **Destination**: Passed to the Summary Specialist.
- **Format**: Structured confirmation text.

**Resolution Summary**
- **Description**: A complete plain-language resolution report presented to the user at the end of the procedure.
- **Purpose**: Gives the user a full record of what happened — what the problem was, how it was classified, what was done, and the final status.
- **Destination**: Returned to the user via the Team Lead.
- **Format**: Plain language narrative covering Ticket ID, Ticket URL, Category, Severity, Action Taken, and Status.

---

## 6. Business Procedure Steps

**Step 1: Receive Incident**
- **What Happens**: The Team Lead receives the user's free-text incident description and initiates the triage process.
- **Who Does It**: Team Lead (automated coordinator)
- **Why**: Provides a single entry point for all incidents, ensuring every submission is handled consistently.
- **Inputs**: Incident description (free text from user)
- **Outputs**: Incident handed off to the triage sequence
- **Success Criteria**: The incident description is received and the automated triage sequence begins.

---

**Step 2: Classify Incident and Create Ticket**
- **What Happens**: The First Responder reads the incident description and determines the incident category (Network, Application, Access, or Infrastructure) and severity (Critical, High, Medium, or Low). It also identifies the affected system and the user impact. A support ticket is immediately created, generating a unique ticket identifier and URL.
- **Who Does It**: First Responder (automated)
- **Why**: Establishes a formal record of the incident and provides the structured classification data needed by subsequent steps.
- **Inputs**: Incident description
- **Outputs**: Category, Severity, Affected System, User Impact, Ticket ID, Ticket URL
- **Success Criteria**: An incident category and severity are assigned; a ticket ID and URL are generated.

---

**Step 3: Look Up Root Cause and Resolution**
- **What Happens**: The Runbook Specialist searches the internal knowledge base using the incident description, category, and severity to find the root cause, the recommended resolution steps, and the specific remediation action that should be applied.
- **Who Does It**: Runbook Specialist (automated)
- **Why**: Identifies the correct fix from documented knowledge, replacing the manual process of searching scattered runbooks.
- **Inputs**: Incident Description, Category, Severity
- **Outputs**: Root Cause, Resolution Steps (list), Remediation Action
- **Success Criteria**: A root cause is identified, resolution steps are retrieved, and a remediation action is specified.

---

**Step 4: Execute Remediation**
- **What Happens**: The Remediation Engineer carries out the recommended remediation action and records the outcome.
- **Who Does It**: Remediation Engineer (automated)
- **Why**: Applies the fix without requiring a human engineer to intervene for known, scripted resolutions.
- **Inputs**: Remediation Action (from Step 3)
- **Outputs**: Confirmation of action taken and outcome
- **Success Criteria**: The remediation action is executed and a confirmation is returned.

---

**Step 5: Compile and Deliver Resolution Summary**
- **What Happens**: The Summary Specialist takes all outputs from the previous steps and produces a single, plain-language resolution report. This is returned to the user via the Team Lead.
- **Who Does It**: Summary Specialist (automated), then Team Lead (delivers to user)
- **Why**: Gives the user a complete, understandable record of the incident and its resolution — including an explanation of why it was classified the way it was and what action was taken.
- **Inputs**: Ticket ID, Ticket URL, Category, Severity, Remediation Action, Confirmation
- **Outputs**: Final plain-language resolution summary
- **Success Criteria**: The user receives a complete summary including Ticket ID, Category, Severity, Action Taken, and Status. The summary explains the classification and the action in plain language.

---

## 7. Decision Points

This procedure contains **no branching decisions**. The triage steps are fixed and sequential — classify, ticket, look up, remediate, summarise — and each step feeds structured data directly into the next. There is no conditional logic or LLM-driven routing between steps. All five steps always execute in the same order for every incident.

---

## 8. Business Rules

**Rule 1: Sequential Execution — No Steps May Be Skipped or Re-ordered**
- **Rule Statement**: The five triage steps must always execute in strict order: classify → ticket → look up → remediate → summarise. No step may be skipped, and the order may not change.
- **Business Rationale**: Each step depends on the outputs of the previous one. Runbook lookup requires the classification; remediation requires the runbook findings; the summary requires all prior outputs.
- **Applies To**: Every incident submission.
- **Enforced By**: The coordinating workflow that owns the end-to-end sequence.
- **Exceptions**: None defined in source specification.

**Rule 2: Each Specialist Owns Only Its Designated Step**
- **Rule Statement**: Each specialist role handles only its defined responsibility. No single specialist absorbs the full process.
- **Business Rationale**: Preserves the accountability and traceability of the current human role model — each step has a clear owner, making the process auditable and explainable.
- **Applies To**: All five specialist roles.
- **Enforced By**: Architecture of the solution — each specialist is a separate component with defined inputs and outputs.
- **Exceptions**: None defined in source specification.

**Rule 3: Classification Is Based Solely on the Free-Text Description**
- **Rule Statement**: The incident category and severity must be determined from the user's free-text description alone — no additional structured input is required from the user.
- **Business Rationale**: Removes the burden of pre-classification from the user; the system handles interpretation.
- **Applies To**: Step 2 (Classify Incident and Create Ticket).
- **Enforced By**: First Responder (automated classification).
- **Exceptions**: None defined in source specification.

**Rule 4: Every Incident Must Produce a Structured Resolution Summary**
- **Rule Statement**: Every incident submission must conclude with a resolution summary containing: Ticket ID, Category, Severity, Action Taken, and Status.
- **Business Rationale**: Ensures consistent, complete records for every incident regardless of type.
- **Applies To**: All incident submissions.
- **Enforced By**: Summary Specialist (Step 5).
- **Exceptions**: None defined in source specification.

**Rule 5: The Resolution Summary Must Include a Plain-Language Explanation**
- **Rule Statement**: The resolution summary must explain, in plain language, why the incident was classified as it was and what action was taken.
- **Business Rationale**: Maintains the explainability and transparency of the current human-driven model, ensuring users and stakeholders can understand and trust the automated outcome.
- **Applies To**: Step 5 (Resolution Summary).
- **Enforced By**: Summary Specialist.
- **Exceptions**: None defined in source specification.

---

## 9. Exception Handling

**Exception 1: Incident Type Not Covered by Knowledge Base**
- **What Goes Wrong**: The Runbook Specialist queries the knowledge base but cannot find resolution guidance for the submitted incident (incident falls outside the three demonstration scenarios).
- **How It's Detected**: The knowledge base search returns no matching runbook entry.
- **Business Impact**: The procedure cannot complete; no remediation action is available.
- **Response Procedure**: Not explicitly defined in source specification (out of scope for demonstration).
- **Responsible Party**: Not explicitly defined in source specification.
- **Prevention**: Pre-load the knowledge base with guidance for all expected incident types before go-live.
- **Escalation**: Not explicitly defined in source specification (escalation paths are out of scope for this demonstration).

**Exception 2: Remediation Action Cannot Be Executed**
- **What Goes Wrong**: The Remediation Engineer is unable to execute the recommended action.
- **How It's Detected**: The remediation step returns a failure or no confirmation.
- **Business Impact**: The incident remains unresolved; no confirmation is available for the summary.
- **Response Procedure**: Not explicitly defined in source specification (out of scope for demonstration).
- **Responsible Party**: Not explicitly defined in source specification.
- **Escalation**: Not explicitly defined in source specification.

---

## 10. Integration Points

**Integration 1: Internal Knowledge Base (Incident Runbooks)**
- **Purpose**: Provides resolution guidance — root cause, resolution steps, and remediation action — for known incident types.
- **What We Send**: Incident description, category, and severity.
- **What We Receive**: Root cause, resolution steps, and the recommended remediation action.
- **Timing**: Queried during Step 3 (Runbook Specialist).
- **Dependency**: If the knowledge base is unavailable or does not contain the relevant runbook, the procedure cannot proceed past Step 3.
- **Business Owner**: IT Operations (Knowledge & Runbook Specialist role).

**Integration 2: Ticket Creation System (Mock)**
- **Purpose**: Generates a unique support ticket identifier and URL to formally record the incident.
- **What We Send**: Incident details (issue description, affected system, user impact, category, severity).
- **What We Receive**: Ticket ID (format: `TKT-<hex>`) and Ticket URL.
- **Timing**: During Step 2 (First Responder), immediately after classification.
- **Dependency**: If ticket creation fails, no ticket ID is available for the resolution summary.
- **Business Owner**: First Responder. Note: No real ticketing system is connected in this demonstration — responses are mocked.

**Integration 3: Remediation Execution System (Mock)**
- **Purpose**: Carries out the recommended remediation action against the affected system.
- **What We Send**: The remediation action to be performed.
- **What We Receive**: A status and confirmation that the action was executed.
- **Timing**: During Step 4 (Remediation Engineer).
- **Dependency**: If this system is unavailable, no remediation can be confirmed.
- **Business Owner**: Remediation Engineer. Note: No real system calls are made in this demonstration — responses are mocked.

---

## 11. Demonstration Scenarios

The procedure is validated against three representative scenarios:

### Scenario A — Network Outage
- **User Input**: *"VPN connection failed for multiple users. Network. Remote operations team is blocked."*
- **Expected Classification**: Category: Network, Severity: High
- **Expected Remediation Action**: VPN gateway service restarted
- **Expected Resolution Summary**: Ticket created, Category: Network, Severity: High, Action: VPN gateway restarted, Status: Auto-resolved

### Scenario B — Application Unavailability
- **User Input**: *"SCADA dashboard not loading. SCADA. Control room cannot monitor grid."*
- **Expected Classification**: Category: Application, Severity: Critical
- **Expected Remediation Action**: SCADA web service restarted
- **Expected Resolution Summary**: Ticket created, Category: Application, Severity: Critical, Action: SCADA service restarted, Status: Auto-resolved

### Scenario C — Access Issue
- **User Input**: *"User cannot access billing system. Billing. Unable to process payments."*
- **Expected Classification**: Category: Access, Severity: High
- **Expected Remediation Action**: User account unlocked
- **Expected Resolution Summary**: Ticket created, Category: Access, Severity: High, Action: Access reset, Status: Auto-resolved

---

## 12. Notes and Observations

### 12.1 Process Characteristics
- **Process Complexity**: Moderate — five distinct specialist roles with structured data handoffs, but no branching logic.
- **Automation Level**: Fully automated for known incident types within the defined scope.
- **Integration Requirements**: Knowledge base (pre-loaded text files), mock ticket creation, mock remediation execution.
- **Data Volume**: Not explicitly defined in source specification (demonstration scope only).

### 12.2 Limitations and Constraints
- This procedure is a proof of concept. All system responses (ticket creation, remediation) are mocked — no production systems are connected or affected.
- The knowledge base covers only three incident types (Network VPN, SCADA application, billing access). Incidents outside these types cannot be handled in the current scope.
- Escalation paths, human-in-the-loop approvals, and audit logging are explicitly out of scope for this demonstration.
- The procedure handles incidents in a fully sequential, deterministic way — there is no adaptive routing or LLM-driven decision-making between steps.

### 12.3 Assumptions (from Source)
- Knowledge base content is pre-loaded with resolution data for the three demonstration scenarios.
- Remediation actions return a fixed confirmation — no real system calls are made.
- Ticket creation generates a mock ticket ID and URL — no real ticketing system is connected.
- All three demonstration scenarios represent the full test coverage for this review.
