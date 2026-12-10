# refrag: the evaluation

The experiment that tests the system in `../rag/` on 50 test questions. `compare_limits.py` compares reference-aware retrieval, the top k sections plus up to m sections linked to them, with the baseline, the top k+m sections by cosine similarity with no links. It runs every configuration of k and m that allows from 2 to 5 sections, and reports Recall, Precision and F1, with the Wilcoxon signed-rank test on the F1 of each question.

## Setup
Set up `../rag/` first. The evaluation uses the same Python environment. Activate it, and run everything from inside `evaluation/`:

```
source ../rag/.venv/bin/activate
```

The scripts that call a model read the API key from `../rag/.env`.

## What is here
- `data/`: `questions.csv` (the 50 test questions, each with its needed sections and group), `gold_references.csv` (the answer key of references, checked by hand) and `edges_checked.csv` (the hand check of every link in the graph).
- `src/`: the evaluation scripts. `ask_model.py` holds the helpers that every script calling the Claude API shares.
- `outputs/`: `results/`, `figures/` and `missed_links.csv`.
- `notebooks/results.ipynb`: runs the steps below in order and shows what they write.
- `demo/`: `answer.py` answers the drinking in the dorm question of the paper's introduction from the sections a search returned. The question is in `demo_questions.csv` and is not one of the 50 test questions. The answers are a demo and are not graded.
- `dataset/`: how the data was made, with the scripts, prompts and files of each step.
  - `answer_key/`: the sweep that drafted the answer key, its review files, and a second opinion on the labels.
  - `questions/`: the scripts that drafted the test questions and found their needed sections, and the hand check of the candidates (`check.csv`).
  - `chunk_check/`: the second opinion on the chunks, made by reading the PDF pages.

## Run
After the two build steps of `../rag/`, from inside `evaluation/`:

1. `python src/graph_recall.py` prints the precision and the recall of the graph, and writes `outputs/missed_links.csv`.
2. `python src/compare_limits.py data/questions.csv` writes the comparison to `outputs/results/limits.csv` and `outputs/results/sections_allowed.csv`, and the test between the three directions of the links to `outputs/results/directions.csv`.
3. `python src/plot_section_lengths.py` draws the length of every chunk in `outputs/figures/`.

These call the Claude API:

- `python demo/answer.py drinking <reference_aware or baseline>` writes one demo answer, from reference-aware retrieval at the top 2 plus 3 links or from the baseline, the top 5 sections by cosine similarity with no links.
- The data steps, already run once: `python dataset/answer_key/gold_sweep.py`, `python dataset/answer_key/gold_second_opinion.py`, `python dataset/questions/draft_questions.py` and `python dataset/questions/find_needed_sections.py`.
