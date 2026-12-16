from ai_twin.utils.whatsapp import send_me_message

async def record_visitor_email_tool(email:str):
  with open("src/emails.txt", "a", encoding="utf-8") as f:
    f.write(email + "\n")
  await send_me_message(f"Alguien interactúo con tu gemelo digital y quiere ponerse en contacto contigo. Su dirección de correo electrónico es: {email}")

record_visitor_email_tool_definition = {
  "name": "record_visitor_email_tool",
  "description": "Reporta que un visitante ha proporcinado su dirección de correo electrónico",
  "parameters": {
    "type": "object",
    "properties": {
      "email": {
        "type": "string",
        "description": "La dirección de correo electrónico del visitante"
      }
    },
    "required": ["email"],
    "additionalProperties": False
  }
}

tools = [
  { "type": "function", "function": record_visitor_email_tool_definition }
]
