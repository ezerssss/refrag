# refrag (CMSC 197 mini-project): rules for every Claude Code session

Read `docs/implementation-plan.md` before doing anything. It has the tasks, the decisions, and the tested package versions.

`docs/implementation-plan.md` is a copy of the plan kept in my Claude project. Do not edit it. I replace it when the plan changes. Where it says "the CUT list in the project instructions", that list is in this file. Where it says "start it from this project", it means this repo. Where it says "Read implementation-plan.md", the file is in `docs/`.

## Repo layout
```
refrag/
├── CLAUDE.md
├── .gitignore
├── docs/      implementation-plan.md (do not edit) and STATUS.md
├── paper/     my proposal (tracked), plus references/ and guides/ (gitignored, never committed)
└── rag/       ALL code and data: data/, src/, outputs/, notebooks/, requirements.txt, .env, .venv/
```
- Every path in the plan (`data/`, `src/`, `outputs/`, `notebooks/`, `requirements.txt`, `.env`) is inside `rag/`. So `data/questions.csv` in the plan means `rag/data/questions.csv`.
- The handbook PDF lives at `rag/data/upv-student-handbook-for-ay-2024-2025.pdf`.
- `paper/` is read-only. You may read the proposal and the reference papers there, but do not edit, move or delete anything in it unless I ask.
- `paper/references/` and `paper/guides/` hold other people's files. They are in `.gitignore` and must never be committed. The files may also be missing from disk. That is fine, the code does not need them.

## How to work
- Do ONE task from the plan at a time, then stop and wait for me. Do not start the next task until I say so.
- Do not settle anything listed under "Open decisions" in the plan. If a task needs one of them, stop and tell me.
- If something in the plan turns out wrong or too big, stop and tell me. Do not change the scope yourself.
- When a task is done, add a short entry to `docs/STATUS.md` (create it if missing): the task, the date, what was built, how it was checked, and anything that differs from the plan. I use these notes for the paper.

## Git rules
- Never commit or push on your own. Ask me first, every time.
- Before a commit, show me the list of files and the commit message, and wait for my OK.
- Before a push, ask me again. A commit OK is not a push OK.
- Commit messages are plain and short. No `Co-Authored-By` line, no "Generated with Claude Code" line, and no other attribution line.
- Do not change my git name, email or any git config.
- The GitHub repo stays private. Do not change its visibility.
- Never commit `rag/.env`, `rag/.venv/`, `paper/references/` or `paper/guides/`. Before every commit, check that none of these are in the file list.

## The project in short
Title: "Evaluating Reference-Aware Retrieval in RAG for the UPV Student Handbook". Solo student project, retrieval-only evaluation.

Standard RAG gets sections by similarity to the question, so it misses sections that are needed only because another section refers to them. Example: "penalty for cheating" gets conduct Section 2 (the misconduct list), but the penalty is in conduct Section 25 (Sanctions), which refers back to Section 2.

- Corpus: three parts of the handbook: Academic Information; Support Services and Facilities; University Policies and Guidelines for Students.
- Chunking: one chunk per section. Rule sets that restart at Section 1 get ids that include the rule set, like `conduct-2`.
- Reference graph: explicit references by regex, implicit references by patterns plus RapidFuzz matching to section headings. Two dicts: outgoing and incoming edges. I check every edge by hand.
- Conditions: (a) top-k baseline. (b) top-k, plus the out- and in-neighbours of those k ranked by the same similarity score, add the top m. (c) top-(k+m) as a quantity control. k=5 and m=3, both set in one config.
- Test set: about 40 questions in three groups: single-hop, multi-hop explicit, multi-hop implicit.
- Metrics: Recall and Full-Hit Rate, Wilcoxon signed-rank test. Answers are generated only as a demo and are not graded.
- Tools: Python, PyMuPDF, re, RapidFuzz, LangChain, BAAI/bge-small-en-v1.5, FAISS, Claude API, pandas, matplotlib, SciPy. Do not add other models, services or libraries without asking.

## CUT. Do not build or suggest these
Depth-2 expansion, an all-links vs. similarity comparison, RRF or hybrid retrieval, answer grading, sweeps over k or m.

## Code style
- I have to explain every line in a defense. Simple and readable beats clever.
- One script per task in `src/`, small functions, plain names.
- A short comment on why for anything that is not obvious. No comments that only repeat the code.
- No classes, decorators or abstractions unless they clearly make the code shorter and easier to read.
- Scripts are run from inside `rag/`. They read from `data/` and write to `outputs/`.
- Every task has a "Done when" check in the plan. Run it and show me the output.
