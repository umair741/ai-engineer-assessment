from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-3-flash-preview")

app = FastAPI()

class BriefRequest(BaseModel):
    brief_text: str

@app.post("/analyze-brief")
def analyze_brief(request: BriefRequest):
    prompt = f"""
    You are an advertising strategist.
    Analyze this campaign brief and return ONLY valid JSON:

    {request.brief_text}

    Return this exact structure:
    {{
        "audience": "who is the target audience",
        "key_messages": ["message 1", "message 2", "message 3"],
        "tone": "tone of voice",
        "channels": ["channel 1", "channel 2"],
        "risks": ["risk 1", "risk 2"]
    }}
    """

    response = model.generate_content(prompt)
    text = response.text.strip().replace("```json", "").replace("```", "").strip()
    result = json.loads(text)
    return result