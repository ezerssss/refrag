# refrag: the system

The system of "Evaluating Reference-Aware Retrieval in RAG for the UPV Student Handbook" (CMSC 197 mini-project). It cuts the handbook into one chunk per section, finds the references between sections, and searches with them: the top 5 sections by similarity, plus up to 3 sections linked to them. The experiment that tests it is in `../evaluation/`.

## Setup (Python 3.12 or newer)
Run everything from inside `rag/`. On Linux, install the CPU-only torch first, or pip downloads about 4 GB of GPU files.

```
python3 -m venv .venv
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

The system needs no API key. Put `ANTHROPIC_API_KEY` in `.env` only to run the scripts of the evaluation that call a model.

## What is here
- `data/`: the handbook PDF, and `chunk_corrections.csv`, the one-off fixes that the chunk build applies.
- `src/chunkers/`: one small chunker per layout of the handbook.
- `src/build_chunks.py`: runs the chunkers and writes `outputs/chunks.json`, with `part_stats.csv`, `long_sections.csv` and `footnotes.csv`.
- `src/references/`: finds explicit references by patterns and implicit ones by pointing phrases and fuzzy matching. Everything that is about this handbook is in `handbook.py`.
- `src/build_graph.py`: writes the graph to `outputs/references/`: `edges.csv`, `implicit_candidates.csv`, `unlinked_references.csv` and `section_degrees.csv`.
- `src/search.py`: the search index. A section longer than 512 tokens is split into pieces, and a section is scored by its best piece.
- `src/retrieve.py`: the reference-aware search. The top k sections, plus up to m sections linked to them, ranked by the same score. k is 5 and m is 3.

## Run
1. `.venv/bin/python src/build_chunks.py`
2. `.venv/bin/python src/build_graph.py`
3. `.venv/bin/python src/search.py` builds the index and prints its checks. The index is not saved, so every script that searches builds it again.
