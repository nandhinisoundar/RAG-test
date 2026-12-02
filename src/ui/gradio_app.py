import gradio as gr
from src.chat.rag import ask_question

def respond(message: str, history: list) -> str:
    answer = ask_question(message)
    return answer

demo = gr.ChatInterface(
    fn=respond,
    title="Trippal Chat Interface",
    description="Ask questions and get answers from AI Assistant."
    examples=[["What is Tour care plus?"], ["What is age limit for travel insurance?"]]
)