from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

from src.core.config import config


def get_relevant_docs(question: str) -> list[Document]:
    if not Path(config.chroma_db_dir).is_dir():
        raise FileNotFoundError(f"Chroma database directory not found: {config.chroma_db_dir}")

    embeddings = OpenAIEmbeddings(
        model=config.embedding_model,
        api_key=config.OPENAI_API_KEY,
    )
    vector_store = Chroma(
        persist_directory=config.chroma_db_dir,
        embedding_function=embeddings,
        create_collection_if_not_exists=False,
    )
    retriever = vector_store.as_retriever(
        search_type=config.search_type,
        search_kwargs={"k": config.search_k},
    )
    return retriever.invoke(question)


def main() -> None:
    from src.ingestions.vectorstore import vector_store
    from src.llms.openai import llm
    from src.prompts.main_prompt import prompt_template

    user_question = input("Enter your question: ")
    retriever = vector_store.as_retriever(
        search_type=config.search_type,
        search_kwargs={"k": config.search_k},
    )
    relevant_docs = retriever.invoke(user_question)
    context = "\n\n".join(document.page_content for document in relevant_docs)
    formatted_prompt = prompt_template.format(context=context, question=user_question)
    response = llm.invoke(formatted_prompt)
    print("Response:", response.content)


if __name__ == "__main__":
    main()
