from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from ask import client, retrieve , REFUSAL, MAX_DISTANCE

MODEL="qwen/qwen3.8-27b"

class State(TypedDict):
    question:str
    context:str
    best_distance: float
    answer:str

def retrieve_node(state:State):
    res= retrieve(state["question"])
    print("result documents and distances", res["documents"][0],res["distances"][0])
    return {
        "context":"\n\n".join(res["documents"][0]),
        "best_distance":min(res["distances"][0]),
    }

def generate_node(state:State):
    res=client.chat.completions.create(
        model= MODEL,
        max_tokens=300,
        temperature=0,
        messages=[     
            {"role":"system", "content":"Answer only from the context. If it is not there, say you don't know."},
            {"role":"user","content":f"Context:\n{state['context']}\n\nQuestion:{state['question']}"},
        ],
    )
    return {"answer":res.choices[0].message.content}


def refuse_node(state:State):
    return {"answer":REFUSAL}


def route(state: State):
    return "refuse" if state["best_distance"]>MAX_DISTANCE else "generate"

graph= StateGraph(State)
graph.add_node("retrieve", retrieve_node)
graph.add_node("generate", generate_node)
graph.add_node("refuse", refuse_node)
graph.add_edge(START, "retrieve")
graph.add_conditional_edges("retrieve", route, {"generate":"generate", "refuse":"refuse"})
graph.add_edge("generate", END)
graph.add_edge("refuse", END)
app= graph.compile()

if __name__ == "__main__":
    q=input("Question: ").strip()
    result= app.invoke({"question":q}, config ={"recursion_limit":10})
    print(result["answer"])
