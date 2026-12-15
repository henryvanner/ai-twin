from pypdf import PdfReader

# somehow paths have to be written as if the current directory was the root directory (find out why)
def read_resume():
  reader = PdfReader("src/resume.pdf")
  content = ""

  for page in reader.pages:
    text = page.extract_text()
    if text:
      content += text

  return content

def read_summary():
  content = ""

  with open("src/summary.txt", "r", encoding="utf-8") as f:
    content = f.read()
    
  return content

def read_strengths_and_weaknesses():
  content = ""

  with open("src/strengths_and_weaknesses.txt", "r", encoding="utf-8") as f:
    content = f.read()

  return content

def read_challenges():
  content = ""

  with open("src/challenges.txt", "r", encoding="utf-8") as f:
    content = f.read()

  return content
