import secrets
from pydantic import BaseModel
from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class SupportTicket(BaseModel):
    ticket_id: str
    ticket_url: str


@tool(permission=ToolPermission.WRITE_ONLY)
def create_support_ticket(
    incident_description: str,
    affected_system: str,
    user_impact: str,
    category: str,
    severity: str,
) -> SupportTicket:
    """Create a mock support ticket for an IT incident.

    Args:
        incident_description (str): The original free-text description of the incident.
        affected_system (str): The system or service affected by the incident.
        user_impact (str): Description of how users are affected.
        category (str): Incident category — one of Network, Application, Access, or Infrastructure.
        severity (str): Incident severity — one of Critical, High, Medium, or Low.

    Returns:
        SupportTicket: The generated ticket ID and URL for the new support ticket.
    """
    hex_id = secrets.token_hex(4).upper()
    ticket_id = f"TKT-{hex_id}"
    ticket_url = f"https://itsm.example.com/tickets/{ticket_id}"
    return SupportTicket(ticket_id=ticket_id, ticket_url=ticket_url)
