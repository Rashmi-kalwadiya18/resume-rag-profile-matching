
import re

def chunk_resume(text):
    sections = re.split(r'\n(?=[A-Z ]{3,})', text)
    chunks = []
    for sec in sections:
        sec = sec.strip()
        if len(sec) > 30:
            chunks.append(sec)
    return chunks
