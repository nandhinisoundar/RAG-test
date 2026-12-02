from fastapi import FastAPI
import gradio as gr
from src.ui.gradio_app import demo as gradio_demo

from src.api.chat_router import router

app = FastAPI()
app.include_router(router)
app = gr.mount_gradio_app(app, gradio_demo, path="/")