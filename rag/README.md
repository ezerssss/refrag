# refrag

Evaluating Reference-Aware Retrieval in RAG for the UPV Student Handbook
(CMSC 197 mini-project). Retrieval-only evaluation.

## Setup (Python 3.12 or newer)
Run everything from inside `rag/`.

```
python3 -m venv .venv
# Linux only: install CPU-only torch first, or pip downloads about 4 GB of GPU files
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt
cp .env.example .env   # add ANTHROPIC_API_KEY (needed only for question drafting and demo answers)
```

## Layout
- `data/`: the handbook PDF and the test questions
- `src/`: one script per job; `src/chunkers/` has one chunker per layout of the handbook
- `outputs/`: chunks, edges and results (index files are not tracked)
- `notebooks/`: scratch notebooks

## Run
1. `.venv/bin/python src/build_chunks.py` chunks the handbook into `outputs/chunks.json`.
2. `.venv/bin/python src/search.py` builds the search index and prints its checks.
3. `.venv/bin/python src/baseline.py` runs the baseline questions into `outputs/baseline.csv`.
