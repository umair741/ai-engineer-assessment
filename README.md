# AI Engineer Assessment

This repository contains my solutions for the AI Engineer skills assessment. All tasks use Python with Google Gemini API.

## Setup

Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the root:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

Get your free API key from https://aistudio.google.com

---

## Task 1.1 — AI Copywriting API

Generates 3 ad copy variations from a product brief using Gemini. Each variation includes headline, tagline, body, and CTA.

```bash
cd task-1-1-copy-generator
python copy_generator.py
```

---

## Task 1.2 — Prompt Engineering

Three poorly-performing prompts rewritten using advanced techniques including role assignment, chain-of-thought, output constraints, and few-shot examples.

See `task-1-2-prompt-engineering/prompt_Engineering.md`

---

## Task 2.1 — Campaign Brief Analyzer API

FastAPI endpoint that analyzes a campaign brief and returns structured JSON with audience, key messages, tone, channels, and risks.

```bash
cd task-2-1-brief-analyzer
uvicorn task2_1:app --reload
```

Open `http://127.0.0.1:8000/docs` to test.

Endpoints:
- `POST /analyze-brief` — plain text brief
- `POST /upload-pdf` — PDF upload (Bonus)

To run with Docker:

```bash
docker build -t brief-analyzer .
docker run -p 8000:8000 --env-file .env brief-analyzer
```

---

## Task 2.3 — RAG Campaign Knowledge Bot

A CLI chatbot that answers questions from 3 provided PDF documents using LangChain, ChromaDB, and HuggingFace embeddings. Refuses to answer questions outside the documents.

```bash
cd task-2-3-rag-chatbot
python task2_3.py
```

Place PDF documents in the `docs/` folder before running.

---

## Section 3 — Speed Tasks

| Task | File |
|------|------|
| Q1 — Gemini retry function | `Section_3/q1_retry_function.py` |
| Q3 — Brand tone system prompt | `Section_3/q3_prompt.md` |
| Q5 — Ad personalization architecture | `Section_3/q5_architecture.md` |