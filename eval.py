from ask import rag_answer, retrieve, REFUSAL 

cases=[
    {"q":"I am feeling dehydrated what to do", "refuse":True},
    {"q":" What is sliding window idea in caching mechnaism for reducing cost","refuse":False, "keyword":"last n", "source":"caching.txt"},
    {"q":"how does rest api use nouns",  "refuse":False, "source":"rest.txt","keyword":"plural"},
    {"q":"what is the status code for not found","refuse":False, "source":"rest.txt", "keyword":"404"},
    {"q":" does load balance addition is rest api principle","refuse":False,"source":"rest.txt","keyword":"layered"},
    {"q":"what is the service in aws that is called serverless","refuse":False, "source":"aws.txt","keyword":"lambda"},
   {"q":"how do I center a div ","refuse":True},
    {"q":"what is the favorite dish of sourav ganguly ","refuse":True},
    {"q":"what is the india's score in 1996 worldcup ","refuse":True},
    {"q":"tell me about APIs ","refuse":False,"keyword":"rest apis", "source":"rest.txt" },
    {"q":"how do i save money ","refuse":True},
    {"q":"who invented restapi", "refuse":False,"keyword":"fielding", "source":"rest.txt"},

]
best= {True:[], False:[]}
passed=0

for c in cases:
    res= retrieve(c["q"])
    sources= [m["source"] for m in res["metadatas"][0]]
    dist= min(res["distances"][0])
    best[c["refuse"]].append(dist)
    answer= rag_answer(c["q"])
    if c["refuse"]:
        ok=(answer == REFUSAL)
    else:
        ok=c["source"] in sources and c["keyword"] in answer.lower()
    passed+=ok
    print("PASS" if ok else "FAIL", round(dist,2), c["q"])
    if not ok:
        print("Answer:", answer)

print(f"{passed}/{len(cases)} passed")
for refuse, ds in best.items():
    if ds:
        print("refuse" if refuse else "answerable","avg best distance:", round (sum(ds)/len(ds),2))