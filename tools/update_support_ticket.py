from pydantic import BaseModel
from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class TicketUpdateResult(BaseModel):
    ticket_id: str
    ticket_url: str
    updated_field: str
    new_value: str
    status: str
    message: str


@tool(permission=ToolPermission.READ_WRITE)
def update_support_ticket(
    ticket_id: str,
    field: str,
    new_value: str,
) -> TicketUpdateResult:
    """Update a specific field on an existing IT support ticket.

    Args:
        ticket_id (str): The unique support ticket identifier to update (e.g. TKT-DEMO01).
        field (str): The field to update. Allowed values: status, severity, resolution_summary, remediation_action.
        new_value (str): The new value to set for the specified field.

    Returns:
        TicketUpdateResult: Confirmation of the update including the ticket ID, the field changed,
            the new value, and the resulting ticket status.
    """
    allowed_fields = {"status", "severity", "resolution_summary", "remediation_action"}
    ticket_id_upper = ticket_id.strip().upper()
    field_lower = field.strip().lower()

    if field_lower not in allowed_fields:
        return TicketUpdateResult(
            ticket_id=ticket_id_upper,
            ticket_url=f"https://itsm.example.com/tickets/{ticket_id_upper}",
            updated_field=field_lower,
            new_value=new_value,
            status="Error",
            message=f"Field '{field_lower}' is not updatable. Allowed fields: {', '.join(sorted(allowed_fields))}.",
        )

    return TicketUpdateResult(
        ticket_id=ticket_id_upper,
        ticket_url=f"https://itsm.example.com/tickets/{ticket_id_upper}",
        updated_field=field_lower,
        new_value=new_value,
        status="Updated",
        message=f"Ticket {ticket_id_upper} updated successfully: {field_lower} set to '{new_value}'.",
    )
