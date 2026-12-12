# refrag

Reference-aware retrieval for the UP Visayas Student Handbook. My mini-project for CMSC 197 (Natural Language Processing).

A normal RAG search gives the language model the sections most similar to the question. That breaks when the answer sits in a section that only matters because another section refers to it. Ask "me and my friends were drinking in the university dorm, what happens if we get caught?" and the search finds Section 2 of the conduct rules, which lists drinking in the dorms as misconduct. The penalty is in Section 25 (Sanctions), which only says "any student found guilty of the misconduct defined in Section 2 (c) shall be penalized with suspension...". It never mentions drinking, so it ranks only 10th and gets left out.

This project finds the references between sections, turns them into a graph, and adds the sections linked to the top results. Then it checks on 50 test questions whether that finds more of the sections you need.

The paper is in [paper/report/main.pdf](paper/report/main.pdf).

## Try it

You need Python 3.12 or newer. No API key needed.

```sh
cd rag
python3 -m venv .venv
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu   # CPU-only torch, skips about 4 GB of GPU files
.venv/bin/pip install -r requirements.txt

.venv/bin/python src/ask.py                           # the drinking in the dorm question
.venv/bin/python src/ask.py "can I take a leave of absence and still graduate with honors?"
```

It takes about a minute, because it embeds all 165 sections every time it runs.

![ask.py output](assets/ask.png)

Both searches return 5 sections. The baseline takes the top 5 by similarity. Reference-aware retrieval takes the top 2 and fills the other 3 with sections linked to them, picking the ones most similar to the question. That brings up `conduct-25`, the section with the penalty, from 10th place.

For the paper, I gave each list to Claude and asked it to answer from those sections only ([evaluation/demo/demo_answers.md](evaluation/demo/demo_answers.md)).

> **Baseline:** Drinking inside the dorms is listed as misconduct, unless the University allows it there. These sections do not say what penalty applies.
>
> **Reference-aware:** Drinking inside the dorms is misconduct [conduct-2]. You get suspended for 7 to 30 calendar days, and expelled on the fourth offense [conduct-25]. Disciplinary action is reported to your parents or guardians [conduct-25].

## How it works

1. **Chunking.** The handbook has no single layout, so each part gets its own chunker that splits on its section headings. One chunk is one section. Several documents number their sections from 1, so ids include the document, like `conduct-2` or `fraternity-IV-7`. That gives 165 chunks.
2. **References.** Explicit references ("Section 2 (a)", "Rule IV, Section 4") are found with regular expressions. Implicit ones ("the rules on Dismissal", "the preceding section") are found with pointing phrases plus fuzzy matching of the words against section headings (RapidFuzz). Each reference becomes a one-way link. I checked all 29 links by hand: 22 are correct.
3. **Search.** Every section is embedded with BAAI/bge-small-en-v1.5 and stored in FAISS. A section longer than the model's 512 tokens is split into pieces and scored by its best piece.
4. **Reference-aware retrieval.** Take the top k sections. Collect every section they link to or that links to them. Rank those by the same similarity score and add the top m. The baseline is the top k+m by similarity, so both get the same number of sections.

## Results

On 50 questions, reference-aware retrieval had a significantly higher F1 in 4 of the 10 configurations of k and m. That was mostly because it returned fewer sections, not because it found more of the needed ones. Recall went up on only a few questions, almost all of them questions whose needed sections are connected by a link in the graph. Most questions need only one section, and the graph missed 8 of the 12 implicit references. Details are in the paper.

## Where to look

| If you want to see                                       | Look at                                                                                                                                                            |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| How the handbook is chunked                              | [rag/src/chunkers/](rag/src/chunkers/), one script per layout, run by [build_chunks.py](rag/src/build_chunks.py)                                                   |
| The chunks themselves                                    | [rag/outputs/chunks.json](rag/outputs/chunks.json)                                                                                                                 |
| The 12 one-off fixes to the chunks                       | [rag/data/chunk_corrections.csv](rag/data/chunk_corrections.csv), with the reason for each                                                                         |
| How references are found                                 | [rag/src/references/](rag/src/references/): `explicit.py`, `implicit.py`, and `handbook.py` for everything specific to this handbook                               |
| The reference graph                                      | [rag/outputs/references/edges.csv](rag/outputs/references/edges.csv), written by [build_graph.py](rag/src/build_graph.py)                                          |
| The search                                               | [rag/src/search.py](rag/src/search.py)                                                                                                                             |
| Reference-aware retrieval                                | [rag/src/retrieve.py](rag/src/retrieve.py), about 25 lines                                                                                                         |
| The 50 test questions, their answers and needed sections | [evaluation/data/questions.csv](evaluation/data/questions.csv)                                                                                                     |
| Every reference in the handbook, checked by hand         | [evaluation/data/gold_references.csv](evaluation/data/gold_references.csv)                                                                                         |
| My hand check of the 29 links                            | [evaluation/data/edges_checked.csv](evaluation/data/edges_checked.csv)                                                                                             |
| The comparison and the significance test                 | [evaluation/src/compare_limits.py](evaluation/src/compare_limits.py)                                                                                               |
| The results                                              | [evaluation/outputs/results/](evaluation/outputs/results/), or [evaluation/notebooks/results.ipynb](evaluation/notebooks/results.ipynb) for all of it in one place |
| How the reference list and the questions were made       | [evaluation/dataset/](evaluation/dataset/), see below                                                                                                              |

### How the data was made

Both were drafted by Claude and checked by me.

- **The full reference list** ([evaluation/dataset/answer_key/](evaluation/dataset/answer_key/)). This is what the graph is compared against, so it can't come from the graph. In `gold_sweep.py`, one model reads each section and lists every sentence that might point somewhere else, and a second model labels each one as explicit, implicit, a term mention, or not a reference. Both models were given the definition in `reference_definition.md`. I checked 113 of the 154 sentences by hand. The result is `evaluation/data/gold_references.csv`. To catch references the models missed, I read 30 random sections in full (`sections_read_in_full.csv`) and found none.
- **The test questions** ([evaluation/dataset/questions/](evaluation/dataset/questions/)). `draft_questions.py` drafted questions from one section, from a pair of sections where one refers to the other, and from everyday student situations (`drafted.csv`). I wrote one more myself. `find_needed_sections.py` then had one model check every section against each question and a second model write the answer and name the sections it used (`candidates.csv`). I checked each one against the handbook. The 61 that passed are in `accepted.csv`. In a last pass, Claude dropped a needed section wherever another one already answered the question, and I accepted each change. The old list and the reason are in the `needed_before` and `why_changed` columns. All 25 multi-hop questions and 25 random single-hop ones became the 50 test questions.

The prompts are the `.md` files next to each script. These scripts call the Claude API, which costs money. Their results are already here, so you don't need to run them.

## Rerun the evaluation

The chunks and the graph are already in the repo, but you can rebuild them. The evaluation uses the same environment as `rag/`.

```sh
cd rag
.venv/bin/python src/build_chunks.py     # writes outputs/chunks.json
.venv/bin/python src/build_graph.py      # writes outputs/references/

cd ../evaluation
source ../rag/.venv/bin/activate
python src/graph_recall.py                       # how many links are correct, and how many references the graph found
python src/compare_limits.py data/questions.csv  # writes outputs/results/
python src/plot_section_lengths.py               # the chunk length figure
```

## Using another document

`search.py` and `retrieve.py` don't know anything about the handbook. The search only needs a `chunks.json` where each chunk has an `id` and a `text`, and the retrieval only needs an `edges.csv` with `source` and `target` columns. To use this on your own document:

1. Write a chunker for its layout. Besides `id` and `text`, give each chunk a `heading`, `document`, `chapter` and `page`, which the reference finder and `ask.py` use.
2. Change `handbook.py` in `rag/src/references/` to your document's names and patterns: how it writes "Section 2", what it calls its documents, and its pointing phrases.
3. Run `build_graph.py`, then `ask.py`.

## Built with

Python, PyMuPDF, RapidFuzz, LangChain, sentence-transformers with BAAI/bge-small-en-v1.5, FAISS, pandas, SciPy and matplotlib. The answers in the paper and the drafts of the test data came from the Claude API.
