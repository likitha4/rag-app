# Mini RAG App

A small Retrieval-Augmented Generation (RAG) app in Python. It answers questions only from my own notes, refuses out-of-scope questions before calling the LLM, and has an eval script to measure how it behaves.

## How it works

**Indexing (`index.py`, run once or when data changes)**
1. Reads the `.txt` files in `data/`.
2. Splits each file into 500-character chunks with 50 characters of overlap.
3. Stores the chunks in ChromaDB with the source filename as metadata. Chroma embeds each chunk with its default embedding model.

**Querying (`ask.py`, runs on every question)**
1. Embeds the question with the same model used for indexing.
2. Retrieves the top 3 closest chunks from Chroma.
3. Distance gate: if the best distance is above 1.5, it returns "I don't know" without calling the LLM, so no tokens are spent.
4. Otherwise it sends the chunks and the question to an LLM on Groq, with an instruction to answer only from the context.
5. Prints the sources, distances, and token usage, and returns the answer.

**Evaluation (`eval.py`)**
Runs a set of test questions (answerable and out-of-scope) and checks that the right source file is retrieved, the answer contains the expected keyword, and out-of-scope questions are refused. It prints the average best distance for both groups.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo 'GROQ_API_KEY=your-key' > .env
python index.py
python ask.py
python eval.py
```

The model name is set in `ask.py`. Check which models your Groq key can use before running.

## Eval results

| Metric | Result |
|---|---|
| Test cases | 12 |
| Passed | 12 |
| Avg best distance, answerable questions | 1.10 |
| Avg best distance, out-of-scope questions | 1.82 |



## Cost and safety notes
- Token usage is printed on every call.
- Refusals happen before the LLM call, so they cost nothing.
- Input cost scales with k × chunk size.
- API keys live in `.env`, which is git-ignored.

## Files
- `data/`: source text files
- `index.py`: build the vector store
- `ask.py`: retrieval, gate, and LLM answer
- `eval.py`: test cases


Run: uvicorn api:app --reload, with docs at /docs.
Endpoints: GET /health and POST /answers, with an example request and response.
Tests: pytest.
