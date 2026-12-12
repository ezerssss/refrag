# refrag

RAG search for the UP Visayas Student Handbook that follows the references between sections. My mini-project for CMSC 197 (Natural Language Processing).

## What it does

- Splits the handbook into one chunk per section.
- Finds references between sections, like "Section 2 (c)" or "the rules on Dismissal", and turns them into a graph.
- Searches by similarity, then adds the sections linked to the top results.
- Compares that with plain similarity search on 50 test questions.

## Demo

![ask.py output](assets/ask.png)

Plain search finds the rule against drinking in the dorm (`conduct-2`) but not the penalty, which is in `conduct-25`. That section only says "the misconduct defined in Section 2 (c)", so it ranks 10th. Following the links brings it in.

## Run it

```sh
cd rag
python3 -m venv .venv
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt

.venv/bin/python src/ask.py                    # the drinking question
.venv/bin/python src/ask.py "your question"
```

No API key needed. It takes about a minute to embed the handbook.

## Where to look

- [rag/src/chunkers/](rag/src/chunkers/): how the handbook is split
- [rag/src/references/](rag/src/references/): how references are found
- [rag/src/retrieve.py](rag/src/retrieve.py): the search that follows links
- [evaluation/data/](evaluation/data/): the 50 test questions and the hand-checked references
- [evaluation/notebooks/results.ipynb](evaluation/notebooks/results.ipynb): the evaluation and its results
- [evaluation/dataset/](evaluation/dataset/): how the test data was made
- [paper/report/main.pdf](paper/report/main.pdf): the paper

## Tech Stack

Python · PyMuPDF · RapidFuzz · LangChain · FAISS · bge-small-en-v1.5 · Claude API

## Notes

- Following links raised Recall on only a few questions, mostly ones whose needed sections are linked in the graph. Most test questions needed just one section.
- The test questions and the reference list were drafted with Claude and checked by hand.
- To use it on another document, write a chunker for its layout and change [handbook.py](rag/src/references/handbook.py). The search and retrieval don't depend on the handbook.
