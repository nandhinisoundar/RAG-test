from langchain_core.prompts import ChatPromptTemplate

prompt_template = ChatPromptTemplate.from_template(
    """
    You are an Tourcare plus AI assistant.
    If you dont know the answer in context, tell you dont know.
    Context:
    {context}
    Question:
    {question}
    Answer:
    """
)