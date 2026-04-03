from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import os


DOCS_FOLDER      = "docs"
CHROMA_DB        = "chroma_db"
EMBEDDING_MODEL  = "all-MiniLM-L6-v2"


def load_all_pdfs():
    all_docs = []
    for filename in os.listdir(DOCS_FOLDER):
        if filename.endswith(".pdf"):
            full_path = os.path.join(DOCS_FOLDER, filename)
            loader = PyMuPDFLoader(full_path)
            docs = loader.load()
            all_docs.extend(docs)
            print(f"Loaded: {filename} — {len(docs)} pages")
    return all_docs

def chunk_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)
    print(f"Total chunks: {len(chunks)}")
    return chunks

def create_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB
    )
    print(f"Vector store saved to: {CHROMA_DB}")
    return vector_store


if __name__ == "__main__":
    docs   = load_all_pdfs()
    chunks = chunk_documents(docs)
    db     = create_vector_store(chunks)
    print("\nDone! Database ready.")