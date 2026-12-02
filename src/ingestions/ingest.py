from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from src.core.config import config


# Load PDF documents from the specified directory
loader = DirectoryLoader(config.pdf_dir, config.data_glob, loader_cls=PyPDFLoader, show_progress=True)
documents = loader.load()
print(f"Loaded {len(documents)} PDF pages")

