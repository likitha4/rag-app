import chromadb, re
from pathlib import Path

col= chromadb.PersistentClient(path="./chroma_db").get_or_create_collection("docs")
def chunk_text(text, size=500):
    chunks, current=[], ""
    for para in text.split("\n\n"):
        if current and len(current)+len(para)>size:
            chunks.append(current.strip())
            current=""
        current+=para+"\n\n"
    if current.strip():
        chunks.append(current.strip())
    return chunks 


for f in Path("data").glob("*.txt"):
    text = re.sub(r"\[\d+\]\s*\(https?://[^)]*\)", "", f.read_text())
    chunks=chunk_text(text)
    col.upsert(
        ids=[f"{f.stem}-{i}" for i in range(len(chunks))],
        documents=chunks,
        metadatas=[{"source": f.name}] * len(chunks),
    )
print("indexed", col.count())