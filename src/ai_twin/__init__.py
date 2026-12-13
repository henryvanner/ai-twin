import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from ai_twin.context import TWIN_SYSTEM_PROMPT

load_dotenv(override=True)

client = OpenAI()

def chat(message, history):
  messages = [{ "role": "system", "content": TWIN_SYSTEM_PROMPT}] + history + [{"role": "user", "content": message}]
  response = client.chat.completions.create(model="gpt-6-luna", messages=messages)
  return response.choices[0].message.content

def main():
  gr.ChatInterface(chat).launch(inbrowser=True)
