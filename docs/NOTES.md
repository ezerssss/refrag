# Notes from the main session

This file keeps what the main session found or worked out, so it survives when the chat is compacted. The main session reads it at the start and adds to it as things come up.

Where things live:
- `docs/implementation-plan.md`: the tasks, the decisions, and the open decisions.
- `docs/STATUS.md`: what each task built and found.
- `docs/NOTES.md` (this file): everything else worth keeping. Course requirements, risks, things to watch, facts about the reference paper, and a log of what was decided in the main session.

If a note here turns into a decision about the tasks, it moves to the plan.

## 0. Where things stand (update this every time something changes)

Last updated: Nov 24, about 2 am, after the main session checked T2b.

What is done:
- T0 (repo), T1 (first search test on the 28 conduct sections) and T2a (University Policies chunked: 119 chunks) are done, committed and pushed. The last commit is `cdf473a` ("compacted"), by Ezra on Nov 24.
- T2b is done and checked by the main session, and it is NOT committed. Ezra said "not yet" to the commit in the T2b session. The files: `rag/src/t2b_chunk_all.py`, `rag/src/t2a_chunk_policies.py` (gained the page field), `rag/outputs/chunks.json`, `rag/outputs/chunks_policies.json`, `rag/outputs/t2_baseline_full.csv`, three `t2b_*.csv` files and `docs/STATUS.md`.
  - The whole handbook is 160 chunks: 32 Academic Information, 9 Support Services, 119 University Policies. 20 chunks are over 512 tokens, and the search index has 218 pieces.
  - The main session's checks: both scripts were run again in a scratch folder and all nine output files are the same, byte for byte. In the two new parts, the only words on the PDF pages that are in no chunk are the two part titles, the two footnotes and one raised footnote mark.
  - What the baseline showed is in section 6, risk 2, at the end.
- The three prompt examples that waited for Academic Information ids are filled in (`rag/prompts/reference_definition.md`, examples 7, 9 and 11). Each sentence was checked to be inside its chunk.

What is not committed: all of T2b (above), plus the main session's edits of Nov 24: the plan (decision 27, two lines added to decision 25, the T2c line), `docs/PROPOSAL-CHANGES.md` (rows 1 and 13 updated, rows 20 to 22 added), `rag/prompts/reference_definition.md` and this file. Ask Ezra before committing.

Open with Ezra since Nov 24, not decided:
- Ezra feels the chunking scripts have become too complex and wants to drop the programmatic way and keep the chunks in one file. The main session's advice: do not redo anything. Make `rag/outputs/chunks.json` the source of truth from now on. Keep the two scripts in the repo as the record of how the file was first made, and do not run or change them again. A chunk that does not match the handbook is fixed in the file itself, with one line in a corrections list, and never to make a search result better. This would change decision 13 (no hand edits) and needs one sentence in Section 2.3 of the paper. If Ezra says yes, write it as a decision in the plan and add a row to the proposal log.
- The introduction example (row 18 of the proposal log, pinned in the memory notes). The whole-handbook run is in, so this can be discussed now. Shabu is no longer the clean example. See risk 2.

What comes next, in order:
1. Ezra answers the chunk file question above, and says yes or no to the commit of T2b.
2. T2c, the answer key sweep, in a new task session. It starts with a trial on 5 chunks that shows Ezra the cost. It needs `ANTHROPIC_API_KEY` in `rag/.env`. The file exists since Nov 24 and git ignores it. The main session did not open it, so whether the key is in it is for Ezra to confirm. The prompt: `Do task T2c only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`
3. Ezra's hand check of the sweep (decision 17), then T3, the reference-finding program.

Decided on Nov 23 and 24 (all in the plan under "Decided"):
- 18 and 19: how the sweep is built. JSON answers, checks by code, one row per target, the evaluator does not see the reader's label or note, the reader gets every section's full text, the evaluator gets only the source and the target, an HTML review page, three prompt files in `rag/prompts/`.
- 20: documents with no numbered sections are one chunk each.
- 21: differences from the proposal are raised and logged in `docs/PROPOSAL-CHANGES.md`.
- 22: no matching on chapter titles. The chapter field stays.
- 23: only the chunk text is embedded.
- 24: the words document, chapter, section and chunk. The fields are `document` and `chapter`. "Rule set" is not used any more.
- 25: sections over 512 tokens are split into pieces for the search only, 50 tokens of overlap, results are whole sections. Ask Ezra before changing any part of it.
- 26: what a natural question is (first draft).
- 27: how the two parts with no section numbers are chunked, and their ids (Ezra's choices in the T2b session).
- Also: footnotes stay out (decision 12 stands), no comments in code, the local answer model is parked.

The paper:
- The LaTeX source is in `paper/report/` (`main.tex`, `references.bib`) and compiles. Build files and `main.pdf` are ignored by git. For the final zip, copy `llncs.cls` and `splncs04.bst` into the folder.
- Two changes are in `main.tex`, both agreed by Ezra: a paragraph on splitting long sections at the end of Section 2.3, and a sentence on how questions are written in Section 2.6.
- Before writing any paper text, read the memory note on Ezra's writing style. The paper voice is not the short-sentence voice of these replies. Always show before and after, and edit only after Ezra agrees.
- `docs/PROPOSAL-CHANGES.md` has 22 rows. Rows 20 to 22 came from T2b. Wording is agreed for rows 13 and 19 only. Row 16 was shown twice and is not agreed. Row 18 (the cheating example) is on hold until T2b. Ezra wants one sitting for the whole log, with no date yet.

Still open with Ezra: section 1 below.

- Dates that do not move: Nov 24 informal progress report, Nov 26 slides for the paper presentation, Nov 27 paper presentation, Dec 1 informal progress report, Dec 4 final presentation and report.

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
- Ezra asked whether to give up on chunking by program. See section 0, "Open with Ezra".
- A thing to remember for T3: the feeling that the code is a pile of fixes for a handbook with no standard layout will come back there, and stronger. The difference is that the reference-finding program is the thing being tested (the second research question). Its misses are counted against the answer key and reported. So the way out there is a few general patterns and an honest count of what they miss, not fixes by hand and not a pattern for every odd case.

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
- One law, 63 articles, 40 questions, one validator, and no check of the text against the official version. They say themselves it is a proof of concept.
- Answer quality was not evaluated.

## 8. Material for the paper

Things worked out in the main session that can go into the paper. Each one says which part it is for.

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
