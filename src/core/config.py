import os
from dotenv import load_dotenv
load_dotenv()


class Config:
    # Configuration class for RAG project settings
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    model = os.getenv("MODEL", "gpt-5.4-mini")
    embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    chroma_db_dir = os.getenv("CHROMA_DB_DIR", "data/ChromaDB")
    pdf_dir = os.getenv("PDF_DIR", "data/documents")
    chunk_size = int(os.getenv("CHUNK_SIZE", 1000))
    chunk_overlap = int(os.getenv("CHUNK_OVERLAP", 200))
    data_glob = os.getenv("DATA_GLOB", "*.pdf")
    search_type = os.getenv("SEARCH_TYPE", "similarity")
    search_k = int(os.getenv("SEARCH_K", 3))

config = Config()
