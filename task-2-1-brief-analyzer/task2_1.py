from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import google.generativeai as genai
import json
import os
import fitz  # PyMuPDF
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

app = FastAPI()

class BriefRequest(BaseModel):
    brief_text: str

def analyze(text: str):
    prompt = f"""
    You are an advertising strategist.
    Analyze this campaign brief and return ONLY valid JSON:

    {text}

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
    text_clean = response.text.strip().replace("```json", "").replace("```", "").strip()
    return json.loads(text_clean)

# Plain text endpoint
@app.post("/analyze-brief")
def analyze_brief(request: BriefRequest):
    return analyze(request.brief_text)


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return analyze(text)