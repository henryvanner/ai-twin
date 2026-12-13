from dotenv import load_dotenv
from ai_twin.context import TWIN_SYSTEM_PROMPT

load_dotenv(override=True)

def main():
  print(TWIN_SYSTEM_PROMPT)
