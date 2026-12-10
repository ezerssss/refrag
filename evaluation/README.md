# refrag: the evaluation

The experiment that tests the system in `../rag/` on 50 test questions. `compare_limits.py` makes the main comparison: reference-aware retrieval, the top k sections plus up to m sections linked to them, against cosine similarity search alone of the top k+m sections, for every configuration with k and m from 1 to 5. It reports Recall, Precision and F1, and the Wilcoxon signed-rank test on the F1 of each question. `evaluate.py` makes the earlier comparison of three ways of searching: the top 5 sections (baseline), the top 5 plus up to 3 linked sections (reference-aware), and the top 8 (quantity control). It reports Recall and the Wilcoxon signed-rank test on Recall, and `compare_settings.py` gives the same Recall for other values of k and m.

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
2. `python src/evaluate.py data/questions.csv` writes `per_question.csv`, `summary.csv`, `tests.csv`, `missed_sections.csv` and `missed_counts.csv` in `outputs/results/`.
3. `python src/compare_settings.py data/questions.csv` writes `outputs/results/settings.csv`, the side table of other values of k and m.
4. `python src/compare_limits.py data/questions.csv` writes the main comparison to `outputs/results/limits.csv` and `outputs/results/sections_allowed.csv`.
5. `python src/plot_results.py` and `python src/plot_section_lengths.py` write `outputs/figures/`.

These call the Claude API:

- `python demo/answer.py drinking <reference_aware or baseline>` writes one demo answer, from reference-aware retrieval at the top 2 plus 3 links or from the baseline, the top 5 sections by cosine similarity with no links.
- The data steps, already run once: `python dataset/answer_key/gold_sweep.py`, `python dataset/answer_key/gold_second_opinion.py`, `python dataset/questions/draft_questions.py` and `python dataset/questions/find_needed_sections.py`.
