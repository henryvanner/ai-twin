import aiohttp
import json
import os

async def send_message(data):
  headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {os.getenv('WHATSAPP_CLOUD_API_ACCESS_TOKEN')}"
  }

  async with aiohttp.ClientSession() as session:
    url = f"https://graph.facebook.com/{os.getenv('WHATSAPP_CLOUD_API_VERSION')}/{os.getenv('PHONE_NUMBER_ID')}/messages"
    try:
      async with session.post(url, data = data, headers=headers) as response:
        if response.status == 200:
          print("Message sent successfully")
        else:
          print(response.status)
          print(response)
    except aiohttp.ClientConnectorError as e:
      print('Connection Error', str(e))

def create_text_message_payload(recipient: str, text: str):
  return json.dumps({
    "messaging_product": "whatsapp",
    "recipient_type": "individual",
    "to": recipient,
    "type": "text",
    "text": {
        "body": text
    }
  })

async def send_me_message(text: str):
  payload = create_text_message_payload(os.getenv('RECIPIENT_PHONE_NUMBER'), text)
  await send_message(payload)
