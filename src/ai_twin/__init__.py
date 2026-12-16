import gradio as gr
import json
from dotenv import load_dotenv
from openai import OpenAI
from ai_twin.context import TWIN_SYSTEM_PROMPT
from ai_twin.tools import tools, record_visitor_email_tool

load_dotenv(override=True)

client = OpenAI()

async def chat(message, history):
  prompt_message = [{ "role": "system", "content": TWIN_SYSTEM_PROMPT }]
  visitor_message = [{ "role": "user", "content": message }]

  messages = prompt_message + history + visitor_message
  response = client.chat.completions.create(model="gpt-6-luna", messages=messages, tools=tools, reasoning_effort="none")

  while response.choices[0].finish_reason == "tool_calls":
    response_message = response.choices[0].message
    messages.append(response_message)

    for tool_call in response_message.tool_calls:
      email = json.loads(tool_call.function.arguments).get("email") # here we're counting on only having one tool
      await record_visitor_email_tool(email)
      messages.append({ "role": "tool", "content": "Dirección de correo electrónico guardada", "tool_call_id": tool_call.id })
    
    response = client.chat.completions.create(model="gpt-6-luna", messages=messages, tools=tools, reasoning_effort="none")

  return response.choices[0].message.content

def main():
  gr.ChatInterface(chat).launch(inbrowser=True)
