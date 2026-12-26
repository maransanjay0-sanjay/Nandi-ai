import os, time
from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

client = genai.Client()  # GEMINI_API_KEY environment se aati hai
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
app = FastAPI()
hits = []  # sabhi users ki requests (pichhle 60 sec)

class Msg(BaseModel):
    role: Literal["user", "model"]
    text: str = Field(max_length=20000)

class Chat(BaseModel):
    messages: list[Msg] = Field(min_length=1, max_length=20)

@app.post("/chat")
def chat(body: Chat):
    now = time.time()
    hits[:] = [t for t in hits if now - t < 60]
    if len(hits) >= 10:
        raise HTTPException(429, "Thoda ruk ke bhejo")
    hits.append(now)
    try:
        r = client.models.generate_content(
            model=MODEL,
            contents=[{"role": m.role, "parts": [{"text": m.text}]} for m in body.messages],
            config=types.GenerateContentConfig(
                system_instruction="Tumhara naam Nandi AI hai, tum helpful assistant ho. User ki bhasha me saaf jawab do, bina markdown ke."),
        )
    except Exception as e:
        print(e)
        raise HTTPException(502, "AI se jawab nahi aaya")
    return {"reply": r.text or "Iska jawab nahi de sakta."}

app.mount("/", StaticFiles(directory="static", html=True))
