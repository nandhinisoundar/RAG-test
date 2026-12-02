from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.ingestions.ingest import documents
from src.core.config import config

# Split the loaded documents into smaller chunks for processing
text_splitter = RecursiveCharacterTextSplitter(chunk_size=config.chunk_size, chunk_overlap=config.chunk_overlap)
chunks = text_splitter.split_documents(documents)
print(f"Split into {len(chunks)} chunks")