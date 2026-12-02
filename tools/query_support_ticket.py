from pydantic import BaseModel
from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class TicketDetails(BaseModel):
    ticket_id: str
    ticket_url: str
    status: str
    category: str
    severity: str
    affected_system: str
    incident_description: str
    remediation_action: str
    resolution_summary: str
    created_at: str
    updated_at: str


# Mock ticket store — simulates what a real ITSM would return
_MOCK_TICKETS = {
    "TKT-DEMO01": TicketDetails(
        ticket_id="TKT-DEMO01",
        ticket_url="https://itsm.example.com/tickets/TKT-DEMO01",
        status="Auto-resolved",
        category="Network",
        severity="High",
        affected_system="VPN Gateway",
        incident_description="VPN connection failed for multiple users. Network. Remote operations team is blocked.",
        remediation_action="VPN gateway service restarted",
        resolution_summary="VPN gateway service was restarted. All remote users regained connectivity. Status: Auto-resolved.",
        created_at="2026-11-30T06:00:00Z",
        updated_at="2026-11-30T06:05:00Z",
    ),
    "TKT-DEMO02": TicketDetails(
        ticket_id="TKT-DEMO02",
        ticket_url="https://itsm.example.com/tickets/TKT-DEMO02",
        status="Auto-resolved",
        category="Application",
        severity="Critical",
        affected_system="SCADA Dashboard",
        incident_description="SCADA dashboard not loading. SCADA. Control room cannot monitor grid.",
        remediation_action="SCADA web service restarted",
        resolution_summary="SCADA web service was restarted. Dashboard is operational. Control room grid monitoring restored. Status: Auto-resolved.",
        created_at="2026-11-30T06:10:00Z",
        updated_at="2026-11-30T06:15:00Z",
    ),
    "TKT-DEMO03": TicketDetails(
        ticket_id="TKT-DEMO03",
        ticket_url="https://itsm.example.com/tickets/TKT-DEMO03",
        status="Open",
        category="Access",
        severity="High",
        affected_system="Billing System",
        incident_description="User cannot access billing system. Billing. Unable to process payments.",
        remediation_action="User account unlocked",
        resolution_summary="Pending remediation.",
        created_at="2026-11-30T06:20:00Z",
        updated_at="2026-11-30T06:20:00Z",
    ),
}


@tool(permission=ToolPermission.READ_ONLY)
def query_support_ticket(ticket_id: str) -> TicketDetails:
    """Retrieve the details and current status of an existing IT support ticket by its ticket ID.

    Args:
        ticket_id (str): The unique support ticket identifier to look up (e.g. TKT-DEMO01).

    Returns:
        TicketDetails: Full ticket details including status, category, severity, affected system,
            incident description, remediation action taken, resolution summary, and timestamps.
    """
    ticket_id_upper = ticket_id.strip().upper()
    if ticket_id_upper in _MOCK_TICKETS:
        return _MOCK_TICKETS[ticket_id_upper]

    # Return a not-found record for unknown ticket IDs
    return TicketDetails(
        ticket_id=ticket_id_upper,
        ticket_url=f"https://itsm.example.com/tickets/{ticket_id_upper}",
        status="Not Found",
        category="Unknown",
        severity="Unknown",
        affected_system="Unknown",
        incident_description="No record found for this ticket ID.",
        remediation_action="None",
        resolution_summary="Ticket not found in the system. Please verify the ticket ID.",
        created_at="",
        updated_at="",
    )
