  #create embeddings for each chunk
from langchain_openai import OpenAIEmbeddings
from src.core.config import config


embeddings = OpenAIEmbeddings(
    model=config.embedding_model,
    api_key=config.OPENAI_API_KEY       
)
print(embeddings.embed_query("Test query"))
print("Embeddings created successfully")