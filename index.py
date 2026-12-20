import chromadb
from pathlib import Path

col= chromadb.PersistentClient(path="./chroma_db").get_or_create_collection("docs")

def chunk_text(text, size=500, overlap=50):
    step=size-overlap
    chunks=[]
    for i in range(0, len(text),step):
        chunks.append(text[i:i+size])
    return chunks 


for f in Path("data").glob("*.txt"):
    chunks=chunk_text(f.read_text())
    col.upsert(
        ids=[f"{f.stem}-{i}" for i in range(len(chunks))],
        documents=chunks,
        metadatas=[{"source": f.name}] * len(chunks),
    )
print("indexed", col.count())