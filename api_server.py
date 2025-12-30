from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import os

from groq import Groq
import certifi
import httpx

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not found in environment variables")

# --------------------------------------------------
# Initialize Groq client
# --------------------------------------------------
client = Groq(
    api_key=GROQ_API_KEY,
    http_client=httpx.Client(verify=certifi.where())
)

# --------------------------------------------------
# FastAPI app
# --------------------------------------------------
app = FastAPI(
    title="Drug Discovery Agent API",
    description="LLM-powered scientific assistant using Groq",
    version="1.0.0"
)

# --------------------------------------------------
# Request schema
# --------------------------------------------------
class QueryRequest(BaseModel):
    query: str

# --------------------------------------------------
# Health check
# --------------------------------------------------
@app.get("/")
def health_check():
    return {"status": "API is running"}

# --------------------------------------------------
# Main endpoint
# --------------------------------------------------
@app.post("/ask")
def ask_agent(request: QueryRequest):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # ✅ SUPPORTED MODEL
            messages=[
                {
                    "role": "system",
                    "content": "You are a scientific drug discovery assistant."
                },
                {
                    "role": "user",
                    "content": request.query
                }
            ],
            temperature=0,
            max_tokens=1024
        )

        return {
            "question": request.query,
            "answer": response.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )