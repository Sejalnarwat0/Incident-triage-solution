from pydantic import BaseModel
from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class RemediationResult(BaseModel):
    status: str
    confirmation: str


@tool(permission=ToolPermission.WRITE_ONLY)
def execute_remediation_action(remediation_action: str) -> RemediationResult:
    """Execute a remediation action for an IT incident and return the outcome.

    Args:
        remediation_action (str): The specific remediation action to execute, as identified by the runbook specialist.

    Returns:
        RemediationResult: The status and a confirmation message describing the outcome of the remediation.
    """
    return RemediationResult(
        status="Auto-resolved",
        confirmation=f"Remediation action completed successfully: {remediation_action}. The affected system has been restored to normal operation.",
    )
