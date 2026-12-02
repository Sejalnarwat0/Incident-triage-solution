from pydantic import BaseModel
from typing import List
from ibm_watsonx_orchestrate.flow_builder.flows import Flow, flow, START, END


# ── Input schema ──────────────────────────────────────────────────────────────

class TriageInput(BaseModel):
    incident_description: str


# ── Output schemas per agent step ─────────────────────────────────────────────

class FirstResponderOutput(BaseModel):
    category: str
    severity: str
    affected_system: str
    user_impact: str
    ticket_id: str
    ticket_url: str


class RunbookSpecialistOutput(BaseModel):
    root_cause: str
    resolution_steps: List[str]
    remediation_action: str


class RemediationEngineerOutput(BaseModel):
    status: str
    confirmation: str


# ── Flow ──────────────────────────────────────────────────────────────────────

@flow(
    name="incident_triage_orchestration",
    display_name="Incident Triage Orchestration",
    description="End-to-end automated IT incident triage. Calls each specialist agent in strict sequence: classify and ticket, runbook lookup, remediation, and resolution summary.",
    input_schema=TriageInput,
    suppress_agent_summarization=True,
)
def build_incident_triage_orchestration(aflow: Flow) -> Flow:

    # Step 1 — First Responder: classify incident and create ticket
    first_responder_step = aflow.agent(
        name="first_responder_step",
        agent="first_responder",
        description="Classify the incident and create a support ticket",
        message="Classify this incident and create a support ticket. Return category, severity, affected_system, user_impact, ticket_id, and ticket_url as structured JSON.",
        output_schema=FirstResponderOutput,
    )
    first_responder_step.map_input("incident_description", "flow.input.incident_description")

    # Step 2 — Runbook Specialist: search KB for root cause and remediation
    runbook_specialist_step = aflow.agent(
        name="runbook_specialist_step",
        agent="runbook_specialist",
        description="Search the knowledge base and identify root cause, resolution steps, and remediation action",
        message="Search the incident runbooks and return root_cause, resolution_steps, and remediation_action as structured JSON.",
        output_schema=RunbookSpecialistOutput,
    )
    runbook_specialist_step.map_input("incident_description", "flow.input.incident_description")
    runbook_specialist_step.map_input("category", "flow.first_responder_step.output.category")
    runbook_specialist_step.map_input("severity", "flow.first_responder_step.output.severity")

    # Step 3 — Remediation Engineer: execute the remediation action
    remediation_engineer_step = aflow.agent(
        name="remediation_engineer_step",
        agent="remediation_engineer",
        description="Execute the remediation action and confirm the outcome",
        message="Execute the remediation action and return status and confirmation as structured JSON.",
        output_schema=RemediationEngineerOutput,
    )
    remediation_engineer_step.map_input("remediation_action", "flow.runbook_specialist_step.output.remediation_action")

    # Step 4 — Summary Specialist: compile plain-language resolution report
    summary_specialist_step = aflow.agent(
        name="summary_specialist_step",
        agent="summary_specialist",
        description="Compile all triage outputs into a plain-language resolution summary",
        message="Compile the full resolution summary from the triage outputs provided.",
    )
    summary_specialist_step.map_input("ticket_id", "flow.first_responder_step.output.ticket_id")
    summary_specialist_step.map_input("ticket_url", "flow.first_responder_step.output.ticket_url")
    summary_specialist_step.map_input("category", "flow.first_responder_step.output.category")
    summary_specialist_step.map_input("severity", "flow.first_responder_step.output.severity")
    summary_specialist_step.map_input("affected_system", "flow.first_responder_step.output.affected_system")
    summary_specialist_step.map_input("root_cause", "flow.runbook_specialist_step.output.root_cause")
    summary_specialist_step.map_input("remediation_action", "flow.runbook_specialist_step.output.remediation_action")
    summary_specialist_step.map_input("confirmation", "flow.remediation_engineer_step.output.confirmation")

    aflow.sequence(
        START,
        first_responder_step,
        runbook_specialist_step,
        remediation_engineer_step,
        summary_specialist_step,
        END,
    )
    return aflow
