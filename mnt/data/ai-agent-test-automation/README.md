# AI Agent Test Automation Project

A beginner-friendly QA/Test Automation pet project that demonstrates how to test an AI-agent-style application.

This project includes:

- A simple AI support agent
- Instructions/system prompt behavior
- Tool/function calling simulation
- RAG-style knowledge base search
- Automated tests with Pytest
- API tests with FastAPI TestClient
- Example edge cases for AI applications

## Project Goal

The goal of this project is to practice testing an AI-powered application, similar to what a Junior Test Automation Engineer may be asked to understand.

The AI agent behaves like a technical support assistant. It can:

- Answer questions using a small internal knowledge base
- Follow instructions
- Refuse unsafe or unsupported requests
- Use tools such as ticket creation
- Return fallback responses when it does not know the answer

## Tech Stack

- Python
- FastAPI
- Pytest
- Pydantic
- HTTP API testing

## Project Structure

```text
ai-agent-test-automation/
├── app/
│   ├── main.py
│   ├── agent.py
│   ├── knowledge_base.py
│   └── tools.py
├── tests/
│   ├── test_agent.py
│   └── test_api.py
├── docs/
│   └── test_plan.md
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-agent-test-automation.git
cd ai-agent-test-automation
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the app

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

### 6. Run tests

```bash
pytest -v
```

## Example API Request

Endpoint:

```text
POST /chat
```

Request body:

```json
{
  "message": "I forgot my password"
}
```

Example response:

```json
{
  "answer": "You can reset your password using the password reset portal. If MFA is enabled, you may need to verify your identity first.",
  "source": "knowledge_base",
  "tool_used": null
}
```

## What This Project Demonstrates

This project demonstrates the ability to:

- Test AI-agent behavior
- Validate API responses
- Write automated tests with Pytest
- Test positive and negative scenarios
- Understand instructions, tools, RAG, and hallucination risks
- Create a QA-focused GitHub portfolio project

## Future Improvements

Possible future upgrades:

- Add real OpenAI API integration
- Add MCP server/client example
- Add UI with Streamlit
- Add GitHub Actions CI pipeline
- Add test coverage report
- Add more security and prompt-injection test cases
