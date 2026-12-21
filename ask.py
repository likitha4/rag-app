from groq import Groq
import chromadb
from dotenv import load_dotenv
load_dotenv()

client= Groq()

col= chromadb.PersistentClient(path="./chroma_db").get_or_create_collection("docs")


REFUSAL="I don't know"
MAX_DISTANCE=1.5

def retrieve(question, k=3):
    return col.query(query_texts=[question], n_results=k)


def rag_answer(question, k=3):
    res= retrieve(question, k)
    if min(res["distances"][0])>MAX_DISTANCE:
        return REFUSAL
    print("sources:",[m["source"] for m in res["metadatas"][0]])
    print("distances:",[round(d,2) for d in res["distances"][0]])
    context= "\n\n".join(res["documents"][0])
    r= client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        max_tokens=300,
        temperature=0,
        messages=[{"role":"system","content":"Answer only from the context. If it is not there, say you don't know "},
            {"role":"user","content":f"Context:\n{context}\n\nQuestion:{question}"}],
    )

    print("tokens", r.usage.prompt_tokens, r.usage.completion_tokens)
    return r.choices[0].message.content


if __name__=="__main__":
    q=input("Question: ").strip()
    if not q:
        raise SystemExit("Empty question")
    print(rag_answer(q))

