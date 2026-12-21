import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

load_dotenv()


PROXY_API_KEY = os.getenv("PROXY_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL")
LLM_MODEL = os.getenv("LLM_MODEL")

app = FastAPI(title="LLM Proxy")

class ChatRequest(BaseModel):
    prompt: str
    system_prompt: str | None = None

@app.get("/health")
def read_health():
    return {
        "status": "OK"
    }

@app.post("/chat")
def send_question(
    payload: ChatRequest,
    api_key: str | None = Header(default=None),
):
    if not PROXY_API_KEY or api_key != PROXY_API_KEY:
        raise HTTPException(status_code=401, detail="API key inválida")
    
    return {"reply": f"Recebi: {payload.prompt}"}