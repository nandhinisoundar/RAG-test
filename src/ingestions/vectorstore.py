from langchain_chroma import Chroma
from src.ingestions.splitter import chunks
from src.ingestions.embedding import embeddings
from src.core.config import config


#store the embeddings in chromadb
vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=config.chroma_db_dir
)
print (vector_store)
print("Embeddings stored in ChromaDB successfully")