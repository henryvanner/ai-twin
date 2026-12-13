from dotenv import load_dotenv
from ai_twin.utils.files import read_curriculum, read_resumen, read_fortalezas

load_dotenv(override=True)

curriculum = read_curriculum()
resumen = read_resumen()
fortalezas = read_fortalezas()

def main():
  print(curriculum)
  print(resumen)
  print(fortalezas)
