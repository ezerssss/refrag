# CMSC 197 Mini-Project: Implementation Plan (draft v2, Nov 16)

This is the shared plan. Every Claude Code session should read this first, do ONE task, and stop.
Scope is fixed by the approved proposal. Do not add anything from the CUT list in the project instructions.

## Deadlines (from Ezra's calendar)
- Tue Nov 24: progress report 1 (informal: Ezra tells Ma'am Ambita where the project is, no document needed)
- Thu Nov 26, 11:59 pm: paper presentation slides PDF
- Fri Nov 27, 10:00 am: paper presentation (Laksono & Rijati)
- Tue Dec 1: progress report 2 (informal, same as the first)
- Fri Dec 4, 10:00 am: final presentation. The write-up is due the same day (confirmed by Ezra on Nov 16).

## What we found on Nov 16 (rough counts from a text search of the handbook)
- About 50 in-text "Section N" mentions. Almost 20 point to outside laws (RA 8293, RA 9500, RA 11053, the Data Privacy Act). About 13 are the same link: conduct Section 25 -> Section 2.
- So the explicit graph probably has only about a dozen distinct section-to-section links.
- Real implicit links found so far: "rules on Dismissal", "the preceding rule", "rules on academic load". "Subject to" has about 32 hits and almost all are not references.
- Decision: small or null effects are reported as findings. The implicit group is reported descriptively if it has fewer than about 8 questions. Significance tests run on all questions and on multi-hop combined.
- These rough counts are replaced by the full read on Nov 16 afternoon. See "Gold reference list" below.

## Gold reference list (decided Nov 16 afternoon)
Changed on Nov 19 (decision 16): the list is now made by a model sweep over the chunks, task T2c. The review page described below is no longer used, and its counts (128 candidates and so on) are only rough planning numbers. What the list is used for stays the same: the recall of the reference-finding program, and drafting the multi-hop questions. The rule for a fair recall number at the end of this section also stays. The rest of this section is kept as a record of the first plan.
Ezra asked for a hand-validated list of references made by reading, so that the checking can start now and be done little by little.
- What it is: Claude read all three handbook parts and listed every sentence that may point to another section. Ezra checks each one in a review page (Correct, Wrong target, Not a reference) and adds the ones Claude missed.
- Review page: the artifact "Handbook Reference Review" (https://claude.ai/artifact/5GBYLEDPMRHVHfo6nbyuqZ). Answers are saved in the artifact, so the review can continue on any device. The button at the bottom copies everything as CSV. When the review is done, save it as data/gold_references.csv.
- What it is used for (Ezra's choice): (1) report recall of the extractor next to precision, and (2) count how many implicit questions are possible.
- What it does not replace: the T3 hand check of the edges that the program extracts. Precision still comes from that check. An extracted edge that is already in the gold list as Correct is already checked.
- Coverage (Ezra's choice): candidates first. Sections with no candidate have a "I read this whole section" button, so the paper can state how many sections were read in full.
- References are saved by section heading and quoted sentence, not by chunk ID, because chunks.json does not exist yet. The section split in the review page (184 sections) is only for the review. T1 and T2 still do the real chunking.
- Four kinds are used in the review:
  1. Explicit: gives a section, rule or page number.
  2. Positional: points by position ("the preceding rule", "as provided below"). In edges.csv this is labelled explicit, as agreed for "the preceding rule".
  3. Named rule: a pointing phrase and the name of a rule or rule set, with no number ("the rules on Dismissal", "as defined by this Code"). This is the implicit reference of the proposal.
  4. Term mention: only uses a term that another section explains, with no pointing phrase ("apply for leave of absence").
- Counts before validation: 128 candidates in 79 of 184 sections. 22 explicit (18 likely real), 7 positional, 26 named rule (7 likely, 19 unsure), 73 term mentions.
- Limitations to state in the paper: the gold list was drafted by Claude and checked by one person, and sections with no candidate were not all read in full unless marked.
- Rule for a fair recall number: the patterns agreed on Nov 16 stay as they are. If a pattern is added after seeing the gold list, say so in the paper, because the recall is then measured on the same text the pattern was written from.

### What the full read showed (things that affect T1 to T3)
1. Footnotes land in the wrong section in the PDF text. The footnote of conduct Section 2 is printed inside Section 4, the footnote of Section 25 inside Section 26, and the footnote of fraternity Rule IV Section 7 inside Rule V Section 3. If chunks keep them, the regex makes wrong edges. T1 should remove footnotes or report them.
2. One explicit reference crosses rule sets: the Note in the UPV Guidelines points to "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities". The plan resolves section numbers inside the same rule set, so this one will be missed or linked wrongly.
3. Page references exist ("Please see the Updated List of Requirements on page 126", "(page 169)"). The agreed patterns have no page form.
4. Conduct Section 3 points to "the rules on circularization and date of effectivity", which is Section 28. Section 28 has no heading, so heading matching cannot find it.
5. Several references name a whole rule set and not a section. Examples: hazing Section 9 "penalized under the Revised Rules and Regulations Governing Fraternities", hazing Section 11 "Appeals shall be made in accordance with the provisions of the Revised Rules and Regulations", fraternity Rule VII "the summary powers provided under existing SDT rules". The real target is one or more sections inside that rule set.
6. The Anti-Sexual Harassment Code has only three numbered references. Its Section 22 (Corrective Measures) depends on Section 7 (Classification of Acts) the same way conduct Section 25 depends on Section 2, but with no section number.
7. Section numbers of outside laws appear inside the corpus and will look like internal references: the Nota Bene after the RA 8049 rules ("Sec. 2a", "Sec. 4", "Sec. 14" of RA 11053), the Privacy Notice ("Section 13", "Sec. 9 of RA 9500", "Sec. 11 (f) of the DPA") and Library Services ("Section 188 of the Republic Act No. 8293").

## Open decisions (settle in the planning chat, not in a coding session)
1. Final k. Decide from the baseline only, before looking at condition (b). After T1: wait for the baseline on the full index (decision 11). On the 28 conduct sections, both needed sections were in the top 3 for every question.
2. What (b) does when a question has fewer than m neighbours. Proposed: fill the remaining slots with the next most similar sections, so (b) and (c) always return exactly k+m. The proposal promises equal counts.
3. Sections longer than 512 tokens (the bge-small limit). Wait for the T1 length report before deciding. After T1: in the conduct rules only conduct-25 is over the limit (1525 tokens), and it still ranked in the top 3 for questions whose penalty is past the cut. Still open, because the other parts are not chunked yet. Decide after the T2 length table. Splitting big sections does not change the gold list, because each reference is saved with its quoted sentence.
4. How many implicit questions are possible. Wait for the validated gold list. The full read found 26 named-rule candidates (7 likely), which is more than the two links found by the first text search, so the implicit group may be large enough to test.
6. The fuzzy-match threshold. Ezra picks it during T3 from outputs/implicit_candidates.csv, before any retrieval condition is run.
7. Whether to use the form-reference fallback below. Decide on Nov 25, after the T3 edge check.
8. Decided on Nov 19. See decision 15.
9. What to do with references that name a whole rule set (finding 5) and with references that have more than one target section.
10. Whether to add the missing explicit forms (cross rule set, page numbers) to the regex. Cost: about 30 minutes in T3. If added, say in the paper that they were added after the gold list was seen.

## Fallback: form references (from Ezra's adviser, Nov 16)
Not part of the current plan. No coding session should start this on its own.
- Adviser's guidance: run the current data first. If there are very few implicit references, form references are the next thing to try. Small improvements are fine as long as they are explained.
- The idea: some sections tell the student to use a form, and the form holds information that the section does not.
- What a text search found on Nov 16 (rough): the handbook names forms in about 10 places. These are the cross-registration form, the prescribed form for dropping a course, scholarship application forms, the library Document Delivery Request Form, a consent form, and five data-breach forms with links. The forms themselves are not in the handbook. They would have to be collected from outside it.
- Why it fits the method: a form is named by its title, not by a number. It can be resolved with the same fuzzy matching, against form titles instead of section headings. No new tool is needed.
- Cost: about 3 to 5 hours to collect the forms, extract their text, add them as chunks, and add the edges. It also changes the corpus in Section 2.2 of the proposal, which now says everything outside the three parts is excluded. The paper must state this change.
- Check before committing (about 20 minutes): open 3 of the forms. Go ahead only if they contain information that the section does not have, like requirements, steps, or who signs. If a form is only blank fields, it is never needed to answer a question, and the fallback adds nothing.
- Trigger: fewer than 5 correct implicit edges after the T3 hand check.
- Time box: 3 hours. If it is not working by then, drop it and report the implicit group descriptively.
- Note from the full read (Nov 16 afternoon): the handbook has 26 named-rule candidates, 7 of them likely. The trigger above stays as it is, because it counts the edges that the program extracts, not the gold list. The validated gold list will show early whether the trigger is likely to fire.

## Decided
5. FAISS route (decided Nov 16): stay with LangChain's FAISS wrapper, the same one used in the labs.
   - Background: langchain-community has been sunset by the LangChain team. Version 0.4.2 still installs and its FAISS wrapper still works, but it prints a deprecation warning and will not get fixes. The version is pinned, and the project ends Dec 4, so this is fine. The "langchain-faiss" package on PyPI is unofficial and does not work. Do not use it.
   - Imports: `from langchain_community.vectorstores import FAISS`, `from langchain_community.vectorstores.utils import DistanceStrategy`, `from langchain_huggingface import HuggingFaceEmbeddings`. Do not import HuggingFaceEmbeddings from langchain-community. That class is deprecated.
   - Score direction: by default the wrapper returns a distance, where lower is better. Use `encode_kwargs={"normalize_embeddings": True}` on the embeddings and `distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT` on the index, so the score is cosine similarity, where higher is better.
   - Suggested for T4: call `similarity_search_with_score(question, k=number of sections)` once to get a score for every section, save it as a dictionary of id -> score, and compute (a), (b) and (c) from that one dictionary. This is what "ranked by the same similarity score" means.
   - If asked about the warning: "The package is no longer maintained, so I pinned the version that I tested."

11. The baseline is not judged on the T1 index (decided Nov 16, after T1). That index has only the 28 conduct sections. The 5 penalty questions are looked at again on the full index after T2. In T5, questions are written the way a student would ask them. They are not written so that the baseline fails.
12. Footnotes are removed from all chunks (decided Nov 16, after T1). The paper says that footnotes were dropped, and that one of them had real content: "For U. P. Visayas, cases of cheating will go directly to the Student Disciplinary Tribunal (SDT)" (footnote of conduct Section 25).
13. No hand edits to the chunk data (decided Nov 16, after T1). The rules in the code decide the headings and the text. What they miss is reported as a limitation. First case: conduct Section 3 keeps an empty heading, because its heading runs into the sentence with no period. This costs nothing in T3 so far. The only reference to Section 3 is "in accordance with section 3 of these rules" in Section 26, which is found by its number.
14. No bge query prefix (decided Nov 16, after T1). Questions are embedded as they are, without "Represent this sentence for searching relevant passages: ". The model makers say version 1.5 retrieves well without it, and leaving it out keeps the setup simpler. The paper should say that no prefix was used.
15. Term mentions are not counted as references (decided Nov 19). A term mention is when a section only uses a term that another section explains, with nothing pointing to it, like "apply for leave of absence". In this study an implicit reference needs a pointing phrase, like "in accordance with the rules on Dismissal". The paper has to say this, because the proposal defines an implicit reference more widely ("through a term or topic defined somewhere else"). Term mentions are counted separately and the paper gives the rough count. They are also a future work idea. The reasons are in docs/NOTES.md, section 8.
16. The gold reference list is made by a model sweep, task T2c (decided Nov 19). It replaces the claude.ai review page.
    - Order: chunking first (T2a, T2b), then the sweep, because the sweep reads sections by id.
    - It is a plain script that calls the Claude API. It is a fixed set of steps, so it does not use subagents.
    - Two different models, with the stronger one judging: Claude Sonnet 5.5 reads, Claude Opus 5.5 evaluates.
    - The reader lists everything that might be a reference. The evaluator judges every record the reader outputs, term mentions too.
    - Ezra is okay with the API cost. If the trial run in T2c shows the full run costs too much, the fallback is Claude Haiku 5.5 as reader and Claude Sonnet 5.5 as evaluator.
    - Ezra checks a sample by hand, including a sample of the items the evaluator accepted. The sample sizes are set when the counts are known.
    - The sweep makes the answer key only. It is used to see how many of the real references the regex and fuzzy matching program found. The reference graph still comes from that program.
    - What a reference is, the labels and the examples are in docs/reference-definition.md. Ezra checks that file before the sweep runs.
    - On hold: how, and whether, the paper describes the sweep. Ezra asks Ma'am Ambita first.
17. How Ezra checks the sweep by hand (decided Nov 19). The size of each check depends on the size of the group, so that the sample can stand for the whole group.
    - Explicit and implicit records: Ezra checks all of them, whatever the evaluator said. This includes records that the evaluator moved to one of these two labels. They are what the recall number is computed on.
    - Term records: Ezra checks a random sample, drawn from all term records. The size comes from Cochran's sample size formula with the correction for a small group, at 95% confidence and a margin of plus or minus 10 points. With n0 = 1.96 x 1.96 x 0.25 / (0.10 x 0.10) = 96.04 and N records, the size is n0 / (1 + (n0 - 1) / N), rounded up. That is 34 for 50 records, 50 for 100, 66 for 200 and 81 for 500.
    - Missed references: Ezra reads 30 random chunks in full and notes any reference that is not in the sweep's output. If none is found, the rule of three says at most about 10% of chunks have a missed reference (3 / 30), with 95% confidence. If some are found, the number is reported.
    - The samples are drawn by the script with a fixed random seed, so the same sample can be drawn again.
    - The paper reports each sample size and what was found. The sources to cite for the formula and the rule of three still have to be checked.

## Tasks

### T0. Repo and data (30 min, Nov 16)
- Do: create the GitHub repo with folders data/, src/, outputs/, notebooks/. Add the handbook PDF to data/. Add requirements.txt, .gitignore, a short README.md and .env.example.
- Done when: the install works and a 3-line script prints the text of one handbook page.
- Status (Nov 16): Ezra will build the repo from scratch in Claude Code on his own machine. A Claude session already tested the package list below, so use it as is.
- requirements.txt (these versions installed and imported together on Python 3.13; they need Python 3.12 or newer because of SciPy 1.18):
  ```
  pymupdf==2.1
  rapidfuzz==3.14.6
  langchain==1.5.0
  langchain-community==0.4.2
  langchain-huggingface==1.2.3
  sentence-transformers==6.3.0
  faiss-cpu==1.16.0
  anthropic==2.8.0
  pandas==3.1.1
  matplotlib==3.11.2
  scipy==1.18.1
  ```
  PyTorch is not listed because sentence-transformers installs it. On Linux only, run `pip install torch --index-url https://download.pytorch.org/whl/cpu` first, or pip downloads about 4 GB of GPU files.
- .gitignore: .venv/, __pycache__/, .ipynb_checkpoints/, .env, and rebuildable index files in outputs/ (*.faiss, *.index, *.pkl, *.npy). Keep the CSV and JSON files in outputs/ tracked, because edges.csv will hold the hand-checked column.
- Handbook PDF: save as data/upv-student-handbook-for-ay-2024-2025.pdf. Source: https://our.upv.edu.ph/media/attachments/2025/06/02/upv-student-handbook-for-ay-2024-2025.pdf
- PyMuPDF import is `import pymupdf`. The conduct rules start on printed page 80 (table of contents). Whether printed page 80 is PDF index 79 is not checked yet. Check it in T0 by printing that page.
- API key: ANTHROPIC_API_KEY goes in .env (never committed). Needed only from T5.
- Not tested yet: the real PDF, and downloading BAAI/bge-small-en-v1.5 from Hugging Face. The first T1 run will download the model.

### T1. Conduct-rules slice and baseline (3 h, Nov 16 evening)
- Status: done on Nov 16 (commit 0a7e9ce). Details are in docs/STATUS.md. In short:
  - 28 chunks, conduct-1 to conduct-28. Every "Done when" check passed.
  - All 5 penalty questions get both conduct-2 and conduct-25 in the top 3 of the 28 conduct sections. On this small index the graph has nothing to add. See decision 11.
  - Only conduct-25 (Sanctions) is over 512 tokens. It has 1525. The model reads it up to about sanction h.
  - Footnotes are found by font size (body 11 pt, footnotes 8 or 9 pt) and removed. See decision 12.
  - conduct-3 and conduct-28 have an empty heading. See decision 13.
  - The in-text section references in the conduct rules are all in two sections: conduct-25 (to Section 2, Sec. 18 and Sec. 20) and conduct-26 (to Section 2 and section 3). That is 5 different links.
- Input: data/ handbook PDF.
- Do: extract only the Rules and Regulations on Student Conduct and Discipline. Remove page headers and footers. Split on "SECTION N." headings. Save outputs/chunks_conduct.json with id (conduct-N), heading, text, token count. Embed with BAAI/bge-small-en-v1.5, index with FAISS, and get the top-5 for 5 hand-written penalty questions (each needs conduct-2 and conduct-25).
- Output: outputs/t1_baseline.csv with question, the 5 retrieved ids, and yes or no for conduct-2 and conduct-25. Also a list of sections over 512 tokens.
- Done when: the chunk count matches the number of sections in that rule set (the last one should be Section 28), conduct-2 and conduct-25 start with the right headings, and the CSV exists.
- What it tells us: if the baseline already gets conduct-25 for most questions, k is too generous or the questions are too easy.
- Note: the page footers look like "STUDENT HANDBOOK | 79" on odd pages and "80 | UNIVERSITY OF THE PHILIPPINES VISAYAS" on even pages.
- Added Nov 16: also list the footnote lines (they start with "*", "**", "***" or "*—" after a line of underscores) and which chunk each one falls in. See finding 1 in "What the full read showed".
- Added Nov 16 evening: in outputs/t1_baseline.csv, also save the similarity rank of conduct-2 and of conduct-25 for each question (1 = most similar, counted over all conduct sections), not only yes or no for the top 5. Why: condition (b) can only beat condition (c) when a needed section ranks below k+m (9th or lower) and is linked to a section in the top k. If conduct-25 already ranks in the top 8, the graph has nothing to add for that question. The index in T1 has only the 28 conduct sections, so the rank in the full corpus can only be the same or lower.

### T2. Chunk the rest (about 4.5 h, Nov 18 and Nov 19)
- Split into two sessions on Nov 17 (Ezra's decision), so the first half can be checked before the second starts. Each is one task: a session does T2a only or T2b only. The notes below the two parts apply to both.

#### T2a. The rest of University Policies and Guidelines for Students (about 2 h, Nov 18)
- Do: chunk the whole University Policies part: the conduct rules again (reuse the T1 code) plus the other rule sets, which are the Anti-Sexual Harassment Code, the fraternity and organization rules (they use "Rule I, Section 1"), and the rules on RA 8049.
- Ids: every id includes the rule set, like `conduct-2`. Where section numbers restart inside a rule set, the id also includes the rule number. Say in STATUS.md which id scheme was used.
- If something in this part has no "SECTION N." headings, do not make up a rule for it. Chunk what has section headings, list the rest with a short description of how it is laid out, and leave it for Ezra to decide.
- Output: outputs/chunks_policies.json with id, heading, part, rule set, text, token count. A list of sections over 512 tokens. The footnote list for this part.
- Done when: no empty chunks, ids are unique, the section counts match the counts from the review page below, and 10 random chunks match the PDF when checked by hand.

#### T2b. Academic Information and Support Services, then the full file (about 2.5 h, Nov 19)
- Do: chunk Academic Information (run-in headings like "Probation." and "Dismissal.") and Support Services and Facilities (subheadings). Then put all three parts together.
- Output: outputs/chunks.json with id, heading, part, rule set, text, token count, for all three parts. A small table of chunk counts and length statistics per part. A list of all sections over 512 tokens (this is the input for open decision 3).
- Also (decision 11): build the index on the full chunks.json and run the same 5 penalty questions from T1. Save outputs/t2_baseline_full.csv with the top 5 and the similarity rank of conduct-2 and conduct-25 for each question, the same columns as outputs/t1_baseline.csv.
- Done when: no empty chunks, ids are unique, 10 random chunks from the two new parts match the PDF when checked by hand, and the baseline CSV exists.

#### Notes for both parts
- Warning: this is the most likely step to run over. If it does, cut Support Services to a few sections first.
- From the proposal (Section 2.3): the splitting is done by pattern on the headings, not by hand. Each chunk keeps its heading, its part of the handbook, and a unique ID.
- Added Nov 16, after T1: start from rag/src/t1_conduct_baseline.py. Remove footnotes the same way (by font size, after checking the font sizes of each part first, because they may differ from the conduct pages) and list them with the chunk they fall in. Do not fix headings or text by hand (decision 13). If a rule cannot find a heading, leave it empty and report it.
- Added Nov 16: the review page found these counts by heading, which can be used as a check: conduct rules 28 sections, Anti-Sexual Harassment Code 33 sections, fraternity rules 34 sections in 8 rules, RA 8049 rules 17 sections numbered straight through its 4 rules, Academic Information 28 main headings.

### T2c. Gold list sweep (about 2 h, after T2b, before Nov 25)
- Added Nov 19 (decision 16). It makes the answer key that T3 uses for recall and T5 uses for drafting questions.
- Needs first: outputs/chunks.json from T2b, docs/reference-definition.md checked by Ezra, and ANTHROPIC_API_KEY in .env. If one of these is missing, stop and tell Ezra.
- Do: one script, src/t2c_gold_sweep.py, with two steps.
  1. Reader. For each chunk, one call to Claude Sonnet 5.5 (`claude-sonnet-5-5`). It gets docs/reference-definition.md, the list of all chunk ids with their headings, and the text of that chunk. It returns a list of records: source_id, quote, target_id, label, note.
  2. Evaluator. For each record, one call to Claude Opus 5.5 (`claude-opus-5-5`). It gets docs/reference-definition.md, the record, the full text of the source chunk and the full text of the target chunk. It returns a verdict and a short reason. The verdicts are in the definition file.
- Use the anthropic package that is already in requirements.txt, with structured outputs, so every reply is valid JSON in the fields above. Check the current SDK documentation for the exact calls. Do not write them from memory.
- The script also checks by itself that each quote really appears in its source chunk and that each target_id is a real chunk id, and marks the records that fail.
- Keep the two model names as two constants at the top of the script, so they can be changed in one place (see the fallback in decision 16). The first part of every call is the same text (the definition file and the id list), so prompt caching may be used to lower the cost, but only if it stays simple.
- Cost: first run it on 5 chunks only. Show Ezra the records, the token counts and the estimated cost of the full run, and wait for Ezra's OK before the full run. Never print or commit the API key.
- Output: outputs/gold_review.csv with one row per record: the reader's fields, the two automatic checks, the evaluator's verdict and reason, a column that says if the row is in Ezra's check (decision 17), and two empty columns for Ezra (ezra_verdict, ezra_note). Also print the number of records per label and per verdict.
- Also output: outputs/gold_sections_to_read.csv with 30 random chunk ids for Ezra to read in full (decision 17). Use one fixed random seed for this and for the term sample, and write the seed in STATUS.md.
- Done when: every chunk was read, every record has a verdict, the CSV exists, and the counts are in STATUS.md.
- After the task, by hand (Ezra): check the records in outputs/gold_review.csv as agreed in decision 16. The checked list is then saved as data/gold_references.csv. Its rows already have chunk ids, so the step in T3 that matches gold rows to chunks by their quoted sentence is not needed.

### T3. Reference graph (about 2 h, Nov 19 or Nov 25)
- Input: outputs/chunks.json.
- Do: explicit references by regex, resolved inside the same rule set. Implicit references by patterns and RapidFuzz matching to headings. Skip references to outside laws. Save outputs/edges.csv with source, target, type, and the matched text. Build the outgoing and incoming dicts.
- Done when: the edge conduct-25 -> conduct-2 exists, no edge points to an outside law, and Ezra has checked every edge by hand and filled in a "correct" column. Precision is then computed from that column.
- What the proposal promises (Section 2.4 and Section 3). Both kinds of references must be found automatically. The hand list of implicit links from the planning chat is only for planning and does not replace this step.
  1. Explicit patterns named in the proposal: "Section 2 (a)", "Sections 3 and 4", "the preceding section". Forms also seen in the handbook: "Sec. 20", "section 4 (c)", "Sections 3 and 4 hereof", "Rule I, Section 1". A section number is linked to that section in the same rule set where the reference appears. "The preceding section" is linked to the section right before it in the same rule set.
  2. Implicit patterns named in the proposal: "in accordance with the rules on X", "subject to X", "as provided in X". The topic X is fuzzy-matched to the section headings with RapidFuzz. A link is accepted only if the score is above a set threshold. Keep the threshold in the config and report its value.
  3. Every edge is labelled explicit or implicit (the "type" column).
  4. The graph is stored as two Python dictionaries: outgoing edges and incoming edges.
  5. All extracted edges are checked by hand. Precision is the number of correct edges divided by the number of extracted edges. Report it for explicit and implicit separately, and overall.
  6. The proposal promises only precision. Changed Nov 16: recall is also reported, against the gold reference list (data/gold_references.csv). Recall is the number of gold references that the program extracted divided by the number of gold references. Report it for explicit and implicit separately. This adds one small step: match each gold row to chunks.json by its quoted sentence, then compare with edges.csv (about 30 minutes). The misses are listed as error analysis.
- Expected problem: "subject to X" will match many phrases that are not references, like "subject to availability of slots". The threshold should reject most of them. The ones that get through lower the reported precision, and that is fine to report.
- Agreed on Nov 16, after checking the patterns against the handbook text:
  1. The implicit pattern "the rules on X" is matched with any lead-in, not only "in accordance with". The handbook says "allowed by the rules on academic load", which the narrow pattern would miss. There are only 7 "rules on" hits in the handbook.
  2. "The preceding rule" is handled like "the preceding section": it is linked to the chunk right before it in the same part, and labelled explicit, because it is resolved by position and has no topic to match. In the handbook it is inside the Dismissal rule and points to Probation. This replaces the Nov 16 note above that lists it as an implicit link.
  3. Fuzzy scoring uses `rapidfuzz.fuzz.ratio` on lowercased text, and the heading with the highest score is taken. Do not use `partial_ratio` or `token_set_ratio`. For the topic "Dismissal" they give 100 to both "Dismissal" and "Honorable Dismissal (HD)", while `ratio` gives 100 and 56.
  4. Before the threshold is applied, save outputs/implicit_candidates.csv with every pattern hit: source id, matched text, topic X, best heading, and score. Do not choose the threshold in code. Show Ezra this file and ask him for the value (open decision 6), put it in the config, then build edges.csv.
  5. "As provided in X" has 6 hits in the handbook and probably adds no edges. Keep it anyway, because the proposal names it.
- Also save for the descriptive statistics (proposal Section 3): the number of explicit and implicit edges, the number of incoming and outgoing references per section, and the most-referenced sections.

### T4. Three retrieval conditions (2 h, Nov 25)
- Do: functions for (a) top-k, (b) top-k plus top-m neighbours ranked by the same similarity score, (c) top-(k+m). k and m in one config.
- Done when: a test shows (b) and (c) return the same number of sections for every question, (b) always starts with the same k as (a), and one worked example is traced by hand.

### T5. Test questions (start Nov 25, draft Nov 27, validate Nov 30 morning)
- Do: draft about 40 questions with the Claude API, each with its needed section ids and its group. Ezra checks every one against the handbook.
- Output: data/questions.csv with question, answer, needed ids, group, and a validated flag.
- Done when: every row is validated and every needed id exists in chunks.json.
- Added Nov 16, after T1: questions are written the way a student would ask them, not so that the baseline fails (decision 11).
- Added Nov 16: multi-hop questions can be drafted from the validated gold list, one question per Correct link. Explicit links give the multi-hop explicit group and named-rule links give the multi-hop implicit group.

### T6. Evaluation script (3 h, Nov 30 afternoon)
- Do: Recall and Full-Hit Rate per condition and per group. Wilcoxon signed-rank for (a) vs (b) and (b) vs (c).
- Done when: the numbers for 2 questions match a hand calculation.

### T7. Run and lock (Dec 1 and Dec 2)
- Do: run everything, save tables and figures, generate a few demo answers, fix what breaks, lock the numbers. Then write results, discussion and conclusion.
- Added Nov 16 evening (Ezra's decision): also make one Jupyter notebook, notebooks/results.ipynb. The course requires a notebook in the final zip. It runs the task scripts in order and shows the tables and figures. It adds no new logic, so the scripts in src/ stay the only place where the method lives.

## How to use sessions
- Planning chat: decisions, scope, and writing the paper. Since Nov 16 evening this is the main Claude Code session in this repo, not claude.ai. This file is the master copy of the plan.
- One Claude Code session per task. Start it from this project, tell it "Read docs/implementation-plan.md and docs/STATUS.md, then do task T1 only", and bring the result back to the planning chat.
- Code style for every session: small functions, one script per task, plain names, a short comment on why for anything not obvious. Ezra has to be able to explain the main logic and the interesting parts, not every line.
