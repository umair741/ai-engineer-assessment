# ── Imports ───────────────────────────────────────────────
import os
from dotenv import load_dotenv
import google.generativeai as genai

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate


# ── Load Environment ──────────────────────────────────────
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


# ── Config ────────────────────────────────────────────────
DOCS_FOLDER = "docs"
CHROMA_DB = "chroma_db"

EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"
GEMINI_MODEL_NAME = "gemini-3-flash-preview"


# ── Global Models ─────────────────────────────────────────
EMBEDDINGS = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL_NAME)
GEMINI_MODEL = genai.GenerativeModel(GEMINI_MODEL_NAME)


# ── Step 1: Load PDFs ─────────────────────────────────────
def load_all_pdfs(folder_path: str):
    documents = []

    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            path = os.path.join(folder_path, file)

            loader = PyMuPDFLoader(path)
            docs = loader.load()

            documents.extend(docs)
            print(f"Loaded: {file} ({len(docs)} pages)")

    return documents


# ── Step 2: Chunk Documents ───────────────────────────────
def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)
    print(f"Total chunks created: {len(chunks)}")

    return chunks


# ── Step 3: Create / Load Vector Store ────────────────────
def get_vector_store(chunks=None):
    if os.path.exists(CHROMA_DB):
        print("Loading existing ChromaDB...")
        return Chroma(
            persist_directory=CHROMA_DB,
            embedding_function=EMBEDDINGS
        )

    print("Creating new ChromaDB...")
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=EMBEDDINGS,
        persist_directory=CHROMA_DB
    )

    print(f"Saved DB at: {CHROMA_DB}")
    return vector_store


# ── Prompt Template (Correct Placement) ───────────────────
PROMPT_TEMPLATE = ChatPromptTemplate.from_template("""
You are a helpful assistant that ONLY answers questions based on the provided documents.

DOCUMENTS CONTEXT:
{context}

QUESTION:
{question}

STRICT RULES:
1. Answer ONLY from the context above — do NOT use general knowledge
2. If the answer is not in the context, say exactly:
   "I cannot answer this question as it is not covered in the provided documents."
3. Keep your answer concise and accurate

Answer:
""")


# ── Step 4: Answer Question ───────────────────────────────
def answer_question(question: str, vector_store):
    results = vector_store.similarity_search(question, k=3)

    if not results:
        return {
            "answer": "I cannot find relevant information in the provided documents.",
            "source": "N/A",
            "quote": "N/A"
        }

    # Context prepare karo
    context = "\n\n".join(doc.page_content for doc in results)
    sources = list({doc.metadata.get("source", "Unknown") for doc in results})

    # Prompt build karo
    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question
    )

    # Global model use
    response = GEMINI_MODEL.generate_content(prompt)

    answer = response.text.strip()
    quote = results[0].page_content[:200] + "..."

    return {
        "answer": answer,
        "source": ", ".join(sources),
        "quote": quote
    }


# ── Step 5: CLI Chatbot ───────────────────────────────────
def run_chatbot(vector_store):
    print("\n" + "=" * 50)
    print("RAG Campaign Knowledge Bot")
    print("Type 'exit' to quit")
    print("=" * 50 + "\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        result = answer_question(question, vector_store)

        print(f"\nAnswer : {result['answer']}")
        print(f"Source : {result['source']}")
        print(f"Quote  : {result['quote']}")
        print("-" * 50)


# ── Main ──────────────────────────────────────────────────
def main():
    if not os.path.exists(CHROMA_DB):
        docs = load_all_pdfs(DOCS_FOLDER)
        chunks = chunk_documents(docs)
        db = get_vector_store(chunks)
    else:
        db = get_vector_store()

    print("\nDatabase ready!")
    run_chatbot(db)


if __name__ == "__main__":
    main()