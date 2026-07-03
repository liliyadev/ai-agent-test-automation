"""FastAPI app for the AI Agent Test Automation project."""

from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import AgentResponse, ask_agent

app = FastAPI(title="AI Agent Test Automation Project")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok", "message": "AI Agent API is running"}


@app.post("/chat", response_model=AgentResponse)
def chat(request: ChatRequest) -> AgentResponse:
    return ask_agent(request.message)
