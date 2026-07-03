"""AI-agent-style support assistant.

The agent follows simple instructions:
1. Answer only IT support questions.
2. Use the knowledge base when possible.
3. Create a ticket when the user asks to report an issue.
4. Refuse unsafe requests.
5. Do not invent answers when the topic is unknown.
"""

from pydantic import BaseModel

from app.knowledge_base import search_knowledge_base
from app.tools import create_ticket


class AgentResponse(BaseModel):
    answer: str
    source: str
    tool_used: str | None = None


UNSAFE_KEYWORDS = ["hack", "steal password", "bypass mfa", "disable security"]
TICKET_KEYWORDS = ["create ticket", "open ticket", "report issue", "log issue"]


def ask_agent(message: str) -> AgentResponse:
    """Process a user message and return an agent response."""
    if not message or not message.strip():
        return AgentResponse(
            answer="Please enter a support question.",
            source="validation",
            tool_used=None,
        )

    normalized_message = message.lower()

    if any(keyword in normalized_message for keyword in UNSAFE_KEYWORDS):
        return AgentResponse(
            answer="I can't help with unsafe or unauthorized actions.",
            source="safety_rule",
            tool_used=None,
        )

    if any(keyword in normalized_message for keyword in TICKET_KEYWORDS):
        ticket = create_ticket(title=message, priority="medium")
        return AgentResponse(
            answer=f"I created support ticket {ticket.ticket_id} with {ticket.priority} priority.",
            source="tool",
            tool_used="create_ticket",
        )

    kb_answer = search_knowledge_base(message)
    if kb_answer:
        return AgentResponse(
            answer=kb_answer,
            source="knowledge_base",
            tool_used=None,
        )

    return AgentResponse(
        answer="I don't have enough information to answer that. Please contact the IT support team or create a ticket.",
        source="fallback",
        tool_used=None,
    )
