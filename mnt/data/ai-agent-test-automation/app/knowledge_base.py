"""Simple RAG-style knowledge base search.

This is not a real vector database. It is a beginner-friendly simulation
of retrieval-augmented generation. The agent searches known support topics
and answers only from approved content.
"""

from typing import Optional

KNOWLEDGE_BASE = {
    "password": "You can reset your password using the password reset portal. If MFA is enabled, you may need to verify your identity first.",
    "mfa": "For MFA issues, verify the user's identity first, then reset or update their authentication methods in Microsoft Entra ID.",
    "vpn": "For VPN issues, check internet connectivity, verify credentials, confirm MFA approval, and review VPN client errors.",
    "printer": "For printer issues, check the printer connection, paper and toner levels, print queue, and reinstall the printer driver if needed.",
    "outlook": "For Outlook issues, check network connectivity, mailbox status, profile configuration, and Microsoft 365 service health.",
}


def search_knowledge_base(message: str) -> Optional[str]:
    """Return a knowledge base answer if the message matches a known topic."""
    normalized_message = message.lower()

    for keyword, answer in KNOWLEDGE_BASE.items():
        if keyword in normalized_message:
            return answer

    return None
