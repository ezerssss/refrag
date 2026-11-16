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
- `src/`: one script per task
- `outputs/`: chunks, edges and results (index files are not tracked)
- `notebooks/`: scratch notebooks

## Check
`.venv/bin/python src/t0_check_pdf.py` prints printed page 80 of the handbook.
