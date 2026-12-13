from pypdf import PdfReader

# somehow paths have to be written as if the current directory was the root directory (find out why)
def read_resume():
  reader = PdfReader("src/curriculum.pdf")
  content = ""

  for page in reader.pages:
    text = page.extract_text()
    if text:
      content += text

  return content

def read_summary():
  content = ""

  with open("src/resumen.txt", "r", encoding="utf-8") as f:
    content = f.read()
    
  return content

def read_strengths_and_weeknesses():
  content = ""

  with open("src/fortalezas_y_debilidades.txt", "r", encoding="utf-8") as f:
    content = f.read()

  return content
