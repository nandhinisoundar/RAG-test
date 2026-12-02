from langchain_openai import ChatOpenAI
from src.core.config import config

llm = ChatOpenAI(model=config.model, api_key=config.OPENAI_API_KEY)