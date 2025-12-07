from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import requests
import json

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CHAT_HISTORY = []

OLLAMA_API = "http://localhost:11434/api/chat"
MODEL = "gemma3:270m"

@app.post("/api/chat")
async def chat(request: Request):
    body = await request.json()
    msg = body.get("message", "")
    CHAT_HISTORY.append({"role": "user", "content": msg})

    payload = {
        "model": MODEL,
        "messages": CHAT_HISTORY,
        "stream": False
    }

    resp = requests.post(OLLAMA_API, json=payload)
    if resp.status_code != 200:
        return {"error": resp.text}

    data = resp.json()
    assistant_msg = data.get("message", {}).get("content", "")
    CHAT_HISTORY.append({"role": "assistant", "content": assistant_msg})
    return {"response": assistant_msg}

@app.post("/api/reset")
async def reset():
    CHAT_HISTORY.clear()
    return {"status": "reset"}


from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
