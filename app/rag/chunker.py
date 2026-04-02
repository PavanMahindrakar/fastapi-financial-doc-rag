import re

def chunk_text(text: str, chunk_size=3):
    # Split into sentences
    sentences = re.split(r'(?<=[.!?]) +', text)

    chunks = []
    for i in range(0, len(sentences), chunk_size):
        chunk = " ".join(sentences[i:i+chunk_size])
        if len(chunk) > 100:
            chunks.append(chunk.strip())

    return chunks