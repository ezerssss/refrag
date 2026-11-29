# Notes from the main session

This file keeps what the main session found or worked out, so it survives when the chat is compacted. The main session reads it at the start and adds to it as things come up.

Where things live:
- `docs/implementation-plan.md`: the tasks, the decisions, and the open decisions.
- `docs/STATUS.md`: what each task built and found.
- `docs/NOTES.md` (this file): everything else worth keeping. Course requirements, risks, things to watch, facts about the reference paper, and a log of what was decided in the main session.

If a note here turns into a decision about the tasks, it moves to the plan.

## 0. Where things stand (update this every time something changes)

Last updated: Nov 29, when Ezra asked the main session to get ready for a compact. Everything below is the state on that day. The log of Nov 25 and Nov 28 in section 2 has the detail behind each line.

What is done:
- T0, T1, T2a, T2b, T2d, T2e, T2c (the answer key run), T3 and T3b (the reference graph), and T4 (the three ways of searching) are built and checked. Ezra's three hand checks are finished. The system runs on a question. What is left before results: the test questions (T5), the evaluation script (T6), run and lock (T7).
- Code, all in `rag/src/`: six chunkers by layout in `chunkers/` with the shared `pdf_reader.py`, `build_chunks.py`, `search.py`, `baseline.py`, `references/explicit.py`, `references/implicit.py`, `build_graph.py`, `gold_sweep.py`, `retrieve.py`. No file has a task number in its name.
- The handbook is 165 chunks in `rag/outputs/chunks.json` (32 Academic Information, 9 Support Services, 124 University Policies). 21 are over 512 tokens, and the index has 224 pieces. The chunk file is generated and never edited by hand. Scholastic Delinquency stays five chunks (decision 42).
- The reference graph: 29 links in `rag/outputs/references/edges.csv`, 25 explicit and 4 implicit. 7 are wrong on purpose (the hazing note, decision 34) and stay in the graph. Ezra checked all 29: 22 yes and 7 no, in `rag/data/edges_checked.csv`. Precision is 22 of 29 (75.9%), explicit 18 of 25 (72.0%), implicit 4 of 4.
- The answer key: 154 records from the two models. Ezra checked 113 of them (all 64 that either model called explicit or implicit, a sample of 47 term records, and rows 11 and 129 after the second opinion questioned them) and read 30 chunks in full with nothing missed. His labels: 21 explicit, 28 implicit, 56 term, 8 not a reference. He changed the models' label on 14 records.
- Recall of the program against the checked answer key: explicit 18 links, all 18 found. Implicit 26 links: 14 point to a whole document and cannot be links, 12 point to one section, and the program found 4 of the 12. The 8 missed ones are listed in row 37 of the proposal log. The recall step is not in the code yet. These numbers come from the main session's scratch script.
- The files with Ezra's answers: `rag/data/edges_checked.csv`, `rag/data/gold_references.csv` (all 154 records: row, source, target, label, checked, models_label, models_target, quote, note; label and target are Ezra's where checked is yes), `rag/data/gold_sections_read.csv` (the 30 chunks), and the two Ezra columns of `rag/outputs/gold/gold_review.csv` plus one line per record in `gold_review.html`.
- The three ways of searching: `rag/src/retrieve.py`, K = 5 and M = 3, output `rag/outputs/retrieval.csv` for the 12 baseline questions. T3b changed none of the 12 rows. There are no test questions yet.

The check page (decision 39):
- The artifact "Handbook Hand Check", https://claude.ai/artifact/7JUN9DK6abP6s24nqS1pNL, private to Ezra. Four tabs: Links, Answer key, To read, All chunks (every chunk with a search).
- Ezra's answers live in the artifact's own store, read and written with the ArtifactData tool: collection `edges` (id is source, two underscores, target; field `correct`), `records` (id is the row number; fields `label` with explicit, implicit, term or none, `target_ok`, `right_target`, `note`), `chunks` (id is the chunk id; field `result`). The store is the source. The CSV files in the repo are copies.
- The page files are in the session scratch folder, not in the repo, and may be gone after a restart: `handbook-hand-check.html`, `data.json`, `build_data.py` (builds the data file from the CSV files and `chunks.json`), `write_answers.py` (reads the saved store folders and writes the five files above), `review_answers.py`. If they are gone, read the page and `data.json` back from the artifact link. To write the files again: list the three collections with `out_dir`, then for each record take the label, and the target from `right_target` when `target_ok` is no.
- A publish from this session must build on the live version. The T3b task session republished the page once on its own.

Git on Nov 29: everything up to `b5f8e9f` ("Plan and notes after the hand checks") is committed and pushed. After that only `docs/NOTES.md` changed (this rewrite). Check `git status` and `git log` first after a compact.

The two task sessions of Nov 29 are back and checked by the main session:
- T2f, the second opinion on the labels (commits `dd3c309` and `21d8245`, made in the task session, not pushed on Nov 29). `rag/outputs/gold/second_opinion.csv`: the evaluator with the new definition file agrees with Ezra's label on 111 of 111 records he checked (100 of 100 without the 11 records that are examples in the prompt). The main session counted this again from the file. It is not an independent check: the definition was written while looking at these answers, and it is the same model as the first time (the STATUS entry has the caution for the paper). Cost about 1.94 dollars. It questioned two records outside Ezra's check, and Ezra answered: row 11 (academic-20 to academic-3) is not a reference, row 129 (hazing-4 to hazing-6) stays term. The main session wrote both into `rag/data/gold_references.csv`, `gold_review.csv` and `gold_review.html` on Nov 29 (uncommitted until Ezra says so). So Ezra has checked 113 of 154 records: 21 explicit, 28 implicit, 56 term, 8 not a reference. The random sample of term records stays 47 (47 of 47 confirmed as term). Rows 11 and 129 are NOT in any artifact store, only in the CSV files, so a rewrite of the files from the store must keep them. Target disagreements the pass raised and Ezra has not been asked about: row 3 (model says academic-5, Ezra academic-6) and row 125 (model says the whole fraternity rules, Ezra fraternity-I-1).
- The tool task: the artifact "Handbook Pages", https://claude.ai/artifact/PDqedj88x9Nje7kgKWCPXy, private. Real pages 16 to 167 with a box per chunk, the answer key quotes shaded by label, the 29 link phrases underlined. Its store has 111 records, 29 links and 30 chunks, all at version 1 when the main session read it on Nov 29, so no answer had been changed there yet. From now on this page is where Ezra changes answers and the main session reads from its store. The old check page is no longer kept up to date. Not checked by the task session: the live page on a phone, and that a changed answer survives a reload.

The answer key in links, after row 11 (counted Nov 29 from `gold_references.csv`): explicit 18 links, all in the graph. Implicit 26 links: 14 to a whole document, 12 to one section, 4 of the 12 in the graph. Term 94 links (55 from records Ezra checked, 39 on the models' label only), none in the graph by design. So the handbook has 30 links to a section when terms are left out (the graph has 22 of them) and 124 when terms are counted.

The 12 trial questions (not the test set, all about one link, conduct-2 and conduct-25): both sections found by plain top 5 on 5 of 12, by the reference search on 11 of 12, by plain top 8 on 9 of 12 (counted Nov 29 from `rag/outputs/retrieval.csv`). The two where only the reference search finds both: "is it okay to bring a knife to school?" and the beer in the dorm question.

What comes next, in order:
1. Done Nov 29: the two task sessions are checked.
2. Nov 29: the three points are settled (decisions 45 and 46) and the T5 brief is in the plan. Ezra, later on Nov 29: every link gets a question (about 30 multi-hop and as many single-hop, more than 40 is fine), and other values of k and m are fine as a side table (decision 47, cut lifted in CLAUDE.md). Then: no fill at all, the filled version is not reported (decision 48, replaces 32; Ezra turned down reporting both rows). The 6 no-link questions and the nine settings were shown twice and not objected to. Agreed by Ezra: what a needed section is (decision 49), fix or drop for a fact stated in two places, background and same-topic sections are not needed. T5 now starts with a look-up of how real students word such questions (about 45 minutes, sources listed with how much was read; it must not change decision 26). The proposal log has 47 rows. The four files with all of this were still uncommitted when Ezra was last asked. T6 needs its full brief (groups, link in graph, tokens). T5 ran and is replaced by T5b (decision 50, log of Nov 29 afternoon): `Do task T5b only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.` The old line was: Then T5: `Do task T5 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.` Do not start T5 before that.
3. The recall step of the graph is now part of T6 (`src/graph_recall.py`). The full T6 brief is in the plan since Nov 29 and can run while Ezra checks the second round: `Do task T6 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.` The main session writes `data/questions.csv` with the columns id, question, answer, needed, group. A tidy-up of the scripts comes after the lock (Ezra, Nov 29; its own section in the plan).
4. T6 (evaluation script), T7 (run and lock, results notebook), then T8 (one handbook file for the reference patterns, only after the numbers are locked, may move to after Dec 4).
5. The sitting on the whole proposal log (40 rows), and the paper.

The day plan the main session gave Ezra on Nov 29 (a proposal, he has not agreed): Nov 29 settle the three points and draft the test questions; Nov 30 Ezra checks the questions, evaluation script and recall step; Dec 1 run and lock, progress report, the sitting on the 40 rows; Dec 2 results, discussion, conclusion; Dec 3 slides, the zip, buffer. The main session recommended parking the annotated handbook until after Dec 4 and finishing the second opinion only if it takes Ezra under 15 minutes. Slides are not started and are not a task in the plan.

The schedule on Nov 29: the build is ahead of the plan's dates only in the sense that T3 and T4 are done. The test questions have not started and the final report and presentation are on Dec 4. The questions need Ezra's check one by one, so T5 is the thing to start now.

Open with Ezra:
- The three points for the test questions. The main session's recommendation, NOT decided: (a) a question is put in the explicit or the implicit group by Ezra's label of the link in the answer key, not by whether the program found the link, so the implicit group also has links the program missed; (b) the implicit group is drawn from the 12 implicit links that point to one section (4 in the graph, 8 not), so about 10 to 12 questions, the explicit group from the 18 explicit links, and single-hop fills up to about 40; (c) k stays 5 and m stays 3.
- The introduction example (row 18 of the proposal log, memory note `pending-intro-example-change`): ready to raise, Ezra not asked yet.
- The conference: Ezra's adviser wants the project presented at one. Ezra is not sure. No name or date.
- Repo visibility before Dec 4, and the sources for Cochran's formula and the rule of three (section 1).
- Dec 1 is an informal progress report. Ezra can tell Ma'am Ambita there that the paper describes the model-assisted answer key (decision 43).
- Whether the paper presentation of Nov 27 went through was never said in the chat.

Decided on Nov 23 and 24 (all in the plan under "Decided"):
- 18 and 19: how the answer key sweep is built. 20: documents with no numbered sections are one chunk each. 21: differences from the proposal are raised and logged. 22: no matching on chapter titles. 23: only the chunk text is embedded. 24: the words document, chapter, section and chunk.
- 25: sections over 512 tokens are split into pieces for the search only, 50 tokens of overlap, a section is scored by its best piece, results are whole sections. Ask Ezra before changing any part of it.
- 26: what a natural question is. 27: how the two parts with no section numbers are chunked. 28: the chunking scripts are the source of truth, one small script per layout, one-off fixes through a corrections file and never to make a result better. 29: the rules of a chunk. 30: the second opinion on the chunks. 31: what the reference finding covers (a whole-document reference is counted and never a link). 32: empty slots of the reference search are filled with the next most similar sections. 33: the fixes after the second opinion. 34: threshold 90, the hazing note links stay.
- 35: links stay per section when a long section matched on one piece. 36: the paper shows how a reader can use the method on their own corpus, with two cautions. 37: one handbook file for the reference patterns, after the results (task T8).

Decided on Nov 28:
- 38: the search stays embeddings only, and the paper says how that differs from Laksono and Rijati, whose baseline is a hybrid of BM25 and embeddings.
- 39: the hand checks are done on the check page, and the main session writes the repo files from its store.
- 40: explicit means the number of the target is given. Everything else that sends the reader to another section is implicit. "The preceding rule" moved from explicit to implicit.
- 41: patterns may be added when they reach a real link. 18 more pointing phrases reached none. One pattern was added in T3b: a section number that names another document of the handbook.
- 42: Scholastic Delinquency stays five chunks, and its opening sentence ("subject to the following minimum standards") is not a reference. The stub chunk is named as a limit in the paper.
- 43: the paper describes how the answer key was made, with its limits. Ezra decided it himself.
- 44: the test for the three labels, by the words of the sentence only. Explicit gives the number. Implicit gives no number but points to a text (rule, provision, section, Code, "as provided", "the preceding"). Term only uses a concept another section is about. In the wide sense of the German law paper a term is implicit too, and the paper says so, but terms are counted apart and not put in the graph.
- Also from Nov 28, not numbered: rows of the answer key Ezra settled by hand (rows 98 and 147 are term, row 111 points to the fraternity rules as a whole, rows 58 and 125 point to the section that defines the thing, row 127 is not a reference). Whole-document references are reported, with a caution for future work that linking them may add noise (an expectation, not a result).
- Still standing: footnotes stay out (decision 12), no comments in code, the local answer model is parked, the forms fallback is not looked at before the first full results (plan, open decision 7).

The paper:
- The LaTeX source is in `paper/report/` (`main.tex`, `references.bib`) and compiles. For the final zip, copy `llncs.cls` and `splncs04.bst` into the folder.
- Two changes are in `main.tex`, both agreed by Ezra on Nov 23: a paragraph on splitting long sections at the end of Section 2.3, and a sentence on how questions are written in Section 2.6. Nothing was written into the paper since.
- Ezra's rule: be critical of every claim in the paper. A claim stays only if a real source says it (read the source again, do not trust memory of it) or a result of this project shows it. Memory note `check-paper-claims`.
- Before writing any paper text, read the memory note on Ezra's writing style. The paper voice is medium to long chained sentences, not the short sentences of these replies. Always show before and after, and edit only after Ezra agrees.
- `docs/PROPOSAL-CHANGES.md` has 40 rows. Wording is agreed for rows 13 and 19 only. Row 16 was shown twice and is not agreed. Rows 25, 26, 33, 34, 35, 36, 38, 39 and 40 have draft wording or a plan for it and wait for the sitting. New wording goes into the log for the one sitting. Ezra does not want to be asked row by row.
- The story of the results so far, for the discussion: the program finds every numbered reference (18 of 18) at a precision of 72%, and a third of the implicit ones that point to one section (4 of 12). More than half of the implicit references point to a whole document. Term mentions are the largest group. The handbook has few links per chunk (22 real links over 165 chunks, against 49 over 63 articles in Laksono and Rijati). Ezra's professor said a result that is not better is fine, as long as the paper explains it.
- Material for the paper is in section 8.

- Dates that do not move: Dec 1 informal progress report, Dec 4 final presentation and report.

How the main session works when a task comes back:
1. Read the task's entry in `docs/STATUS.md`, the output files, and the script.
2. Check every "Done when" line of the task in the plan against the real files. Run at least one check of its own that the task session did not run.
3. Say plainly what the result means for the project, good or bad.
4. Write Ezra's decisions into the plan (numbered, under "Decided") and log them in section 2 of this file.
5. Give the next step with the exact prompt for the next task session.

How to talk to Ezra (also in the memory notes):
- Plain words. No plan labels like "(b)", "the extractor" or "open decision 8" without saying what they are.
- Reply in this order: answer Ezra's points, what was written or changed, the next step, and last a short numbered list of what is needed from Ezra, each with a recommendation.
- Ask before every commit and every push, with the file list and the message.
- When Ezra asks for something, say first whether it can be done, then what it costs. Do not hand back a cheaper version as if the real one were not possible (memory note `say-possible-then-cost`).
- When Ezra says to get ready for a compact: follow the memory note `compact-readiness-routine`.

## 1. Waiting on Ezra

1. **Repo visibility.** The paper must have the GitHub link and the dataset link as footnotes. `CLAUDE.md` says the repo stays private. This has to be settled before Dec 4.
   - Ezra on Nov 16: not sure about making this repo visible. Maybe after everything Claude-related is stripped out. Not decided.
   - Thing to know: deleting files in a new commit does not remove them from the git history. `CLAUDE.md`, the plan and these notes would still be readable in the old commits of a public repo.
   - Simplest way to get a clean public link (main session's suggestion): near the end, make a second, new repo with only the final code, the data and a README, and put that link in the paper. This repo stays private. The other way is rewriting this repo's history, which is more work and easier to get wrong.
2. **Ask Ma'am Ambita about the gold list sweep.** Ezra is not sure an academic paper accepts an answer key that models drafted and checked. Ezra asks her before anything about it goes in the paper. Ezra's view: it should be fine if the method is scientific, which includes checking a large enough sample by hand, of the accepted items too.
   - Something to bring to her: the proposal already says a language model drafts the test questions and the researcher checks each one. The sweep is the same idea for the references.
   - If she says no: the recall number can be left out of the paper. The proposal only promises precision, which comes from Ezra's check of the extracted edges. The sweep would then be used only to help draft questions, which Ezra checks one by one anyway.
3. **Read the three prompt files in `rag/prompts/` once more before T2c.** They are the prompt text of the sweep: `reference_definition.md`, `reader_instructions.md`, `evaluator_instructions.md`. Ezra reviewed the first draft on Nov 19. The points from that review and from Nov 23 are all in.
4. **Sources for the sample size rule.** The hand check rule is decided (decision 17 in the plan). Ezra's point behind it: a fixed number like 15 is not enough if there are 200 items, so the size has to depend on the size of the group. Still to do, by the main session and before the paper is written: find the exact sources to cite for Cochran's formula and for the rule of three. Not needed from Ezra.
5. **How the multi-hop question groups are defined (for T5).** Not discussed with Ezra yet. The main session's view: a question belongs to the explicit or implicit group by the kind of reference in the gold list, not by whether the program found that reference. That way the test also includes links the program missed, which is what the second research question is about (links have to be found correctly before they can help).

6. **The 512-token limit.** Decided on Nov 23, decision 25 in the plan: split into pieces with overlap, for the search only. Ask Ezra before changing any part of it. What follows is the list of options as it was given to Ezra before the decision.
   - Leave it. Long sections are found by their first 512 tokens only, and the paper says so. No extra work.
   - Split long sections into pieces for the search only. Each piece keeps its section id, and a section's score is the score of its best piece. The chunks, the reference graph and the answer key stay per section. About an hour of work in the search step.
   - Use a search model with a longer limit. This changes a tool named in the proposal.
   - Leave out the two very long chunks (the Privacy Notice and the organization guidelines). This loses the reference from the guidelines to the fraternity rules.
   - Ezra's own idea (Nov 23, not final): split the very long chunks by token count and add a number to the id. Ezra will say when there is a decision.
7. Settled on Nov 23: no matching on Rule (chapter) titles, and the field stays. Decision 22 in the plan. On the same day the field was renamed to `chapter`, and `rule_set` to `document` (decision 24).
8. **What the `chapter` field (first called `rule`) is for**, since Ezra asked. A Rule is a chapter inside a document. Only the fraternity rules (8 Rules) and the hazing rules (4 Rules) have them, so the field is filled for 51 chunks and empty for the other 68. It is needed for the fraternity ids and for references like "Rule IV, Section 4". It is also the only label the 34 fraternity sections have, so it is shown to the sweep reader and to Ezra in the review file.
9. Settled on Nov 23: only the chunk text is embedded. Decision 23 in the plan.

## 2. Log of what was settled in the main session

Nov 16 evening:
- This repo's main session replaces the claude.ai planning chat. The plan in `docs/` is the master copy. Only the main session edits it, and only after Ezra decides something.
- Two kinds of session: the main session (planning, decisions, the paper, briefs, checking results) and task sessions (one plan task each). Rules are in `CLAUDE.md` under "Sessions".
- No git worktrees. The tasks run one after another, and `rag/.venv/` and `rag/.env` are not in git, so a worktree would not have them.
- Task sessions read `docs/STATUS.md` as well as the plan before they start.
- Ezra does not have to defend every line. Ezra has to be able to explain the main logic and the interesting parts. Ezra codes well and does not need hand-holding.
- Writing style rule added to `CLAUDE.md`: plain words, short sentences, no jargon, has to read like Ezra wrote it.
- The goal for the whole project: finish in the easiest and simplest way that still gives quality output. Anything the proposal does not promise or the rubric does not pay for is out by default.
- `CLAUDE.md` and the plan are tracked in git (commit `9a82558`, pushed).
- The report is due Dec 4, the same day as the final presentation.
- The two progress reports (Nov 24 and Dec 1) are informal. Ezra just tells Ma'am Ambita where the project is. No document.
- T1 also saves the similarity rank of conduct-2 and conduct-25 for each question.
- LaTeX is installed on Ezra's machine (`pdflatex` and `latexmk`).
- Main session findings are kept in this file so they survive a compact.
- The Jupyter notebook is added to T7: one notebook that runs the scripts and shows the tables and figures.
- The LaTeX source of the report goes in `paper/report/`. Why a subfolder: the `.tex` needs the LNCS class file, the bibliography style, the `.bib` and the figures next to it, and compiling adds build files (`.aux`, `.log`, `.bbl`). The subfolder keeps these apart from the proposal PDF, `guides/` and `references/`, and it can go into the final zip as it is. `CLAUDE.md` has the exception to the "paper/ is read-only" rule. The folder is not created yet. When it is, the build files should be added to `.gitignore`.
- The proposal is Ezra's own writing, written with assistance. It is an okay baseline for Ezra's writing voice. Ezra will still review everything that is written before it is submitted.

Nov 16, after T1 (commit `0a7e9ce`):
- The main session checked T1. All "Done when" checks hold: 28 chunks with ids conduct-1 to conduct-28, conduct-2 starts with "Specific Misconduct.", conduct-25 starts with "Sanctions", and the CSV files exist. An extra check of the font sizes on the conduct pages shows a clean split: 530 lines at 11 pt (body), 26 lines at 8 or 9 pt (footnotes), 2 lines at 18 pt (title).
- Ezra's four decisions after T1 are in the plan as decisions 11 to 14: the baseline is judged on the full index and questions are written like a student would ask, footnotes are removed, no hand edits to the data, and no bge query prefix.
- T1 result to remember: on the 28 conduct sections, the baseline already gets conduct-2 and conduct-25 in the top 3 for all 5 penalty questions. See risk 2 in section 6.

Nov 17:
- T2 is split into two sessions. T2a is the whole University Policies part (the conduct rules again plus the other documents). T2b is Academic Information and Support Services, then the full `chunks.json`. The main session checks T2a before T2b starts.
- T2b also runs the 5 penalty questions from T1 on the full index and saves the ranks (`outputs/t2_baseline_full.csv`). This is the check that decision 11 waits for.

Nov 19:
- State of things: T2a has not been run yet, so chunking is one day behind the plan. This is fine as long as T2a and T2b are done before Nov 25.
- The gold reference review has not started. It is not needed for T2a, T2b or the T3 code. It is needed by Nov 25, for drafting the multi-hop questions in T5 (one question per link marked Correct). It is also needed for the extractor's recall and for open decisions 4, 8, 9 and 10.
- Decided by Ezra: term mentions are not counted as references. They are counted separately, and the paper gives the rough count. This is decision 15 in the plan.
- Decided by Ezra: the gold reference list is redone with a model sweep. This is decision 16 in the plan, and the task is T2c. Chunking comes first. It is a script with API calls, not subagents. Sonnet 5.5 reads and Opus 5.5 evaluates, because Ezra wants the evaluator to be the stronger model and not the same model as the reader. The reader lists everything that might be a reference. Ezra checks samples by hand, of the accepted items too. The sweep is only the answer key. See section 3.
- On hold: saying in the paper that the Claude API was used for the gold list. Ezra consults Ma'am Ambita first. See section 1.
- The main session drafted `docs/reference-definition.md`, with real sentences from the handbook as examples. Ezra has not checked it yet.
- Decided by Ezra: the hand check rule for the sweep. All explicit and implicit records, a sample of term records sized by Cochran's formula, and 30 chunks read in full. This is decision 17 in the plan.
- T2a was started by Ezra in a task session on the evening of Nov 19.
- Decided by Ezra: the evaluator judges everything the reader outputs, term mentions too. Ezra is okay with the API cost. If the trial run on 5 chunks shows the full run costs too much, the fallback is Haiku 5.5 as reader and Sonnet 5.5 as evaluator. The stronger model still judges.
- Ezra wants findings and decisions logged in the repo so they can be looked up later. Where they go: decisions about the tasks go in the plan under "Decided", with a number. This section keeps a dated log of everything settled. Section 8 keeps material for the paper.

Nov 19, late evening:
- Ezra reviewed the first draft of `docs/reference-definition.md` and gave about 25 points. What Ezra decided is decision 18 in the plan. The file was rewritten as draft 2. It now has four parts: what a reference is (sent to both models), the reader's task, the evaluator's task, and the checks the script does by itself. The notes to Ezra that were in the old part 6 are gone from the file, because every word of parts 1 to 3 is now prompt text.
- Things that changed in the definition because of Ezra's points: a condition like "subject to" is judged by what comes after it, not by the words. If a section of the handbook is about it, it is a reference. The pointing words are described by what they do, with a list that says it is not complete. This also keeps the gold list independent of the phrases the reference-finding program looks for. If the gold list only had those phrases, recall would look better than it is.
- All 13 example sentences in draft 2 were checked by script: the 10 from the policies part are in the chunk named, and the 3 from Academic Information are in the PDF. Two examples of draft 1 were dropped because their source is in a text that T2a did not chunk.
- Explicit references with an odd target (conduct-25 gives "Sec. 18" for permanent disqualification, and Section 18 is headed "Finality of Decision"): the evaluator's rule is that the number decides. It says in its reason that the topic looks off, and Ezra sees it in the hand check.
- The main session checked T2a from the files. 112 chunks, no empty text, all ids unique, counts 28, 33, 34 and 17 as expected. Own checks that the task session did not run: the section numbers in every document and every fraternity Rule run from 1 with no gaps, no chunk has an uppercase "SECTION N." label inside its text, no chunk has page footer text, and the last chunk of each document ends at the end of its own section. The policies chunks are 19,665 tokens in total.
- T2b now also adds `page` (the printed page where the section starts) to every chunk, because the review file of the sweep shows it.

Nov 23:
- Ezra decided the four open points of the sweep (decision 19 in the plan): one row per target, the evaluator is not shown the reader's label, the reader gets the full text of every section while the evaluator gets only the source and the target, and the script also makes an HTML review page.
- The prompt text moved from `docs/reference-definition.md` to three files in `rag/prompts/`. The checks the script does by itself moved into task T2c in the plan. Two examples were added from the new whole-document chunks (a reference to another document, and a page reference), so the definition file has 15 examples, 12 of them with real ids and checked by script against the chunks.
- Slip by the main session: it deleted `docs/reference-definition.md` before the split was written, while the second draft was not committed. The file was restored from the session transcript and the diff matched. Lesson: chain a delete after the step that replaces the file, and keep uncommitted drafts short-lived.
- Ezra decided in the T2a session: parts with no numbered sections are one chunk each, with their title as the heading (decision 20). T2a now has 119 chunks. The main session checked them: unique ids, none empty, both references that were outside chunks are now inside one.
- New rule from Ezra: anything that differs from the proposal is raised and logged (decision 21). The log is `docs/PROPOSAL-CHANGES.md`, started with 15 rows. The rule is in `CLAUDE.md` for both kinds of session.
- Ezra's instruction on the 512-token limit: ask every time, never settle it. Saved in the memory notes and in open decision 3.
- Words to use with Ezra, now decision 24 in the plan: document, chapter, section, chunk. The chunk fields are `document` and `chapter`. Ezra sent the rename to the T2a session on Nov 23. When T2a is checked again, confirm that the fields are renamed and that nothing else in the chunks changed.
- The main session checked the rename in T2a on Nov 23. It ran the script in a scratch folder: it exits cleanly, and all four output files are byte for byte the same as the ones in the repo. The chunk fields are id, heading, part, document, chapter, text, tokens. 119 chunks, 51 with a chapter.
- Ezra wants the old word gone everywhere ("we are now shifting the term"). The main session changed "rule set" to "document" in the plan, `CLAUDE.md`, this file, the prompt files and the proposal log. The only places left are quotes of the proposal and the line in decision 24 that says what the old word was. `CLAUDE.md` now has the words, so every session uses them.
- Ezra reviews all the files before any commit, and the second chunking task (T2b) waits until after that (Nov 23).
- Ezra said on Nov 23 that they are juggling other projects and work and had lost the picture of the handbook's layout. The main session gave the layout as a tree: the handbook has parts, the University Policies part holds 11 documents, two of those have chapters, and a section is one chunk. Start from that picture when a term like "document" or "Rule" comes up again.
- Why the graph keeps both directions (Ezra asked): the link in the main example goes from conduct-25 (Sanctions) to conduct-2 (the misconduct list). A question about cheating finds conduct-2. From there the penalty section can only be reached by asking "which sections point to this one". That is the incoming direction. Laksono and Rijati found that this direction gave all of their gain.

Nov 24, after midnight:
- Ezra noticed while reviewing that some footnotes hold good information. The main session read all 15 footnotes of the University Policies part (`rag/outputs/t2a_footnotes.csv`). Three change what applies at UPV: cheating cases go straight to the SDT (conduct-25), sanctions are classified by the gravity of the offense (conduct-25), and autonomous units set up their own tribunals (conduct-4). Five give a name or say what a name means: the Director of Student Affairs is the comparable official, the Dean of Students is now the Director of Student Affairs, OSPS is now OSA, STFAP is now ST, and "SDT rules" means the conduct rules. Seven are approval history or amounts.
- This corrects an earlier line. The T1 notes, decision 12 and the proposal log said one footnote had real content. It is more than one. Row 1 of the proposal log is corrected.
- The main session's advice, given to Ezra: keep removing them (decision 12) and say it honestly in the paper with the counts. Reasons: the test is about which sections are found, and a footnote does not change which sections a question needs. Putting them back is risky, because three footnotes are printed inside the wrong section, and several contain section numbers that the reference-finding program would turn into wrong links. Not changed unless Ezra says so.
- Ezra agreed on Nov 24: footnotes stay out, because assigning them to the right chunk by rule is hard. Decision 12 stands. Ezra also asked whether chunks have to be made by a program at all. The main session's answer: keep it rule-based (the proposal promises splitting by pattern, the code is released, about 200 sections by hand is slow and cannot be rerun, and decision 13 says no hand edits). If a hand fix is ever truly needed, the accepted form is a small corrections file that the code applies and the paper reports, not edits in the output.

Nov 24, about 2 am (T2b came back):
- Ezra's choices in the T2b session are now decision 27 in the plan, with two lines added to decision 25 (a cut never falls inside a word, and scoring by the best piece stays although it lets the Privacy Notice into the top 5).
- The T2b session noted that the plan was wrong on one point: the six natural questions had already been run once on the 28 conduct sections, by Ezra, before T2b.
- Example 9 of the reference definition had its section described wrongly. The sentence "then they may apply for leave of absence (LOA) from the University" is in Classification of Students (`academic-5`), not in a section on studying abroad. Fixed when the ids were filled in.
- Ezra asked whether to give up on chunking by program. Decided the same night, decision 28: nothing is redone, the chunk file is the source of truth, the scripts are frozen, and hand corrections are allowed. Ezra's words: "its okay we can do hand edits to the chunk data now but not to our advantage you know like not because we want to make the results better".
- A mistake by the main session to learn from: rows 20 and 21 of the proposal log were written from the T2b session's notes without reading Section 2.3 of the paper. The paper already names run-in headings and Support Services subheadings. Both rows are corrected. Read the paper text before logging a difference.
- A thing to remember for T3: the feeling that the code is a pile of fixes for a handbook with no standard layout will come back there, and stronger. The difference is that the reference-finding program is the thing being tested (the second research question). Its misses are counted against the answer key and reported. So the way out there is a few general patterns and an honest count of what they miss, not fixes by hand and not a pattern for every odd case.

Nov 24, about 3:40 am (T2d came back):
- T2d passed every check of the main session (section 0). Ezra asked for it to be committed and pushed if good, with no attribution of any kind.
- Baseline after T2d: only the two drinking questions moved. The new `fraternity-preamble` chunk (the "Whereas" clauses on violence and "erring students") is 1st for the beer in the dorm question and 5th for the old drinking question, which pushes conduct-25 from 5 to 6 there. So plain search with 5 now has both sections for 5 of the 12 questions, not 6. The adding of the preambles was decided for completeness before this was known, and it is not undone because of a result (Ezra's rule).
- For T3: `hazing-nota-bene` brings the section numbers of RA 11053 into a chunk ("Sec. 2a", "Sec. 4", "Sec. 14"). They are outside-law references and must be skipped, like those in the Privacy Notice.
- Black is not in `rag/.venv`. The T2d session ran it from a throwaway environment. Nothing was added to `requirements.txt`.

Nov 24, about 4 am (settling the open points of T3 with Ezra). Finished the same hour: Ezra agreed to leave whole-document references out of the search, to add page references, and to skip the one reference to another document's section. It is decision 31 in the plan and rows 25 and 26 of the proposal log, and the T3 task has six new lines. The T3 prompt was given to Ezra. The paper wording for rows 25 and 26 was shown, and Ezra said to leave it for the sitting on the whole proposal log. The notes below are how it went:
- Ezra started T2e and T2c at the same time. The three second-opinion files will land flat in `rag/outputs/`. The main session offered to move them into `rag/outputs/second_opinion/` when the task comes back.
- References with more than one target ("Sections 3 and 4 hereof"): one edge per target. Ezra said this himself ("one node with many edges"). Agreed.
- Page references: Ezra is okay with adding them. Facts from a search of the 165 chunks: there is exactly one inside the corpus, "Please see the Updated List of Requirements on page 126" in soa-policies, which points to soa-requirements (starts on printed page 126). "page 6 of the minutes of the 946th BOR meeting" in special-power is an outside document and must not match.
- References across documents: exactly one, "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities..." in org-guidelines, which points to fraternity-VI-5. The main session's advice: do not add a pattern for one link, report it as a miss.
- References to a whole document: 9 source sections, 11 source-to-document pairs. "The SDT Rules" (the conduct rules) in fraternity-VII-1, VII-3, VII-4, hazing-14 and hazing-16. "The Revised Rules and Regulations" (the fraternity rules) in hazing-9, hazing-11 and hazing-13. soa-policies names three documents in one list. Ezra's idea: link the source to every chunk of that document and let the similarity score pick. The main session's view, put to Ezra: it works mechanically, but it makes about 300 edges next to about a dozen real section-to-section links, it gives every conduct section the same six extra neighbours that compete for the 3 slots, and most of these references name no particular section ("all other provisions of the SDT Rules remain in force"). Advice: leave them out of the search, count them from the answer key, say so in the paper. Not decided.
- The fuzzy threshold was explained to Ezra (the lowest spelling-match score, 0 to 100, at which a named rule is linked to a heading). Ezra picks the number during T3.

Nov 24, about 4:30 am (sync with the T2e and T2c sessions):
- Three sessions ran at once (T2e, T2c, T3) while the main session kept editing the plan. Each task session stayed out of the plan, and two of them asked Ezra to sync with the main session first. The T2e session committed its own files (`8083f2e`, `4a71159`) after showing Ezra the list each time.
- Ezra wanted to fix chunks by editing `chunks.json` and asked the T2e session why it was changing code. The session explained decision 28 (rules go into a chunker, one-off fixes into the corrections file). Ezra kept the code changes.
- Baseline after the T2e fixes (`rag/outputs/baseline.csv`), rank of conduct-2 and conduct-25: T1 cheating 2 and 1, T1 gambling 1 and 4, T1 knife 8 and 4, T1 drinking 1 and 6, T1 damaging 2 and 1, new cheating 2 and 1, new gambling 3 and 7, new knife 2 and 9, beer in the dorm 2 and 12, new damaging 3 and 1, new shabu 1 and 8, first shabu 23 and 28. Both in the top 5 for 5 of 12, both in the top 8 for 9 of 12. The reference search can only beat plain search with 8 on the new knife question and the beer question.
- A thing to say plainly in the paper and to Ezra: the rank of a long section is fragile. For the beer question conduct-25 was at 27, then 30, then 12, and the only changes were five new chunks and a few footnote marks dropped. Dropping the marks moved where conduct-25 is cut into pieces, so every piece got a new vector. No single question on a long section should carry a claim.
- The trial of the answer key gave hazing-14 to the whole conduct document as an implicit record, judged correct. That is how whole-document references show up in the key (decision 31).
- Ezra asked for output folders: `rag/outputs/gold/` and `rag/outputs/second_opinion/`. The plan paths are updated.

Nov 24, about 4:45 am:
- Ezra said yes to the full answer key run (about 8 to 15 dollars) and to high effort for both models, and will run the command himself: from inside `rag/`, `.venv/bin/python src/gold_sweep.py`. Things the main session told Ezra: the script saves nothing until the end, so a run that is stopped loses the calls already paid for, and it writes over the trial files in `rag/outputs/gold/`. Running it later with chunk ids would write over the full result with only those chunks.
- Push: Ezra said yes to pushing the two T2e commits. The T3 session had committed `957d497` ("T3: reference graph, 28 edges") a few minutes earlier, so the push carried three commits, not two. The main session told Ezra. Everything up to `957d497` is pushed.
- T3 came back while the sync was going on: 28 edges, 26 explicit and 2 implicit, threshold 90, the 7 Nota Bene edges kept (decision 34). 19 explicit edges look right. The main session rebuilt the graph in a scratch folder: same four files. A full check of the code and of the T3 "differs from the proposal" items is still owed. T3's entry in `docs/STATUS.md` is not committed.
- Ezra's reaction to only 2 implicit edges was strong. What holds: the main comparison runs on explicit links. The implicit question group comes from the answer key, not from what the program found, and is reported descriptively if it is small. The form-reference fallback (plan, open decision 7) is triggered on paper. Not discussed with the main session yet. Bring it up.
- Ezra was surprised that academic-21 (Scholastic Delinquency) is one sentence. The main session explained why and offered a fix: move the three general paragraphs from the end of academic-25 into academic-21 with two rows in the corrections file. Waiting for Ezra's answer. It has to be settled before the full answer key run.

Nov 24, about 5 am:
- academic-21 and academic-25 stay as they are (Ezra: "ill just leave it honestly"). So the chunk file is final for the answer key run, and the graph needs no new build.
- The forms fallback is not being done now. Ezra's point, which is right: nothing has been tested yet, and the explicit links can be tested as they are. Open decision 7 in the plan says so. Do not raise it again before the first full results.
- The main session read the T3 code. It is clean. The four "differs from the proposal" items of T3 are rows 29 to 32 of the proposal log (32 rows in all).
- Real graph for the test: 19 explicit and 2 implicit edges that look right, from 15 sections to 17, plus 7 wrong ones from the Nota Bene. T4 uses the graph as the program found it.
- Next for Ezra: run the full answer key (`.venv/bin/python src/gold_sweep.py` inside `rag/`), start T4, and fill the `correct` column of `rag/data/edges_checked.csv` (28 rows, the 7 Nota Bene rows are "no").

Nov 24, about noon:
- The full answer key run, the reference graph and the three ways of searching (`rag/src/retrieve.py`, output `rag/outputs/retrieval.csv`) are all back. Ezra is reviewing the code and the outputs himself. The main session has read the three STATUS.md entries, `retrieve.py` and `retrieval.csv`. A full check of T4 against its "Done when" lines by the main session is still owed. One own check so far: the sections added by the reference search were counted again in a scratch script and agree with `retrieval.csv` for the questions looked at.
- Answer key, full run: 165 chunks read, 154 records from 80 chunks (92 term, 38 implicit, 24 explicit), about 4.16 dollars. Ezra's check is 64 explicit or implicit records, a sample of 47 term records, and 30 chunks to read in full. Ezra's choice: academic-21 "subject to the following minimum standards" counts as four explicit links (academic-22 to academic-25).
- Ezra's finding on long sections (Nov 24): the graph is per section, but the search matches on pieces. So when one piece of a long section gets it into the top 5, the links named in its other pieces are followed too. The main session measured it. Only 3 long sections have outgoing links in the graph: conduct-25 (4 pieces: pieces 1 and 2 name only Section 2, piece 3 names Sections 2, 18 and 20, piece 4 names none), soa-policies (both pieces name the target) and hazing-nota-bene (the 7 wrong links). On the 12 baseline questions, 4 had a section added through conduct-25 that the matching piece does not name (both cheating questions, the first gambling question, the first knife question, where piece 4 matched and conduct-2 and conduct-20 came in). The other way round: in the beer in the dorm question conduct-25 is added because it refers to conduct-2, and its best piece is piece 4, which names no section.
  - The main session's view, given to Ezra: keep the links per section. The result is the whole section, so the reference is in what is returned. A short section can also match on one sentence and have its reference in another, so the split only makes this visible. A rule per piece would depend on where the 510-token cut falls. It should be one sentence in the paper. Waiting for Ezra's answer. Any change here touches decision 25, so ask Ezra first.
  - What it also shows: a followed link does not have to be about the question. For the cheating question the 3 slots got conduct-20 (Action by the President or the Chancellor) and conduct-18 (Finality of Decision), which conduct-25 names once, in a sentence about the Dean's penalties. With few linked sections there is little competition for the 3 slots. This is what the comparison with plain search with 8 measures. Material for the error analysis.
- The introduction example can be raised now (memory note `pending-intro-example-change`): for the beer in the dorm question the reference search returns conduct-2 and conduct-25, and plain search with 8 returns only conduct-2 (T4's worked example).
- Ezra's answer on the long sections: keep the links per section and note it in the paper. This is decision 35 and row 33 of the proposal log (33 rows now). The main session showed wording for the end of the paragraph on long sections in Section 2.3 of `paper/report/main.tex`. Ezra then said to leave the wording for the sitting on the whole log, so the draft is kept in row 33 and `main.tex` is not touched.

Nov 24, afternoon. Ezra's adviser saw the project:
- She likes it and wants Ezra to present it at a conference. No conference or date named yet.
- Her one point, which she called a nice-to-have and not a need: the chunking is written for this handbook only. She wants the paper to let another reader see how to use the method on their own corpus, and asked if the chunking could be done by a program that is not tied to this data. Ezra thinks it can be future work.
- Ezra's own idea from the talk: the reference finding should be something another person can change for their corpus, for example a list of patterns in one place, so the whole system can be reused.
- The main session's view, given to Ezra and not decided: (1) the method already has a general part (one chunk per section, a graph of references, the three ways of searching) and two parts that any corpus must supply (where a section starts, what a reference looks like and which section it points to). The paper should say this plainly, with the rules of a chunk (decision 29) as the general recipe. (2) A chunker for any PDF is its own research problem. This handbook alone needed six layouts, and decision 28 came from trying one general script. Future work. (3) The reference patterns are already constants at the top of `references/explicit.py` and `references/implicit.py`. What ties them to the handbook is the step that turns "Section 2" into an id. Pulling the patterns and that step into one file for the handbook is a small change that must give the same 28 edges. Recommended after the test results are in, not before. (4) "Works on other data" is a claim nobody has tested until a second corpus is run. The paper can say the method is built to be moved, not that it was moved.
- Nothing in the plan changed. Waiting for Ezra's choices.
- Ezra's answers on the adviser's feedback: yes to the paper framing (decision 36, row 34), yes to one handbook file for the reference patterns with the pointing phrases of the fuzzy matching in it, after the results (decision 37, task T8 in the plan). Ezra is not sure about going to a conference. New rule from Ezra: be critical of every claim in the paper (section 0, the paper; memory note `check-paper-claims`). The proposal log has 34 rows now.
- The main session's own check of T4 is done: the three results worked out again in a scratch script agree with `retrieval.csv` on all 12 questions. The answer key file has 154 records, 64 plus 47 in Ezra's check, and 30 chunks to read. No comments in `retrieve.py` or `gold_sweep.py`.
- Ezra asked for the compact routine. Section 0 was rewritten.
- Ezra's professor, told by Ezra on Nov 24: it is fine if the reference search does not come out better. That is then the result, and the paper has to explain it. So the project does not hang on a win, and the error analysis matters as much as the numbers.
- Where the schedule stands on Nov 24: the building is about a day ahead of the plan (T3 and T4 were planned for Nov 25). What decides the date now is Ezra's own work: the answer key hand check (it blocks the test questions), checking the 40 questions, the paper presentation on Nov 26 and 27, and the paper.

Nov 25:
- Ezra asked whether the main session knew that Laksono and Rijati use BM25. Checked against the PDF again on Nov 25: their baseline is a hybrid search, BM25 keyword search plus embedding search joined by Reciprocal Rank Fusion (k = 60), top 10. BM25 alone and embeddings alone are two extra rows in their Table II, there to show why they picked the hybrid. All three of their conditions sit on the hybrid.
- This project searches by embeddings only. The proposal never mentions BM25 or a hybrid, so nothing differs from the proposal. But `main.tex` does not say that the baseline here is a different kind of search than theirs. That is a gap, and a likely question at the defense. Logged as row 35 of the proposal log with draft wording, for the sitting. Hybrid search stays on the CUT list. Ezra has not decided anything on this yet.

Nov 28:
- Ezra decided: embeddings only, and the paper says how that differs from Laksono and Rijati. Decision 38 in the plan. Row 35 of the proposal log has the draft wording for the sitting.
- Ezra asked for the two hand checks as a page that works on a phone. Built and published by the main session: the artifact "Handbook Hand Check", https://claude.ai/artifact/7JUN9DK6abP6s24nqS1pNL. Decision 39 in the plan.
  - Three tabs: Links (the 28 edges), Answer key (the 111 records in Ezra's check) and Chunks to read (the 30). Answers save in the artifact's own store as Ezra taps, in three collections: `edges` (id is source, two underscores, target; field `correct`), `records` (id is the row number; fields `label`, `target_ok`, `right_target`, `note`) and `chunks` (id is the chunk id; fields `result`, `note`).
  - The page files are in the session scratch folder, not in the repo: `handbook-hand-check.html`, `data.json` and `build_data.py`, which builds the data file from the two CSV files and `chunks.json`. If the scratch folder is gone, read the page back from the artifact link.
  - What the main session checked: the script parses, and one test answer was written to the store, read back and deleted. Not checked: how the page looks on a real phone. Ezra is the first to open it.
  - When Ezra is done: read the three collections from the artifact, write the `correct` column of `rag/data/edges_checked.csv` and the file `rag/data/gold_references.csv`, and show Ezra both before any commit. The columns of `gold_references.csv` are not settled yet.
- Later on Nov 28, Ezra did the Links tab and 8 answer key records, then raised two worries. Nothing is decided yet.
  - Worry 1: 28 links is very few. Facts: 21 are real, over 165 chunks. Laksono and Rijati had 49 over 63 articles. So the handbook has far fewer links per chunk than their law.
  - Worry 2: "implicit" is not well defined, the fuzzy matching only finds what still feels explicit, and the real implicit links need the context to be understood. Ezra wants to scope down to explicit only.
  - What the proposal says: implicit references are in it on purpose (the reference graph "from both the explicit section references and the implicit topic references", the second research question, the three question groups, the count of implicit edges). Its definition is narrow: a reference "through a term or topic defined somewhere else", with "the rules on Dismissal" as the example and patterns plus fuzzy matching to headings as the method. So what is built is what the proposal describes.
  - Counts from the answer key as the models left it (Ezra's check is not done, so these are not final): 25 explicit links, the program found 19. Of the 6 it missed, 4 are academic-21 "the following minimum standards", 1 points to its own section, 1 is the known cross-document one. 30 implicit links: 14 point to a whole document or to no section that can be named, 16 point to one section, and the program found 2 of those 16.
  - The main session's view, given to Ezra: do not drop implicit. Keep the system as it is and report this as the answer to the second research question: the implicit references a pattern and a heading match can resolve are rare here, and the rest need the sentence to be understood or point to a whole document. That fits the proposal's own hypothesis ("these links must first be resolved correctly") and the professor's word that a result that is not better is fine. The paper then needs a sharper definition and the breakdown above.
  - Problem found: Ezra marked all 28 links "yes", also the 7 from `hazing-nota-bene`, which are section numbers of RA 11053 and were to be marked wrong (decision 34). Raised with Ezra. Nothing was written to `edges_checked.csv`.
  - Ezra marked rows 13 to 16 (academic-21, "the following minimum standards") as implicit. On Nov 24 his choice was explicit. To settle together with the definition, before he goes on with the Answer key tab.
- Nov 28, later still. Ezra asked how explicit and implicit are defined at all, since "the rules on Dismissal" feels explicit to him. The main session read the two source papers again for this. Nothing is decided yet.
  - Prior et al. (the German law paper, the proposal's source for the definition): "Explicit references name the target provision directly, as in § 437 BGB" and "Implicit references invoke a target provision through legal terminology rather than by citation. For instance, a reference to \"consumer\" presupposes the legal definition in § 13 BGB without naming it." Their example of implicit is what this project calls a term mention.
  - Sannier et al.: "If a cross reference is defined using the alphanumeric labels of the legal text, it is called explicit" and "an implicit cross reference is referred to via the use of adjectives, adverbs, or anaphors", with the examples "this section" and "the following paragraphs". They also have "unspecific" ones, such as "the above provision", that cannot be tied to one element.
  - So both papers agree on explicit (the number is given) and differ on implicit. In neither is "the rules on Dismissal" explicit. Proposed to Ezra as the rule for the paper: explicit gives the section's number, implicit sends the reader to another section without the number. Kinds of implicit in the handbook: by heading name (the 2 fuzzy links), by position ("the preceding rule", "the following minimum standards", "as provided below"), by the name of a whole document ("the SDT Rules"), and by meaning only.
  - What this would change if Ezra agrees: the 2 links found by "the preceding rule" and "the preceding section" (academic-24 to academic-23, fraternity-I-2 to fraternity-I-1) are labelled explicit now and would be implicit. The project's own definition file calls a position an address, so it would need the same change. Rows 13 to 16 would be implicit by position, as Ezra marked them.
  - Links by pattern today: 23 by section number (7 of them the wrong ones from the hazing note), 2 by "the preceding", 1 by "page 126", 2 by a pointing phrase and a heading match.
  - Correction of what the main session said earlier that day about adding patterns: it is normal to write patterns by reading the corpus. Sannier et al. did, and then tested them on other texts. Laksono and Rijati only say the references were found "via regular expressions" and do not list the patterns. The real limits are that recall measured on the same answer key the patterns were fitted to has to be reported as such, and that the gain is small: about 3 or 4 more links can be reached by a pattern, the rest need the meaning or point to a whole document.
  - The 7 links of the hazing note, explained to Ezra with the text: the note lists highlights of RA 11053 and its "(Sec. 14)" is on penalties, while hazing-14 is "Continuing Applicability of SDT Rules". "(Sec. 2a)" and hazing-2 are both on the definition of hazing, which is why the link looked right on the page.
- Nov 28, evening. Ezra agreed to the rule (explicit gives the number, the rest is implicit), asked for the 7 hazing note links to be set to "No", and said patterns may be added. Decisions 40 and 41 in the plan, and the new task T3b.
  - The main session set the 7 answers to "no" on the page (Ezra asked), wrote all 28 answers into `rag/data/edges_checked.csv` (21 yes, 7 no) and ran `src/build_graph.py`: precision 21 of 28 (75.0%), explicit 19 of 26, implicit 2 of 2. The files in `outputs/references/` did not change. After T3b the split will be explicit 17 of 24 and implicit 4 of 4, plus one new link to check.
  - The Links tab is done, so the every-reply reminder about the 28 links stops. What still waits on Ezra is the Answer key tab (8 of 111 done on Nov 28) and the 30 chunks to read.
  - Scratch test for decision 41: 18 more pointing phrases with the same heading match gave 190 candidates. Above a score of 75 the only new ones were "under review" to ash-31 "Review" (wrong) and "under the ASH Hearing Committee" to ash-20 (a term mention). So more phrases do not add links. The heading match is not what limits the implicit links; the handbook just rarely names a heading.
  - How a reference is resolved, since Ezra asked: a section number is looked up only inside the document of the sentence (and inside the same Rule in the fraternity rules, unless a Rule is named). There is no handbook-wide lookup for numbers. "The preceding" takes the chunk before it, if it is in the same document. A page number links only if exactly one chunk starts on that page. The heading match is the one handbook-wide step: the topic is compared to every heading and the best one wins, with no preference for the same document. Three headings exist twice (Definitions, Coverage, Effectivity). Neither of the 2 links touches them.
  - Not settled: whether the paper needs a sentence on when the patterns were written. The main session's view: one sentence in the limits that recall is measured on the same handbook the patterns were written for. That is true of all the patterns, old and new.
  - Ezra asked whether this is on the list for the sitting. It was not. Added the same evening: rows 36 (the sharper rule, with a draft of the definition), 37 (the four kinds of implicit as the answer to the second research question) and 38 (a number that names another handbook document is followed). Row 26 points to row 38. The proposal itself lists "the preceding section" as an explicit example, so row 36 is a real difference.
  - Schedule on Nov 28: the test questions have not started and the deadline is Dec 4. The 64 explicit and implicit records of the Answer key tab are what the questions wait on.
- Nov 28, night. T3b came back and the main session checked it. All "Done when" lines hold.
  - The graph has 29 links, 25 explicit and 4 implicit. Against the committed `edges.csv`: one link added (org-guidelines to fraternity-VI-5), none removed, and the only other change is the type of the 2 "the preceding" links. `unlinked_references.csv` has 8 rows.
  - `data/edges_checked.csv` has 29 rows: Ezra's 21 yes and 7 no are all still there, and the new link is empty.
  - The main session's own checks: it compared the new graph with the committed one column by column, ran `build_graph.py` and `retrieve.py` again and got the same five output files byte for byte, and read the new link in the text. The guidelines say recent pictures are required "pursuant to Rule VI, Section 5", and fraternity-VI-5 is the section that requires the list of members with recent pictures. So the link reads as correct, but the answer is Ezra's.
  - Precision now: 21 of 28 checked (75.0%), explicit 17 of 24, implicit 4 of 4, 1 not checked. If Ezra says yes to the new one: 22 of 29 (75.9%), explicit 18 of 25.
  - `retrieval.csv` did not change for any of the 12 baseline questions.
  - The task session also changed the type of the 2 "preceding" rows in `edges_checked.csv`, which the brief did not ask for. It is right: the file would otherwise disagree with the graph.
  - The check page already has the 29 links: the T3b task session republished it with a new data file and one changed line of text ("Link 10 ... is new since Nov 28"). The brief did not ask for that. The main session read the live page and its data file: the 29 links match the graph, and the 28 answers in the store are untouched. The new link shows up under "To do" on the Links tab. The main session's own republish was refused as out of date and was not needed. Its local copy of the page now matches the live one.
- Nov 28, late. Ezra asked to make Scholastic Delinquency one chunk (academic-21 to academic-25), because rows 13 to 16 of the answer key link the heading chunk to its own four rules. Nothing is changed yet. What the main session found and told Ezra:
  - The split is on purpose. The run-in rule (decision 27) makes Warning, Probation, Dismissal and Permanent Disqualification sections of their own, and the proposal says the Academic Information rules "are organized under run-in headings". T2b built it, T2d moved it into `chunkers/academic.py`. On Nov 24 Ezra chose to leave academic-21 (heading and one sentence, 34 tokens) as it is.
  - What a merge would cost: 2 of the 4 implicit links are inside these five chunks (Dismissal to Probation by "the preceding rule", Permanent Disqualification to Dismissal by "the rules on Dismissal"). In one chunk they point inside their own section and stop being references. "The rules on Dismissal" is the proposal's own example of an implicit reference. Also: 165 chunks become 161, academic-26 to academic-32 get new ids, the merged chunk is 807 tokens and gets split for the search, 9 answer key records touch the five, and 5 of the 12 baseline questions return one of them, so the index, the graph, the search results and the link file are all redone.
  - The main session's advice: keep the chunks, and mark rows 13 to 16 "Not a reference". The sentence "subject to the following minimum standards:" is a heading introducing its own parts, which is the structure of the document and not a cross-reference. No other document's opening chunk is linked to its sections either. That removes what bothered Ezra with no rework. The stub chunk stays a known limit.
  - Ezra agreed: the five chunks stay, rows 13 to 16 are "Not a reference", and he sets them on the page himself. Decision 42 in the plan. This replaces his Nov 24 choice to count them as four explicit links (lines 21 and 213 of this file still state the old choice as it was then). He asked that the limit goes in the paper: row 39 of the proposal log, with draft wording for the sitting.
- Nov 28, last. Ezra asked whether a term mention is then also implicit, and said the paper should carry more limits and future work, and should describe the answer key pipeline.
  - On terms: by the German law paper, yes. Its example of implicit is a term ("consumer"). This study keeps the narrower use (decision 15): a term mention does not send the reader anywhere, so it is counted and not put in the graph. Row 8 of the proposal log now says the paper must state this plainly.
  - On limits and future work: row 40 of the proposal log (40 rows now).
  - On describing the answer key pipeline: the main session's view is yes. A recall number cannot be reported without saying where the answer key came from, so the only other choice is to drop recall. Row 10 is still open: Ezra wanted to ask Ma'am Ambita first (section 1, point 2). The Dec 1 progress report is the place to ask.
  - Ezra decided it himself the same night: the paper describes the answer key pipeline, with its limits. Decision 43 in the plan, row 10 of the proposal log. Section 1, point 2 of this file is settled by it.
  - Ezra asked how many chunks there are and where to read them all. 165 (32 Academic Information, 9 Support Services, 124 University Policies), in `rag/outputs/chunks.json`. The check page got a fourth tab, "All chunks": every chunk in printed order, a search over id, heading and text, a filter by part, and for an opened chunk its links in and out. The data file of the page now also carries `part` and `tokens`. Checked: the script parses. Not seen on a phone by the main session.
- Nov 28, after that. Ezra said implicit and term are still hazy, that "context needed" cannot be defended, and asked for a strict definition of all three. He also leaned towards calling term mentions implicit and discussing them as future work (a graph with all of them may add only noise). Proposed by the main session and confirmed by Ezra the same night (decision 44):
  - The test, by the words of the sentence only. (1) A number of the target is given: explicit. (2) No number, but the sentence points to a text: it has a word for a text or a place in it (rule, rules, provision, section, Code, guidelines, regulations, "as provided", "as defined in", preceding, following, foregoing, below, herein): implicit. (3) No number and no word for a text, it only uses a concept that another section is about (its heading or what it defines): term. (4) Otherwise not a reference.
  - In short: explicit and implicit refer to a text, with or without its number. A term refers to a thing, and some text happens to be about that thing.
  - This drops the fourth kind of implicit from decision 40 ("only by understanding the sentence"). Such a sentence is a term under the test, or not a reference.
  - How the test sits with the models' labels (answer key as the models left it): 26 of the 31 implicit records have a text word in the quote, and 5 of the 92 term records do. The 5 implicit ones without a text word are rows 3, 8, 98, 115 and 147, the ones that need the meaning.
  - Naming for the paper, proposed: keep the three labels for counting. Say that in the wide sense of the German law paper a term mention is an implicit reference too, give the shares, and say term mentions are not put in the graph. That a graph with all term mentions would add noise is an expectation and not a result, and goes under future work.
  - Ezra's answers so far that the test would change: row 8 ("subject to validation") and row 20 ("the grade of 4 is automatically changed to 5") from implicit to term, row 3 ("on the same basis as new transfer students") from implicit to term.
  - The check page got the test on its answer buttons and in the text of the Answer key tab.
  - Ezra said yes to the test ("pointing words basically for both explicit and implicit"). Decision 44 in the plan. Rows 8, 36 and 37 of the proposal log were updated. Still for Ezra on the page: rows 3, 8 and 20 to term, rows 13 to 16 are already "Not a reference".
- Nov 28, end of the day. Ezra finished all three checks on the page and gave the commit OK.
  - Committed as `43fce13` ("Answer key run, the three ways of searching, the link check and the sharper rule for references"), 16 files. Not pushed. The push still needs its own OK.
  - The page's store: 29 of 29 links (22 yes, 7 no; link 10 is yes), 111 of 111 records, 30 of 30 chunks read with "nothing missed" on every one.
  - Written from the store by the main session, with the scratch script `write_answers.py` (in the session scratch folder with the page files), and NOT committed, because Ezra should look first: `rag/data/edges_checked.csv` (link 10), `rag/outputs/gold/gold_review.csv` (the columns `ezra_verdict` and `ezra_note`, 111 rows), `rag/outputs/gold/gold_review.html` (one line "Ezra: ..." per checked record), and two new files, `rag/data/gold_references.csv` (all 154 records: row, source, target, label, checked, models_label, models_target, quote, note; the final label and target are Ezra's where checked is yes) and `rag/data/gold_sections_read.csv` (the 30 chunks: id, result, note).
  - Precision with all 29 links checked: 22 of 29 (75.9%), explicit 18 of 25 (72.0%), implicit 4 of 4.
  - Ezra's labels on the 111 records: 21 explicit, 30 implicit, 53 term, 7 not a reference. The 47 of the term sample are all term with the right target. He changed the models' label on 12 records: 5 explicit to not a reference (rows 13 to 16 and 83), 3 implicit to term, 3 explicit to implicit ("the preceding", "under this rule"), 1 implicit to not a reference.
  - Recall as the answers stand (not final, see the next point): explicit 18 links, all 18 found by the program. Implicit 28 links: 15 point to a whole document or are unknown, 13 point to one section, and the program found 4 of the 13.
  - The main session's critical read of the answers, given to Ezra. No sign of a wrong tap on any explicit record, and he did use the whole-document option (rows 42, 46 and 125). To look at again: row 147 is implicit while row 123, the same sentence in the fraternity rules, is term (by the test both are term). Row 98 "under the informal procedure" is implicit but has no word for a text (term by the test). Row 111 is left unknown while his note says the fraternity rules as a whole, and rows 42 and 125 with "these rules" got the whole document. Row 125 "as defined in these rules" got the whole document while row 58 "as defined by this Code" got the defining section. Rows 13 and 14 carry old notes ("Unknown", "Group"). Row 105 has a stray right target that is ignored. His note on row 55 (maximum residence) is already record 56.
  - If rows 98 and 147 become term: implicit 26 links, 11 to one section, 4 found.
  - Ezra's worry in the note on row 122 (a link to a whole document would connect one chunk to every chunk of it) is already settled by decision 31: such a reference is counted and never made a link.
  - Ezra thinks of running the two models again with prompts that carry the new definition. The main session's view: not the reader, since the definition changes labels and not which sentences are candidates, and his read of 30 chunks found nothing missed. If anything, only the evaluator on the same 154 records, as a second opinion on labels, and not before the test questions have started.
  - Ezra asked for a reading view of the handbook with the references marked, built by another session. The brief is in the plan as an optional tool task, before T8.
  - Next on the critical path: the three open points for the test questions (how a question gets its group, how many implicit questions, the final k), then T5.
- Nov 28, last entry. Ezra answered the flagged rows, and the main session changed them on the page for him: 147 and 98 to term, 111 to the fraternity rules as a whole, 125 back to its defining section (fraternity-I-1, like row 58), the notes of rows 13, 14 and 55 removed. Row 127 stays "Not a reference": Ezra's reason is that rows 46 and 111 can still be tied to a part of the handbook and 127 cannot.
  - The files were written again from the store. Final counts: 111 records are 21 explicit, 28 implicit, 55 term, 7 not a reference. Explicit: 18 links, all 18 found (recall 18 of 18). Implicit: 26 links, 14 to a whole document, 12 to one section, 4 found (recall 4 of 12). Ezra changed the models' label on 14 records. Row 37 of the proposal log has the list of the 8 missed implicit links.
  - Ezra on whole-document references: report them, and say as a caution for future work that linking them would connect nearly everything and may harm more than help. Added to row 25 of the proposal log, as an expectation and not a result.
  - Ezra agreed to a second opinion from the evaluator only. Task T2f in the plan. It needs a new definition file that Ezra has to OK before any paid call.
  - The reading view: Ezra wants the real PDF pages annotated, in a separate artifact, and was unhappy that the first brief left that out. The main session had said the repo does not know where a chunk sits on a page. That was wrong as a reason: PyMuPDF finds the phrases on the pages directly. Tested: 151 of 154 quotes found whole, 29 of 29 link words, 163 of 165 chunk starts, about 15 MB of page pictures. The brief in the plan was rewritten for the real pages. Its own store is seeded once from the check page, and after that the new artifact is where answers change.
- Nov 29. Ezra gave the push OK and the commit OK: `b5f8e9f` is pushed, with `43fce13` and `81b1853`. He said he ran the two task sessions (T2f and the annotated handbook) and asked for the compact routine. Nothing from either session was in the repo or in his artifact list when the main session looked. Section 0 was rewritten.

- Nov 29, after the compact. Both task sessions checked (see section 0). Ezra: row 11 is not a reference, row 129 stays term, rows 3 and 125 keep his targets. Committed and pushed as `f1eda5b`. Test questions decided (decisions 45, 46): equal single-hop and multi-hop, multi-hop grouped by the answer key into explicit, implicit and no link, grouping never by what the program found, the paper names the drafting model, 5 plus 3 for the main result, tokens and from-links counts reported. Ezra asked for other values of k and m as an ablation; that is on his CUT list, so it sits as open decision 13 until he lifts it. Rows 41 to 43 added to the proposal log (43 rows now). `retrieve.py` cannot run short of sections: the fill takes the next most similar ones, so every question gets 5 plus 3 as long as the handbook has 8 chunks.

- Nov 29, afternoon. T5 ran (session b6b56130): look-up of how students ask (six sources, in the STATUS entry, Ezra wants them cited), 74 candidates, check page "Question Check" https://claude.ai/artifact/B2tWA5ABMrmT1MseBPoY4o, Ezra's check 58 keep, 3 fix, 13 drop. Ezra did not like the result: every multi-hop question had exactly two sections, half were two asks glued with "and", and the same question came back across groups. The cause was the main session's own wording in decision 45 and the one-question-per-link brief. Decision 50 replaces it: groups are single-hop and multi-hop only, by the needed sections; questions are not drafted from links; needed sections come from a pass over all 165 sections per question; explicit against implicit is counted per needed section; forward-only and reverse-only rows join the side table. Task T5b is in the plan, and Ezra confirmed its three choices (keep the 28 single-hop questions, seed from sections that take part in a reference, Sonnet then Opus) and a budget of 40 dollars. Read from the Laksono PDF the same day: 20 single-hop, 20 multi-hop ("two or more mutually referencing articles"), of which 14 have at least one ground-truth pair joined in their graph and 6 have none; seven items revised; their five criteria for a complete answer leave out articles that are only thematically related. T5's files (`draft_questions.py`, `question_instructions.md`, `outputs/questions/`, the STATUS entry) were uncommitted when this was written. The schedule has no spare day left: T6 has to be built while Ezra checks the second round.

- Nov 29, evening. T6 is back and checked (commit `7e7ed0f`, made in the task session). `retrieve.py` no longer fills and takes k, m and the link direction; `evaluate.py`, `graph_recall.py`, `compare_settings.py` and `data/trial_questions.csv` are new; results go to `rag/outputs/results/`. Main session's checks: a rerun on the 12 trial questions gave byte-identical files; the two p-values match a hand count (6 untied, all one side, 2/64 = 0.0312; 2 untied, 0.5); SciPy 1.18.1 gives the exact p-value also with ties and zeros. Trial numbers, not results: plain 5 Recall 0.667, reference search 0.917, plain 8 0.833; incoming links only 0.875, outgoing only 0.708. Things to remember for T7: `evaluate.py` reads the group from the question file, so `data/questions.csv` must have single-hop exactly when one section is needed; `settings.csv` is for all questions only (one word to change for per group); the paper should say the test is exact and how many questions were untied (rows 51 and 52). The proposal log has 52 rows. T5b was stopped after its trial, waiting for Ezra.

## 3. The gold list sweep (decided Nov 19, decision 16, task T2c)

What was decided is in the plan. This section keeps how the idea started and what was discussed. Where the text below differs from the plan, the plan is right. Two things changed after the discussion: the models are Sonnet 5.5 as reader and Opus 5.5 as evaluator, and the paper wording is on hold.

Cost with the decided models, rough guess only: Sonnet 5.5 is $2 in and $10 out per million tokens, Opus 5.5 is $4 and $20 (Nov 2026). About 184 reader calls come to a few dollars. The evaluator's cost depends on how many records there are. If every term mention is judged, the total could reach 10 to 20 dollars. If only explicit and implicit records are judged, it stays at a few dollars. The trial run on 5 chunks in T2c gives real numbers before the full run.

Why: checking the list by reading everything is not sustainable for Ezra. The old list also has gaps. It was made in one read in a claude.ai chat, it saves references by heading and not by chunk id, sections with no candidate were not all read in full, and it lives in a claude.ai page and not in this repo.

Ezra's design:
- A reader (Haiku) looks at each section and lists the references it finds. Each one is a record with the source section id, the quoted text, the target section id, and a label: explicit, implicit or term.
- Each label has a clear definition and a few examples: a clean one, an unclear one, and a wrong one.
- An evaluator (Sonnet) gets the definition, the source section and the target section. It says if the reference is correct. If not, it says why.
- Ezra reviews what the evaluator does not accept.

The main session's view (given to Ezra on Nov 19):
- Worth doing, and better than the old review page. Every section gets read, the output has chunk ids, and the written definition is needed for the paper anyway.
- It cannot be the very next step. It reads sections by id, and the sections come from chunking (T2a and T2b). What can start now is the definition of a reference with its examples.
- Suggested changes:
  1. Make it a plain script that calls the Claude API once per section, not Claude Code subagents. The steps are fixed, so nothing needs an agent. A script is in the repo, the prompts and the model ids are fixed in it, and the paper can describe it.
  2. Cost is small either way. Rough estimate: about 184 reader calls and a few hundred evaluator calls, a few US dollars in total at Nov 2026 prices (Haiku 5.5 at $0.10 in and $0.50 out per million tokens, Sonnet 5.5 at $2 and $10). So the reader model should be picked for quality, not for price. The batch API is not worth the extra code at this size.
  3. The evaluator only catches wrong candidates. It never sees what the reader missed. So the reader should list anything that might be a reference, and Ezra reads a small random sample of sections in full (for example 15) to see what was missed.
  4. Ezra checks everything the evaluator did not accept, plus a random sample of what it accepted (for example 20). The paper then says: drafted by a model, checked by a second model, and N items checked by one person.
  5. The sweep makes the answer key only. The reference graph still comes from the regex and fuzzy matching program, as the proposal says. The proposal also says that reference expansion adds no LLM calls when building the index. Using the sweep's output as the graph would be a different study.
- What it does not replace: the proposal promises that Ezra checks every edge the program extracts. That stays. An extracted edge that is already confirmed in the gold list does not need a second check.
- What it changes: the API key is needed earlier than T5. The proposal lists the Claude API for drafting questions and demo answers, so the paper has to say it was also used to draft the gold list. The count of term mentions for the paper can come from the sweep, which is better than the unchecked 73.
- Ezra's answers (Nov 19): chunking first, yes. Script, yes. Draft the definition in a file, yes. Sampling, yes. Answer key only, yes. Different models with the stronger one judging. Paper wording on hold.

## 4. What the course requires

Taken from the two guides in `paper/guides/`. Those files are not in git and may go missing, so the important parts are copied here.

Final submission: one zip on Google Drive named `[group-x]-[surname1,surname2,surname3]-MP197.zip`. It contains:
- the report PDF, with the GitHub link of the code and the dataset
- a Jupyter notebook
- the LaTeX source, including the figures
- the presentation as ppt or pdf

The report:
- The Springer LNCS template is required (the same one as the proposal).
- GitHub code link as a footnote, dataset link as a footnote, author emails, and Ma'am Ambita as the last author.

Report rubric (100 points):

| Part | Points | What it asks for |
|---|---|---|
| Introduction | 15 | Problem and objectives (5). Related work (5). Hypotheses or expectations (5). |
| Methodology | 25 | Data and preprocessing (10): must include descriptive statistics and a visualization of the dataset, and describe the features. Model and implementation details (10). Evaluation metrics (5). |
| Results | 25 | Clear description of the results (10). Visualizations and tables (10). Analysis and interpretation (5). |
| Conclusion | 15 | Key findings (5). Implications and possible uses (5). Future work (5). |
| Overall | 20 | Clarity and organization (10). Language and style (5). Citations and references (5). |

Twenty points depend on figures and tables: the dataset visualization in Methodology and the visualizations in Results. Plan for at least a chart of section lengths, a chart or table of references per section, and a results chart per question group.

Final presentation (Dec 4, 10:00 am): 7 minutes at most, then 3 minutes of questions. 3 points off for every minute over. Graded on introduction, methodology with the metrics, results, conclusion, outline, visual aids, delivery, completeness, organization, answering questions, and time.

Paper presentation (Nov 27, 10:00 am, on Laksono and Rijati): 5 minutes, then 5 minutes of questions. The slides PDF is due 11:59 pm on Nov 26. The guide asks for a group of 3. Fifteen points are for a review of the paper:
1. Is the paper complete? What did they fail to discuss?
2. Was the methodology sound? Why or why not?
3. Does the methodology fit the objectives?

## 5. How (b) can beat (c), and when it cannot

This is the part of the design to understand best, because the main result depends on it. It assumes k = 5, m = 3, and that open decision 2 goes the proposed way (when there are fewer than 3 neighbours, the empty slots are filled with the next most similar sections).

- (a) returns the 5 most similar sections.
- (c) returns the 8 most similar sections.
- (b) returns the same 5 as (a), then up to 3 neighbours of those 5 from the reference graph, then fills what is left from ranks 6, 7 and 8.

So for one needed section:
- Rank 1 to 5: all three conditions get it. No difference.
- Rank 6 to 8: (c) gets it. (b) gets it only if it is one of the chosen neighbours or a slot is left for it. (b) can lose here, when three neighbours take the slots and push it out.
- Rank 9 or lower: (c) misses it. (b) gets it only if it is linked to one of the top 5 and is among the 3 most similar neighbours. This is the only case where (b) wins.

What follows from this:
- If the top 5 have no neighbours at all, (b) and (c) return the same 8 sections. The graph is small, so this will be true for most questions. Expect many ties. That is the "no effect on single-hop questions" hypothesis, and it also means the significance test runs on only a few questions that differ.
- The size of the effect depends on where the second needed section ranks. That is why T1 saves the rank of conduct-2 and conduct-25.

## 6. Risks, biggest first

1. **The explicit result may rest on one link.** Of about 50 "Section N" mentions in the handbook, about 13 are the same link (conduct Section 25 to Section 2), and there are only about a dozen distinct section-to-section links. The multi-hop explicit questions could end up being the same pair of sections asked many ways. What to do: spread the questions over as many different links as the gold list gives, and report how many different links the questions cover.
2. **No room to show an effect.** See section 5. If the second needed section already ranks in the top 8, the graph adds nothing.
   - T1 (Nov 16) gave the first signal, and it points this way. On the 28 conduct sections, conduct-2 and conduct-25 are both in the top 3 for all 5 penalty questions. So the main example of the proposal ("penalty for cheating" finds Section 2 but misses Section 25) did not happen here.
   - Why it is not final: the index had 28 sections, and Section 25 was the only one about penalties. The full handbook has other sections about penalties (the Anti-Sexual Harassment Code, the fraternity rules, the academic rules on dismissal), and they will compete with it. The rank can only stay the same or get worse.
   - Why it may hold anyway: every question asks for a "penalty", "punishment" or "suspension", and Section 25 is full of those words. Even "What happens to a student caught gambling on campus?", which has no penalty word, put Section 25 at rank 2.
   - Found by Ezra on Nov 23: Section 25 itself has the word "cheating" twice, in its first lines ("All cases involving cheating or dishonesty shall be investigated..."). So the cheating question is easy for two reasons, and it is a weak example for the paper (row 18 in the proposal log). For the other four acts the picture is cleaner. Section 25 has no "gambling", "knife" or "alcohol". It names those acts only as "Section 2 (e)" and so on. It still ranked 1 to 3, because it has "penal" 34 times and "suspen" 20 times, and every question asks for a penalty.
   - The questions are not bad. They are what a student would ask. The lesson is that a question asking for a penalty is close in meaning to the penalties section, with or without a reference. Wait for the run on the whole handbook before changing anything about the questions.
   - First case where the reference search wins, found by Ezra on Nov 23 and rerun by the main session with the same result. Question: "What will happen if i bring shabu in the university?" On the 28 conduct sections the 8 most similar are 26, 4, 2, 3, 21, 16, 1, 5, and Section 25 is at rank 11. Section 2 is found because it has the word "shabu" in its list of drugs. Section 25 has no drug word at all and names the act only by its Section 2 letter. Plain search with 8 misses Section 25. The search that follows references gets it, because Section 25 points to Section 2, which is in the top 5.
   - The same question with "illegal drugs" in place of "shabu" puts Section 25 at rank 2. So the win depends on one word. It is a real example and a good sign, not a result. It was also found by trying questions and looking at the outcome, so it cannot be used to pick the test questions.
   - Still to check: the same question on the whole handbook, where fraternity-I-1 also talks about banned substances.
   - Ezra's view, Nov 23: the five T1 questions are stiff and not how a student asks. The test questions should be more natural. A rule for what "natural" means has to be written down before the 40 questions are drafted (T5), so that nobody can say the questions were made to fit. Done the same night: decision 26 in the plan, agreed by Ezra as a first draft. Ezra also wants the baseline questions replaced by natural ones now. The main session proposed six, written without running any of them, and waits for Ezra's answer. Later the same night Ezra wrote the six questions himself (they are in the plan under T2b, word for word) and agreed to the sentence for Section 2.6 of the paper, which is now in `paper/report/main.tex`. The change to the introduction's cheating example is on hold until the run on the whole handbook, and pinned in the memory notes. Ezra also agreed that T2b runs the eleven questions twice, on the 28 conduct sections and on the whole handbook, so the effect of the splitting, of the bigger index and of the wording can each be seen.
   - Ezra ran his six natural questions on the 28 conduct sections late on Nov 23 (old setup, no splitting). `rag/outputs/t1_baseline.csv` now has 12 rows. For all six, both needed sections are in the top 5. Rank of conduct-2 and conduct-25: cheating 2 and 1, gambling 1 and 2, knife 1 and 2, beer in the dorm 1 and 5, damaging property 1 and 2, shabu (new wording, "got caught with bringing shabu inside school") 1 and 3. So natural wording did not open a gap on this small index, and the shabu win from the earlier wording (rank 11) did not carry over to the new wording. The questions stay as written (decision 26).
   - Why the small index is an easy test: the top 5 of 28 sections is 18% of everything there is to return. On the whole handbook, with about 200 sections, the top 5 is under 3%.
   - If the full index shows the same, the honest result for this link is "the baseline already finds both sections". That is a finding to report, and it differs from Laksono and Rijati, whose baseline got all needed articles for only half of their linked multi-hop questions. Lowering k would not change it, since both sections were in the top 3.
   - The whole handbook, run in T2b on Nov 24 (`rag/outputs/t2_baseline_full.csv`, 160 sections, long sections split). Twelve questions: the five from T1, Ezra's six natural ones, and Ezra's first shabu try. Rank of conduct-2 and conduct-25:
     - Both in the top 5 for 6 questions: the two cheating questions, the two damaging-property questions, and the T1 gambling and drinking questions.
     - conduct-2 in the top 5 and conduct-25 at rank 8 for 3 questions: Ezra's gambling, knife and new shabu questions. Plain search with 8 finds conduct-25 here, so the reference search can only tie.
     - T1 knife question: 8 and 6. Neither is in the top 5, both are in the top 8. The reference search has nothing to start from, so plain search with 8 wins this one.
     - Ezra's beer in the dorm question: 1 and 27. This is the only one of the twelve where the reference search can beat plain search with 8. It is not sure to. conduct-25 is added only if it is among the 3 most similar sections linked to the top 5, and fraternity-I-1 is also in that top 5 and may have many linked sections that rank higher. This is known only when the graph exists (T3).
     - Ezra's first shabu try: 22 and 40. Nothing finds either.
   - What it means: the bigger index did open a gap for plain search with 5 (6 of 12 miss conduct-25). Plain search with 8 closes most of it (10 of 12 have both). On this one link the reference search is at best level with plain search with 8. This is twelve questions on one link, picked partly by looking at results, so it is a sign and not a result. The 40 test questions cover many links.
   - What pushes conduct-25 down: the fraternity rules on misconduct (fraternity-I-1 and I-3), ash-18 (Preventive Suspension) and the Privacy Notice.
3. **Long sections.** bge-small reads only the first 512 tokens of a chunk. Anything after the limit is invisible to the search. T1: in the conduct rules only Section 25 is over the limit (1525 tokens, the model reads up to about sanction h), and Section 2 is fine at 373. Section 25 still ranked in the top 3 for gambling and damaging property, whose penalties are past the cut. Open decision 3 waits for the T2 length table, because the other parts are not chunked yet.
4. **Chunking the rest of the handbook (T2).** The PDF text is messy: run-in headings, subheadings, footnotes that land in the wrong section, and words that come out one per line. The plan already says to cut Support Services down first if this runs over.
5. **Ezra's hours.** Only Ezra can do the gold reference review (128 candidates), the check of every extracted edge, and the validation of about 40 questions. The week of Nov 24 to 27 also has the first progress report, the paper presentation slides, the paper presentation, and T3 to T5.
6. **Small samples.** Laksono and Rijati had 14 questions in their key group and did not reach significance (p = 0.059). The groups here will be about the same size or smaller. The plan already says small or null effects are reported as findings.

About implicit references: the gold list has 26 named-rule candidates, 7 of them likely. That helps the number of implicit questions. But the graph only has what the program extracts. Some targets cannot be found by matching headings, for example conduct Section 28 has no heading, and some references name a whole document. So more implicit references in the handbook does not mean the same number of implicit edges. T3 will show the real count.

## 7. Laksono and Rijati (2026): facts to reuse

The main session read this paper up to the first results table (Table II). The later parts (the extra ablation and the discussion) were not read in full, so check those before quoting them.

What they did:
- Corpus: one Indonesian law (UU ITE), 63 articles, one chunk per article, split by a pattern on the article heading.
- Retrieval: BM25 (with the Sastrawi stemmer) and dense retrieval (Qwen 0.6B embeddings, FAISS IndexFlatIP, normalized vectors so inner product equals cosine similarity), combined with Reciprocal Rank Fusion, k = 60.
- Graph: explicit article references found by regex, stored as two Python dictionaries. 49 directed edges from 26 chunks, reaching 27 different target articles. Article 27 is the most referenced, with 9 incoming references.
- Conditions: (a) top 10. (b) the same top 10, plus up to 5 graph neighbours added at the end with a fixed score of 0.5 and no re-ranking. (c) top 20.
- Questions: 40, drafted by Gemini 3.5 Flash and checked by one researcher, who revised 7 of them. 20 single-hop, 14 multi-hop with an edge, 6 multi-hop without an edge.
- Metrics: Recall, Full-Hit Rate, Wilcoxon signed-rank test, and rank-biserial correlation as effect size. Tests were run separately for each question group, for (a) vs (b) and (b) vs (c).
- Answers were generated with Llama 3.3 70B through Groq, only as a demo. Not graded.

What they found:

| Condition | Recall | Full-Hit Rate | Average chunks |
|---|---|---|---|
| BM25 only | 0.827 | 0.725 | 10.00 |
| Dense only | 0.879 | 0.775 | 10.00 |
| (a) RRF top 10 | 0.904 | 0.800 | 10.00 |
| (b) RRF + graph | 0.948 | 0.875 | 14.95 |
| (c) RRF top 20 | 0.910 | 0.800 | 20.00 |

- The gain was only in the multi-hop questions with an edge: Full-Hit Rate went from 0.500 to 0.714. No effect on single-hop questions or on multi-hop questions without an edge.
- The test on that group did not reach significance (r = 1.000, p = 0.059). They call the results suggestive, not conclusive.
- Reverse expansion (adding articles that refer to a retrieved article) gave all of the gain. Forward expansion alone gave none.

Weak points, useful for the review part of the paper presentation and for showing what this project does differently:
- (b) and (c) do not return the same number of chunks (14.95 against 20). This project makes them equal.
- Added chunks get a fixed score and are not ranked against each other. This project ranks them by the same similarity score.
- Only explicit references. This project adds implicit ones.
- A difference that is not a weak point of theirs: their three conditions sit on a hybrid search (BM25 plus embeddings, Reciprocal Rank Fusion). This project uses embeddings only. In their Table II the hybrid has Recall 0.904, embeddings alone 0.879 and BM25 alone 0.827 (read from the PDF on Nov 25). So the baseline here may be the weaker kind, and the results here show what references add on top of an embedding search only. Row 35 of the proposal log.
- One law, 63 articles, 40 questions, one validator, and no check of the text against the official version. They say themselves it is a proof of concept.
- Answer quality was not evaluated.

## 8. Material for the paper

Things worked out in the main session that can go into the paper. Each one says which part it is for.

### Using the method on another corpus (for the method, the limits and "future work"; decision 36)
- Same for any corpus: one chunk per section, the graph of references, the three ways of searching.
- Supplied per corpus: where a section starts, what a reference looks like, and which section a match points to. After task T8 the last two are one file.
- The rules of a chunk (decision 29) are the general recipe. The six chunking scripts are those rules applied to six layouts. Laksono and Rijati also split on a pattern for the article headings of their own law (check the paper again before writing this).
- Future work: a chunker for any document, and a run on a second corpus.
- Caution 1: "works on other data" is not tested. Say the method is built to be moved, not that it was moved.
- Caution 2: "policy documents benefit most" is not a result until the test has run. Before that, say only what kind of document the method is meant for.
- The fuzzy matching carries over only where sections have headings, and its three pointing phrases are English policy wording. It found 2 links here, so nothing can be claimed about how well it carries over.

### A local answer model (for the Conclusion, "implications and possible uses", 5 points)

Ezra's idea, Nov 23: the model that writes the answer could be a small one that runs on the same machine, so the whole thing is self-contained and could be deployed as an FAQ bot for the handbook. The reader and the evaluator of the answer key can stay Claude, because they run once, offline, and are not part of the system.

- Where things stand: the search part already runs locally (bge-small and FAISS on the CPU). Only the answer step calls an outside model. The proposal names Claude for it (Section 4), and the answers are a demo that is not graded.
- Main session's advice, given to Ezra: do not build it now. Nothing in the rubric pays for it, the chunking is behind, and it would be one more difference from the proposal. Keep the answer step as one small function that takes the question and the sections, so the model behind it can be swapped later with one change.
- Ezra agreed on Nov 23: parked.
- How to use it in the paper: one or two sentences under possible uses. The search needs no outside service, so with a small local model for the answer step the system could run on one machine as a handbook FAQ bot.
- If time is left after the numbers are locked (T7), it is about an hour of work. It needs Ezra's OK first, because it adds a tool that is not in the proposal.

### Term mentions as future work (for the Conclusion, "future work", 5 points)

Worked out with Ezra on Nov 19.

- What a term mention is: a section uses a term that another section explains, with nothing that points to it. The example in the plan is "apply for leave of absence". There is no section number and no phrase like "in accordance with" or "as provided in".
- Ezra's point: if these could be linked correctly, they could help the search that follows references. That is right. A correct link helps no matter what kind it is.
- Why they do not help in this study, two reasons:
  1. The program that finds references looks for a section number or a pointing phrase. A term mention has neither, so the link never gets into the reference graph, and the search has nothing to follow.
  2. They could be found by looking for any section's heading anywhere in another section's text. But headings like "Registration" or "Grades" appear all over the handbook, so most sections would be linked to many others. When nearly everything is linked, "the 3 most similar linked sections" is almost the same as "the next 3 most similar sections". The search that follows references then returns about the same sections as plain search with 8, and there is no difference left to measure. A link only helps when links are rare enough to mean something.
- How to say it as future work: find a way to link term mentions that keeps only the useful ones. For example, link a term only to the section that defines it, or only when the term is rare in the handbook.
- Also for the Methodology: the proposal defines an implicit reference as pointing "indirectly through a term or topic defined somewhere else". Read word for word, that covers term mentions. If they are left out, the paper has to say that an implicit reference in this study needs a pointing phrase.

Where the number 73 comes from: the plan's "Gold reference list" section. On Nov 16 a claude.ai session read the three handbook parts and listed 128 candidates, 73 of them term mentions. Nobody has checked this count. If the paper uses it, it should say "about 70, from a first read, not checked one by one".

## 9. Small things worth remembering

- Printed page N of the handbook is PDF index N + 4. (From T0, also in STATUS.md.)
- `get_text()` sometimes puts each word of a justified line on its own line. Join lines with spaces before any regex or fuzzy matching. (From T0.)
- The gold reference review page is the artifact linked in the plan. When the review is done, the CSV is saved as `rag/data/gold_references.csv`.
- In-text section references in the conduct rules (counted by the main session after T1): they are all in two sections. conduct-25 points to Section 2, Sec. 18 and Sec. 20. conduct-26 points to Section 2 and section 3. So the conduct rules give 5 different explicit links from 2 source sections. conduct-3 also has the named-rule reference to Section 28 from finding 4.
- Things the paper has to say, collected so far: footnotes were dropped and one had real content (decision 12). Two conduct sections have no heading (decision 13). No query prefix was used with bge (decision 14). langchain-community is pinned because it is no longer maintained (decision 5).
- A fair recall number needs the patterns to stay as agreed on Nov 16. If a pattern is added after seeing the gold list, the paper has to say so.
