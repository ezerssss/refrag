# refrag (CMSC 197 mini-project): rules for every Claude Code session

Read `docs/implementation-plan.md` before doing anything. It has the tasks, the decisions, and the tested package versions. Then read `docs/STATUS.md`. It has what earlier tasks found, including things that differ from the plan.

`docs/implementation-plan.md` is the master copy of the plan. Planning happens in the main session in this repo (see "Sessions"), not on claude.ai anymore. Only the main session edits the plan, and only after I decide something. Where it says "the CUT list in the project instructions", that list is in this file. Where it says "start it from this project", it means this repo. Where it says "Read implementation-plan.md", the file is in `docs/`.

## Repo layout
```
refrag/
├── CLAUDE.md
├── .gitignore
├── docs/      implementation-plan.md, STATUS.md (task results), NOTES.md (main session notes) and PROPOSAL-CHANGES.md (what differs from my proposal)
├── paper/     my proposal (tracked), report/ (LaTeX source of the final report, with figures/), plus references/ and guides/ (gitignored, never committed)
├── rag/       the system only: data/ (the handbook, the corrections file), src/ (chunkers, references, build_chunks, build_graph, search, retrieve), outputs/ (chunks, references), requirements.txt, .env, .venv/
└── evaluation/  the experiment: data/ (the 50 questions, the answer key, the hand check of the links), src/, outputs/ (results, figures), notebooks/, demo/, dataset/ (how the answer key and the questions were made, and the chunk check)
```
- The repo was split this way on Dec 3 (plan decision 57). The plan, `docs/STATUS.md` and `docs/NOTES.md` were written before that and name the old paths, where everything was inside `rag/`. The T9 entry in `docs/STATUS.md` has a table of every old path and its new one.
- The handbook PDF lives at `rag/data/upv-student-handbook-for-ay-2024-2025.pdf`.
- `paper/` is read-only. You may read the proposal and the reference papers there, but do not edit, move or delete anything in it unless I ask. The one exception is `paper/report/`, where the main session writes the final report in LaTeX (Springer LNCS template). Task sessions do not touch it.
- `paper/references/` and `paper/guides/` hold other people's files. They are in `.gitignore` and must never be committed. The files may also be missing from disk. That is fine, the code does not need them.

## Sessions
- Main session: I say so at the start. It is where I plan, decide, and write the paper. It writes the brief for each task, checks what comes back, and keeps the plan and this file up to date. It does not write task code. It reads `docs/NOTES.md` at the start and after every compact, and writes new findings and decisions there (or in the plan) as they come up, so nothing important lives only in the chat.
- Task session: every other session. It does one task from the plan and follows "How to work" below. It never edits the plan or this file.

## How to work (task sessions)
- Do ONE task from the plan at a time, then stop and wait for me. Do not start the next task until I say so.
- Do not settle anything listed under "Open decisions" in the plan. If a task needs one of them, stop and tell me.
- If something in the plan turns out wrong or too big, stop and tell me. Do not change the scope yourself.
- When a task is done, add a short entry to `docs/STATUS.md` (create it if missing): the task, the date, what was built, how it was checked, and anything that differs from the plan. I use these notes for the paper.

## Differences from the proposal
My proposal is `paper/CMSC197NLP_Magbanua_MiniProject_Proposal.pdf`. Whenever something is built or decided that differs from it, or is not in it, tell me. Name the proposal section and suggest one of two fixes: change the code to match the paper, or change the paper to match the code. Do not let it pass silently.
- Task sessions: list these in the STATUS.md entry under "Differs from the proposal".
- Main session: keep the full list in `docs/PROPOSAL-CHANGES.md` and bring up the open rows with me until each one is settled.

## Git rules
- Never commit or push on your own. Ask me first, every time.
- Before a commit, show me the list of files and the commit message, and wait for my OK.
- Before a push, ask me again. A commit OK is not a push OK. The one exception, since Nov 29: in the main session my OK on a commit also covers the push of that commit. Task sessions still ask.
- Commit messages are plain and short. No `Co-Authored-By` line, no "Generated with Claude Code" line, and no other attribution line.
- Do not change my git name, email or any git config.
- The GitHub repo stays private. Do not change its visibility.
- Never commit `rag/.env`, `rag/.venv/`, `paper/references/` or `paper/guides/`. Before every commit, check that none of these are in the file list.

## The project in short
Title: "Evaluating Reference-Aware Retrieval in RAG for the UPV Student Handbook". Solo student project, retrieval-only evaluation.

Standard RAG gets sections by similarity to the question, so it misses sections that are needed only because another section refers to them. Example: "penalty for cheating" gets conduct Section 2 (the misconduct list), but the penalty is in conduct Section 25 (Sanctions), which refers back to Section 2.

- Corpus: three parts of the handbook: Academic Information; Support Services and Facilities; University Policies and Guidelines for Students.
- Words: a document is one titled text inside a part of the handbook (the conduct rules, the Privacy Notice). A chapter is a group of sections inside a document. The handbook calls it a "Rule", and only the fraternity and hazing rules have them. A section is one numbered piece. A chunk is one section, or one whole document when the document has no numbered sections. Use these words in code, data and notes. Do not say "rule set". The paper uses two other words (Dec 3): a document inside University Policies is called a policy, and the answer key of references is called the full reference list (renamed from "ground truth" late Dec 10, Ezra: an internal term). Added Dec 10: one combination of k and m is a "configuration" (not a "setting"), the paper says "this study" and never "this paper", and no heading starts with "The". Added late Dec 10: the method is called "reference-aware retrieval" in the paper, never "the system" or "the program"; results about references are told through the reference graph ("4 are in the graph"). A reference is the sentence in the handbook, a link is the one-way connection it becomes in the graph. Changed Dec 11, evening (Ezra): the method it is compared with is "the baseline", defined once as the top k+m sections by cosine similarity with no links; a single comparison names the list ("the top 4"). Not "cosine similarity search alone", which read like a clunky fixed term, and not "plain semantic search". Every term is explained before it is used, since readers do not have our context.
- Chunking: one chunk per section. Documents whose numbering starts at Section 1 get ids that include the document, like `conduct-2`. The chunking scripts are the source of truth, and `rag/outputs/chunks.json` is generated by them. Do not edit the chunk file by hand. A one-off fix goes in a corrections file that the build step applies, only when I say so, and never to make a result better.
- Reference graph: explicit references by regex, implicit references by patterns plus RapidFuzz matching to section headings. Two dicts: outgoing and incoming edges. I check every edge by hand.
- Conditions: (a) top-k baseline. (b) top-k, plus the out- and in-neighbours of those k ranked by the same similarity score, add the top m. (c) top-(k+m) as a quantity control. k=5 and m=3, both set in one config.
- Test set: about 60 questions in two groups, single-hop (one needed section) and multi-hop (two or more). The group follows from the needed sections, which are found by a pass over every section (plan decision 50). Some questions are drafted from the references of my answer key and some from everyday student situations (plan decision 52).
- Metrics (changed Dec 10, plan decisions 58 and 59): Recall, Precision and F1, comparing the system (top k plus up to m links) with plain search of the top k+m, and the Wilcoxon signed-rank test on F1. Answers are generated only as a demo and are not graded.
- Tools: Python, PyMuPDF, re, RapidFuzz, LangChain, BAAI/bge-small-en-v1.5, FAISS, Claude API, pandas, matplotlib, SciPy, Jupyter for the one notebook, and Mermaid for the illustrations of the paper only. Do not add other models, services or libraries without asking.

## CUT. Do not build or suggest these
Depth-2 expansion, RRF or hybrid retrieval, answer grading.

Lifted on Dec 10: an all-links vs. similarity comparison, only as the "no limit" row of the same-size comparison (plan decision 58).

Lifted on Nov 29: other values of k and m, as one side table run after the main numbers are locked (plan decision 47). It is never used to pick the numbers of the main result.

## Writing style
This is for anything I will submit or reuse: the paper, the slides, the progress reports, and the STATUS.md notes.
- Write the way my proposal in `paper/` is written: plain words and short sentences.
- Explain a term in everyday words the first time it appears.
- Use real examples from the handbook.
- No jargon, no corporate phrasing, no hype. If I would not say it out loud, do not write it.
- It has to read like something I wrote.

## Code style
- I have to defend this project. I do not need to know every line, but I must be able to explain the main logic and the interesting parts: the chunking, the reference extraction, the three conditions, and the metrics. I code well, so no hand-holding. Simple and readable beats clever.
- A script is named by what it does, not by a task number (`search.py`, not `t4_search.py`). One script does one job. Small functions, plain names.
- The handbook has no standard layout. Where two parts or documents are laid out differently, each gets its own small script. Do not write one general script with a switch per case.
- No comments and no docstrings in the code, not even a short one. I never write them. Plain names and a simple structure carry the meaning. If something needs explaining, it goes in the task's STATUS.md entry.
- No classes, decorators or abstractions unless they clearly make the code shorter and easier to read.
- Scripts of the system are run from inside `rag/`, scripts of the experiment from inside `evaluation/`. They read from `data/` and write to `outputs/`. The experiment reaches the system through `../rag/`.
- Every task has a "Done when" check in the plan. Run it and show me the output.
