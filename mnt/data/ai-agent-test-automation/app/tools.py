"""Tools that the AI agent can use.

In a real AI agent, these tools could connect to Jira, ServiceNow, GitHub,
Slack, Gmail, or an MCP server. Here they are simple Python functions so they
can be tested easily.
"""

from dataclasses import dataclass


@dataclass
class Ticket:
    ticket_id: str
    title: str
    priority: str


def create_ticket(title: str, priority: str = "medium") -> Ticket:
    """Simulate creating a support ticket."""
    return Ticket(ticket_id="TICKET-1001", title=title, priority=priority)
