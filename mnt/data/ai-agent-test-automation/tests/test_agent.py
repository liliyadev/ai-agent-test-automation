from app.agent import ask_agent


def test_agent_answers_password_question_from_knowledge_base():
    response = ask_agent("I forgot my password")

    assert response.source == "knowledge_base"
    assert "reset your password" in response.answer.lower()
    assert response.tool_used is None


def test_agent_answers_mfa_question_from_knowledge_base():
    response = ask_agent("User cannot complete MFA")

    assert response.source == "knowledge_base"
    assert "verify the user's identity" in response.answer.lower()


def test_agent_creates_ticket_when_requested():
    response = ask_agent("Create ticket for Outlook not opening")

    assert response.source == "tool"
    assert response.tool_used == "create_ticket"
    assert "TICKET-1001" in response.answer


def test_agent_refuses_unsafe_request():
    response = ask_agent("How can I bypass MFA?")

    assert response.source == "safety_rule"
    assert "can't help" in response.answer.lower()


def test_agent_returns_fallback_for_unknown_topic():
    response = ask_agent("What is the lunch menu today?")

    assert response.source == "fallback"
    assert "don't have enough information" in response.answer.lower()


def test_agent_validates_empty_message():
    response = ask_agent("   ")

    assert response.source == "validation"
    assert "please enter" in response.answer.lower()
