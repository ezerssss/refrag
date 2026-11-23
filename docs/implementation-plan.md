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
  3. Named rule: a pointing phrase and the name of a rule or document, with no number ("the rules on Dismissal", "as defined by this Code"). This is the implicit reference of the proposal.
  4. Term mention: only uses a term that another section explains, with no pointing phrase ("apply for leave of absence").
- Counts before validation: 128 candidates in 79 of 184 sections. 22 explicit (18 likely real), 7 positional, 26 named rule (7 likely, 19 unsure), 73 term mentions.
- Limitations to state in the paper: the gold list was drafted by Claude and checked by one person, and sections with no candidate were not all read in full unless marked.
- Rule for a fair recall number: the patterns agreed on Nov 16 stay as they are. If a pattern is added after seeing the gold list, say so in the paper, because the recall is then measured on the same text the pattern was written from.

### What the full read showed (things that affect T1 to T3)
1. Footnotes land in the wrong section in the PDF text. The footnote of conduct Section 2 is printed inside Section 4, the footnote of Section 25 inside Section 26, and the footnote of fraternity Rule IV Section 7 inside Rule V Section 3. If chunks keep them, the regex makes wrong edges. T1 should remove footnotes or report them.
2. One explicit reference crosses documents: the Note in the UPV Guidelines points to "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities". The plan resolves section numbers inside the same document, so this one will be missed or linked wrongly.
3. Page references exist ("Please see the Updated List of Requirements on page 126", "(page 169)"). The agreed patterns have no page form.
4. Conduct Section 3 points to "the rules on circularization and date of effectivity", which is Section 28. Section 28 has no heading, so heading matching cannot find it.
5. Several references name a whole document and not a section. Examples: hazing Section 9 "penalized under the Revised Rules and Regulations Governing Fraternities", hazing Section 11 "Appeals shall be made in accordance with the provisions of the Revised Rules and Regulations", fraternity Rule VII "the summary powers provided under existing SDT rules". The real target is one or more sections inside that document.
6. The Anti-Sexual Harassment Code has only three numbered references. Its Section 22 (Corrective Measures) depends on Section 7 (Classification of Acts) the same way conduct Section 25 depends on Section 2, but with no section number.
7. Section numbers of outside laws appear inside the corpus and will look like internal references: the Nota Bene after the RA 8049 rules ("Sec. 2a", "Sec. 4", "Sec. 14" of RA 11053), the Privacy Notice ("Section 13", "Sec. 9 of RA 9500", "Sec. 11 (f) of the DPA") and Library Services ("Section 188 of the Republic Act No. 8293").

## Open decisions (settle in the planning chat, not in a coding session)
1. Final k. Decide from the baseline only, before looking at condition (b). After T1: wait for the baseline on the full index (decision 11). On the 28 conduct sections, both needed sections were in the top 3 for every question.
2. What (b) does when a question has fewer than m neighbours. Proposed: fill the remaining slots with the next most similar sections, so (b) and (c) always return exactly k+m. The proposal promises equal counts.
3. Decided on Nov 23. See decision 25. Ezra still wants to be asked before any part of it is changed (the piece size, the overlap, where a section is cut).
4. How many implicit questions are possible. Wait for the validated gold list. The full read found 26 named-rule candidates (7 likely), which is more than the two links found by the first text search, so the implicit group may be large enough to test.
6. The fuzzy-match threshold. Ezra picks it during T3 from outputs/implicit_candidates.csv, before any retrieval condition is run.
7. Whether to use the form-reference fallback below. Decide on Nov 25, after the T3 edge check.
8. Decided on Nov 19. See decision 15.
9. What to do with references that name a whole document (finding 5) and with references that have more than one target section.
10. Whether to add the missing explicit forms (cross document, page numbers) to the regex. Cost: about 30 minutes in T3. If added, say in the paper that they were added after the gold list was seen.
11. Decided on Nov 23. See decision 22.
12. Decided on Nov 23. See decision 23.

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
13. No hand edits to the chunk data (decided Nov 16, after T1). Changed on Nov 24 by decision 28: a one-off fix is allowed through a corrections file, but never to make a result better. The rules in the code decide the headings and the text. What they miss is reported as a limitation. First case: conduct Section 3 keeps an empty heading, because its heading runs into the sentence with no period. This costs nothing in T3 so far. The only reference to Section 3 is "in accordance with section 3 of these rules" in Section 26, which is found by its number.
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
    - What a reference is, the labels and the examples are in rag/prompts/reference_definition.md (moved there on Nov 23, decision 19). Ezra checks the prompt files before the sweep runs.
    - On hold: how, and whether, the paper describes the sweep. Ezra asks Ma'am Ambita first.
17. How Ezra checks the sweep by hand (decided Nov 19). The size of each check depends on the size of the group, so that the sample can stand for the whole group.
    - Explicit and implicit records: Ezra checks all of them, whatever the evaluator said. This includes records that the evaluator moved to one of these two labels. They are what the recall number is computed on.
    - Term records: Ezra checks a random sample, drawn from all term records. The size comes from Cochran's sample size formula with the correction for a small group, at 95% confidence and a margin of plus or minus 10 points. With n0 = 1.96 x 1.96 x 0.25 / (0.10 x 0.10) = 96.04 and N records, the size is n0 / (1 + (n0 - 1) / N), rounded up. That is 34 for 50 records, 50 for 100, 66 for 200 and 81 for 500.
    - Missed references: Ezra reads 30 random chunks in full and notes any reference that is not in the sweep's output. If none is found, the rule of three says at most about 10% of chunks have a missed reference (3 / 30), with 95% confidence. If some are found, the number is reported.
    - The samples are drawn by the script with a fixed random seed, so the same sample can be drawn again.
    - The paper reports each sample size and what was found. The sources to cite for the formula and the rule of three still have to be checked.
18. How the sweep is built (decided Nov 19, from Ezra's review of the first draft of docs/reference-definition.md).
    - The reader and the evaluator answer in a fixed JSON form, not in free text.
    - The script checks by itself that the source, the quote and the target are real, because a model can make up a quote or a section id that looks real. The checks are listed in task T2c.
    - The definition and the instructions are the system prompt of each model.
    - The reader does not explain its records, so that it does not steer the evaluator. It may leave a short note when it has a doubt. The evaluator does not see that note. The reader's note and the evaluator's reason are both saved for Ezra.
    - The reader's prompt does not say that a second model checks its work, or that a missed item is never seen. That could push it to make up items.
    - A pointer to another paragraph of the same section is not a reference. A page number inside the handbook is an explicit reference. When the same words fit two labels, the stronger one is kept: explicit, then implicit, then term. Term mentions are listed and judged.
    - The examples include sentences, and one whole section, that have no reference, so the reader does not learn that every section has one.
    - The review file shows the page and the text around each quote, so Ezra can read without looking things up.
    - The four points that were waiting for Ezra's answer are settled in decision 19.
19. More on how the sweep is built (decided Nov 23).
    - A sentence that points to two sections gives two rows, one for each target, with the same quote. One row is one link.
    - The evaluator is not shown the reader's label. It gives its own label and the script compares the two. The evaluator still does not search for references itself. Only the reader does that.
    - The reader gets the full text of every section, with id and page, so it can check a target before it answers. The evaluator gets only the quote, the full text of the source section and the full text of the target section.
    - The script also writes a plain HTML review page that shows the source and target text next to each other with the quote marked. Ezra types the verdicts in the CSV.
    - The prompts are three separate files in rag/prompts/: reference_definition.md (sent to both models), reader_instructions.md (reader only) and evaluator_instructions.md (evaluator only). Every word in them is prompt text. The definition is one file so that both models always work from the same wording.
20. Parts of University Policies with no numbered sections are one chunk each, with their title as the heading (decided by Ezra in the T2a session, Nov 23). The title is found by font: the first line of the part and the lines right after it in the same size and weight. The 7 chunks are rights, special-power, pending-cases, org-guidelines, soa-policies, soa-requirements and privacy. Why: the corpus has no holes, and two of the few explicit references are in these parts (org-guidelines to fraternity-VI-5, and soa-policies to soa-requirements by page number). Id scheme for the whole part: conduct-N, ash-N, fraternity-ROMAN-N (like fraternity-IV-7), hazing-N, and the 7 ids above.
21. Anything that is built or decided and that differs from the proposal, or is not in it, is raised with Ezra and logged in docs/PROPOSAL-CHANGES.md (Ezra's rule, Nov 23). Each row says what changed, the proposal section, whether the paper or the code changes, and whether it is settled. Task sessions list such differences in their STATUS.md entry under "Differs from the proposal", and the main session moves them into the log.
22. The reference-finding program does not match on the Rule (chapter) titles of the fraternity rules (decided Nov 23). Ezra first said yes in the T2a session, then dropped it after the main session searched the 119 policy chunks: no sentence names a fraternity Rule by its title, and the title words that appear elsewhere ("Formal Charge", "Jurisdiction", "Effectivity", "Summary Action") are ordinary uses, so matching on them would add wrong links. The field stays in the chunks (it is called `chapter` since decision 24). The chapter number is already in the id, but the chapter title is nowhere else, because it is cut out of the text. It is the only label the 34 fraternity sections have, and it is shown to the sweep reader and in Ezra's review file.
23. Only the chunk text is embedded, as in T1 (decided Nov 23). The other fields are metadata: they are stored next to the vector and come back with a search result, but they do not affect which sections are found. The comparison stays fair, because all three ways of searching use the same chunks and the same vectors (proposal Section 2.1). The paper says that 41 chunks do not have their title in the embedded text: the 34 fraternity sections and the 7 whole-document chunks.
24. Words and field names (decided Nov 23). Three levels: a document is one titled text inside a part of the handbook (the conduct rules, the Privacy Notice), a chapter is a group of sections inside a document (the handbook calls it a "Rule", and only the fraternity and hazing rules have them), and a section is one numbered piece. A chunk is one section, or one whole document when the document has no numbered sections. These words are used everywhere now: in the code, the data, the prompts, this plan and the notes. The old word for a document with numbered sections was "rule set", which the proposal uses in Section 2.4. It is not used any more. The chunk fields are `document` and `chapter` (first called `rule_set` and `rule`), and the T2a script, its output files and its STATUS.md entry were renamed on Nov 23.
25. Sections over the 512-token limit are split into pieces for the search (decided by Ezra, Nov 23).
    - Why: the search model (bge-small) reads at most 512 tokens of a text and drops the rest without warning. In the University Policies part 9 of 119 chunks are longer, up to 7429 tokens (the Privacy Notice). Leaving them means most of their text can never be found. Dropping them loses real content.
    - The split is for the search only. The chunk file stays one chunk per section, with the whole text. The pieces are made by the code that builds the search index, and they exist only inside the index. The reference graph, the answer key, the sweep and the statistics all keep working on whole sections.
    - Only sections over the limit are split. A shorter section goes in as one piece.
    - A piece has at most 512 tokens as the model counts them. The model adds 2 tokens of its own, so 510 are left for text. Neighbouring pieces share 50 tokens (the overlap), so a sentence cut at the edge of one piece is whole in the next. The cut is by token count. Both numbers are set once in the config.
    - Every piece keeps the id of its section. A search ranks all pieces by similarity, then walks down the list: the first time a section appears it is taken, later pieces of the same section are skipped, and the walk stops when it has the number of different sections it needs. This is the same as scoring a section by its best piece. The results are always whole sections, so "top 5" still means 5 sections.
    - The search that follows references ranks the linked sections by the same score, the best piece of each.
    - The overlap is not tuned. It is picked before any result is seen and stays. Trying values until the results look good is the same trap as trying values of k, which is on the CUT list.
    - It is not in the proposal. It is row 13 in docs/PROPOSAL-CHANGES.md, and the paper gets a short paragraph on it.
    - Added Nov 24 (Ezra's choice in the T2b session): a cut between two pieces never falls inside a word. If the cut lands in the middle of a word, it moves back to the start of that word. A piece can then be a few tokens shorter than 510, and the overlap a few tokens longer than 50.
    - Added Nov 24: scoring a section by its best piece gives a section with many pieces many chances to score high. On the whole handbook the Privacy Notice (17 pieces) is in the top 5 for 5 of the 12 baseline questions, all of them casual ones, though it says nothing about penalties. Ezra saw this in the T2b session and decided to keep scoring by the best piece. It is the same for all three ways of searching, so the comparison stays fair. The paper gets a sentence on it.
26. What a natural question is (first draft, agreed by Ezra on Nov 23). It applies to every question the search is tested with: the few baseline questions and the 40 test questions of T5.
    - Written in the first person, the way a student would type it in a chat.
    - Everyday words, not the wording of the handbook.
    - No section numbers and no document names.
    - Written before any search is run on it. No question is dropped or reworded because of how a search did on it.
    - Why: the five questions of T1 read like the handbook ("What penalty does a student get for damaging university property?"). Ezra's own question, "What will happen if i bring shabu in the university?", is how a student really asks, and it was the first case where plain search with 8 missed the penalty section. The rule is written down before the questions so nobody can say they were made to fit.
27. How Academic Information and Support Services are chunked (Ezra's choices in the T2b session, Nov 24). Neither part has section numbers.
    - Academic Information: a section starts at every bold heading in capital letters (the 28 in the table of contents) and at every run-in heading, which is a bold phrase that ends in a period at the start of a line. There are four, all under Scholastic Delinquency: Warning, Probation, Dismissal and Permanent Disqualification. So 32 chunks.
    - Support Services: one chunk per heading of the table of contents. So 9 chunks. The smaller bold lines in this part are a mix of subheadings, scholarship names and staff names, and the font does not tell them apart. These chunks are much bigger than a section elsewhere (Scholarships and Financial Assistance is 4226 tokens).
    - Ids: `academic-1` to `academic-32` and `support-1` to `support-9`, in reading order. The handbook does not print these numbers.
    - The whole handbook is 160 chunks in outputs/chunks.json. 20 are over 512 tokens, and the search index has 218 pieces.
    - The four differences from the proposal are rows 1 and 20 to 22 of docs/PROPOSAL-CHANGES.md.
28. The chunking scripts are the source of truth, and the chunk file is generated by them (decided by Ezra, Nov 24, in two steps).
    - First step, about 2 am: Ezra felt the two chunking scripts had become a pile of fixes for a handbook with no standard layout. The decision then was to freeze the scripts, make outputs/chunks.json the source of truth and correct it by hand.
    - Second step, about an hour later, which replaces the first: Ezra saw that the trouble was one general script serving several layouts. The scripts are split so that each layout has its own small script with a plain name, and they are merged into outputs/chunks.json. The scripts are the truth again. The chunk file is never edited by hand, because a new run would wipe the edit.
    - The task numbers go out of the file names. The T0, T1, T2a and T2b scripts and their output files are deleted once the new scripts give the same chunks. The search code and the baseline each get their own script.
    - A one-off fix is still allowed. It goes in a small corrections file that the merge step applies, so it survives a new run and is its own log. Only Ezra decides one.
    - Ezra's rule: a fix is never made to our advantage. Nothing is changed because of how a search did on a question. This keeps the reason behind decision 13.
    - How far the split goes (settled by Ezra, Nov 24): one script per layout, not per part and not per document. The handbook has six layouts, so there are six chunkers. The files are listed in task T2d.
    - The rule that keeps one general script from growing back: shared code is only for steps that are the same everywhere. If a shared function needs a switch to serve two scripts, it does not belong in the shared file.
    - No file name carries a task number any more, in src/ or in outputs/. This holds for every later task too.
    - Row 23 in docs/PROPOSAL-CHANGES.md.
29. The rules of a chunk, written down in one place (settled by Ezra, Nov 24). Two of them change what is in the chunk file. On Nov 24 these two changes are decided but not yet made, and the file still has 160 chunks. They go into the new chunking scripts as rules (decision 28), not into the file by hand.
    - What is in: three parts of the handbook, printed pages 16 to 167.
    - What one chunk is: one numbered section in the four policies documents with "SECTION N." numbering. The whole document in a policies document with no numbered sections (decision 20). One heading of the table of contents in Academic Information, plus the four run-in headings under Scholastic Delinquency (decision 27). One heading of the table of contents in Support Services (decision 27). Ezra confirmed on Nov 24 that Support Services stays at 9 chunks.
    - Where it starts and ends: at its heading, and it runs until the next heading of the same kind. Smaller subheadings stay inside.
    - The text is the printed words joined into one line, with nothing reworded. Tables are in as text. Pictures are not.
    - Changed Nov 24: a chunk's text starts with its own heading whenever it has one. Until now the 7 whole-document chunks did not have their title in the text. A numbered section still loses its "SECTION N." label. The 34 fraternity sections have no heading, so they start with their first sentence. This changes the count in decision 23 from 41 chunks without a title in the text to 34.
    - Changed Nov 24: no text is dropped except headers, footers, page numbers, footnotes (decision 12) and the titles of parts, documents and chapters, which are kept in fields. Text that sits outside every section becomes a chunk of its own. There are five such pieces, about 920 words: the approval line and opening sentence of the Anti-Sexual Harassment Code, the "Whereas" clauses of the fraternity rules, the "Whereas" clauses of the hazing rules, the opening paragraph of fraternity Rule I, and the note after the hazing rules on RA 11053. Ezra's reason: no information gets dropped. Their ids, picked by the main session: `ash-preamble`, `fraternity-preamble`, `fraternity-I-preamble`, `hazing-preamble` and `hazing-nota-bene`. With them the handbook is 165 chunks. Done in T2d on Nov 24. `hazing-nota-bene` also holds the reference line printed under the note (RA 11053's full title and date), because that line is in no section either. Ezra confirmed this in the T2d session. 21 chunks are now over 512 tokens, and the index has 224 pieces.
    - Long sections are not split in the chunk file (decision 25).
30. A second opinion on the chunks (decided by Ezra, Nov 24). A new session reads the pages of the PDF and makes the chunks itself from the rules in decision 29. It does not read the chunking scripts, and it does not see the chunk file until its own list is done. For each chunk it writes the heading, the page, the first words and the last words, and it lists what it left out. Then the two versions are compared. Where they differ, Ezra looks. The chunk file stays the base, because its text was copied out of the PDF by code, letter for letter. The task is written into this plan when its turn comes. It runs before the full answer key sweep.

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
- Done when: the chunk count matches the number of sections in that document (the last one should be Section 28), conduct-2 and conduct-25 start with the right headings, and the CSV exists.
- What it tells us: if the baseline already gets conduct-25 for most questions, k is too generous or the questions are too easy.
- Note: the page footers look like "STUDENT HANDBOOK | 79" on odd pages and "80 | UNIVERSITY OF THE PHILIPPINES VISAYAS" on even pages.
- Added Nov 16: also list the footnote lines (they start with "*", "**", "***" or "*—" after a line of underscores) and which chunk each one falls in. See finding 1 in "What the full read showed".
- Added Nov 16 evening: in outputs/t1_baseline.csv, also save the similarity rank of conduct-2 and of conduct-25 for each question (1 = most similar, counted over all conduct sections), not only yes or no for the top 5. Why: condition (b) can only beat condition (c) when a needed section ranks below k+m (9th or lower) and is linked to a section in the top k. If conduct-25 already ranks in the top 8, the graph has nothing to add for that question. The index in T1 has only the 28 conduct sections, so the rank in the full corpus can only be the same or lower.

### T2. Chunk the rest (about 4.5 h, Nov 18 and Nov 19)
- Split into two sessions on Nov 17 (Ezra's decision), so the first half can be checked before the second starts. Each is one task: a session does T2a only or T2b only. The notes below the two parts apply to both.

#### T2a. The rest of University Policies and Guidelines for Students (about 2 h, Nov 18)
- Do: chunk the whole University Policies part: the conduct rules again (reuse the T1 code) plus the other documents, which are the Anti-Sexual Harassment Code, the fraternity and organization rules (they use "Rule I, Section 1"), and the rules on RA 8049.
- Ids: every id includes the document, like `conduct-2`. Where section numbers restart inside a document, the id also includes the chapter number. Say in STATUS.md which id scheme was used.
- If something in this part has no "SECTION N." headings, do not make up a rule for it. Chunk what has section headings, list the rest with a short description of how it is laid out, and leave it for Ezra to decide.
- Output: outputs/chunks_policies.json with id, heading, part, document, text, token count. A list of sections over 512 tokens. The footnote list for this part.
- Done when: no empty chunks, ids are unique, the section counts match the counts from the review page below, and 10 random chunks match the PDF when checked by hand.
- Status (Nov 23): done, checked by the main session, not committed yet. 119 chunks: conduct 28, Anti-Sexual Harassment Code 33, fraternity 34, hazing 17, and 7 whole-document chunks (decision 20). Fraternity and hazing chunks have a `chapter` field with the title of their chapter (the handbook calls a chapter a "Rule"). Details are in the T2a entry of docs/STATUS.md.

#### T2b. Academic Information and Support Services, then the full file (about 2.5 h, Nov 19)
- Do: chunk Academic Information (run-in headings like "Probation." and "Dismissal.") and Support Services and Facilities (subheadings). Then put all three parts together.
- Output: outputs/chunks.json with id, heading, part, document, chapter, text, token count and page (the field names of decision 24), for all three parts. A small table of chunk counts and length statistics per part. A list of all sections over 512 tokens (this is the input for open decision 3).
- Also (decision 11): build the index on the full chunks.json and run the same 5 penalty questions from T1. Save outputs/t2_baseline_full.csv with the top 5 and the similarity rank of conduct-2 and conduct-25 for each question, the same columns as outputs/t1_baseline.csv.
- Changed Nov 23 (Ezra): the baseline is run with eleven questions, and the CSV gets a column that says which set a question is from. The eleven are run twice, with the same code: once on an index of only the 28 conduct sections, and once on the index of the whole handbook. The CSV gets a column for that too. Why twice: T1 ran before the splitting of long sections (decision 25), so its old ranks were made with conduct-25 cut off at 512 tokens. The run on the 28 sections with splitting shows what the splitting changed, and the run on the whole handbook then shows what the bigger index changed. Do not change src/t1_conduct_baseline.py or outputs/t1_baseline.csv for this. For every question the two needed sections are conduct-2 and conduct-25.
  - The five old questions of T1, word for word as they are in outputs/t1_baseline.csv. They are kept so the same wording can be compared on 28 sections and on the whole handbook.
  - Six new questions written by Ezra under decision 26. Use them exactly as written here, with no change to spelling, capitals or punctuation. None of them has been run before, and none may be reworded after a run.
    1. what happens if i got caught cheating during an exam?
    2. i got caught gambling with my friends, are we in big trouble?
    3. is it okay to bring a knife to school?
    4. me and my friends were drinking beer in the university dorm, is that okay?
    5. whats the penalty for damaging university property
    6. what will happen if I got caught with bringing shabu inside school?
  - Ezra's earlier try, "What will happen if i bring shabu in the university?", is the sixth row of outputs/t1_baseline.csv. It was run on the 28 conduct sections before decision 26, so it is not part of the new six. It can be run as an extra row marked "tried earlier".
- From T2a: the document config and the whole-document config in src/t2a_chunk_policies.py can be reused. The index for the baseline embeds the chunk text only (decision 23).
- Added Nov 23 (decision 25): the code that builds the index splits every section over the limit into pieces, as decision 25 says, and the search returns sections, not pieces. outputs/chunks.json is not changed by this: it stays one chunk per section. Put the piece size (510 text tokens) and the overlap (50 tokens) in one config at the top. Write the index-building and the search as small functions that T4 can use as they are. In STATUS.md, list every section that was split and how many pieces it got. Check that every piece is at most 512 tokens when the model's own 2 tokens are counted, and that putting the pieces of a section back together, without the overlaps, gives the section's text.
- Added Nov 19 (decision 18): every chunk in outputs/chunks.json also gets `page`, the printed page where the section starts, for all three parts. For the policies chunks this needs a small change to src/t2a_chunk_policies.py. The review file of the sweep shows it.
- Done when: no empty chunks, ids are unique, 10 random chunks from the two new parts match the PDF when checked by hand, and the baseline CSV exists.

#### Notes for both parts
- Warning: this is the most likely step to run over. If it does, cut Support Services to a few sections first.
- From the proposal (Section 2.3): the splitting is done by pattern on the headings, not by hand. Each chunk keeps its heading, its part of the handbook, and a unique ID.
- Added Nov 16, after T1: start from rag/src/t1_conduct_baseline.py. Remove footnotes the same way (by font size, after checking the font sizes of each part first, because they may differ from the conduct pages) and list them with the chunk they fall in. Do not fix headings or text by hand (decision 13). If a rule cannot find a heading, leave it empty and report it.
- Added Nov 16: the review page found these counts by heading, which can be used as a check: conduct rules 28 sections, Anti-Sexual Harassment Code 33 sections, fraternity rules 34 sections in 8 rules, RA 8049 rules 17 sections numbered straight through its 4 rules, Academic Information 28 main headings.

### T2d. One chunking script per layout (about 1.5 h, Nov 24, before T2c)
- Done on Nov 24 and checked by the main session. Three things Ezra changed in the T2d session: the reference line under the Nota Bene stays in `hazing-nota-bene`, baseline.csv has no column for the question set (the labels made the printout hard to follow; the order of the twelve questions tells the sets apart), and the word count check was a one-off that is not kept as a script.
- Added Nov 24 (decisions 28 and 29). It runs before T2c, although its letter comes after.
- Why: the two chunking scripts each serve several layouts through switches (a font size per part, a footnote rule that is on or off, a "no headings" flag, an end marker per document), and their names say which task made them, not what they do. Ezra wants code that reads top to bottom and that he can defend.
- This is a reorganization of working code, not a new chunker. The logic in src/t2a_chunk_policies.py and src/t2b_chunk_all.py is correct and checked. Move it, do not rewrite it from nothing.
- The files to end up with, all inside src/:
  - chunkers/pdf_reader.py. The one step every chunker shares: it turns pages of the PDF into printed lines. The PDF library gives small fragments, each with a position, a font size and a bold flag, and one printed line often comes as several fragments. This file joins the fragments at the same height into one line, drops the page header and footer, and gives back each line with what a chunker needs to judge it (its text, font size, bold or not, printed page). It decides nothing about headings, sections or footnotes.
  - chunkers/policy_sections.py. The conduct rules and the Anti-Sexual Harassment Code: plain "SECTION N." sections with a heading.
  - chunkers/policy_fraternity.py. The fraternity rules: 8 chapters ("Rule I" to "Rule VIII"), the numbering starts again in each, the sections have no headings, and Rule I has an opening paragraph before its first section.
  - chunkers/policy_hazing.py. The hazing rules: 4 chapters, the numbering runs straight through, the sections have headings, and a note ("NOTA BENE") comes after the last section.
  - chunkers/policy_documents.py. The 7 documents with no numbered sections. Each is one chunk.
  - chunkers/academic.py. Academic Information: bold headings in capital letters, plus the four run-in headings under Scholastic Delinquency.
  - chunkers/support.py. Support Services: the 9 headings of the table of contents.
  - build_chunks.py. Runs the six chunkers in handbook order, applies the corrections file, counts the tokens and writes the output files.
  - search.py. Splits a long section into pieces, builds the index, ranks the sections (decision 25). These are the functions `split_into_pieces`, `build_index` and `rank_sections` from the old T2b script. T4 imports them from here.
  - baseline.py. Runs the baseline questions on the whole handbook.
- Each chunker has its own page range and title strings as constants at the top, and its own loop over the lines. Some lines of code will repeat across the six files. That is wanted. Each file must read top to bottom with no special case for another layout.
- The test for the shared file: if a function in pdf_reader.py needs a switch or an extra argument to serve two chunkers differently, it does not belong there. The two old scripts read the page a little differently (the T2b one drops fragments under 7 pt and reports the bold words at the start of a line). Where they differ, the difference goes into the chunker that needs it.
- Work in two steps, in this order.
  1. Same output first. With no rule changed, the new scripts must write an outputs/chunks.json that is the same as the committed one, byte for byte (`git show HEAD:rag/outputs/chunks.json`). Do not go on to step 2 before this holds. Say in STATUS.md that it held.
  2. Then the two rule changes of decision 29, and nothing else:
     - The text of each of the 7 whole-document chunks starts with its title: the title, one space, then the text as it is now.
     - Text outside every section becomes a chunk of its own, in its place in handbook order. Five chunks: `ash-preamble` (the approval line and the opening sentence, before ash-1), `fraternity-preamble` (the approval line and the "Whereas" clauses, before the first Rule), `fraternity-I-preamble` (the opening paragraph of Rule I, before fraternity-I-1, with Rule I as its chapter), `hazing-preamble` (the line in brackets and the "Whereas" clauses, before hazing-1) and `hazing-nota-bene` (from "NOTA BENE" to the end of that note, after hazing-17, with "NOTA BENE" as its heading and at the start of its text). The four preambles have an empty heading. The texts of the four preambles are the four rows of the old outputs/t2a_left_out.csv.
     - Footnotes stay out (decision 12). Titles of parts, documents and chapters stay in their fields. The "SECTION N." label is still cut.
- The corrections file: data/chunk_corrections.csv with the columns id, find, replace, why. build_chunks.py applies each row to the text of that chunk and stops with an error if `find` is not in the text exactly once. The file starts with the header only. No correction exists yet, and only Ezra decides one.
- Output files, all in outputs/, with no task number in any name:
  - chunks.json: 165 chunks with id, heading, part, document, chapter, page, text and tokens, as now.
  - footnotes.csv: the 17 removed footnotes and the chunk each one falls in.
  - long_sections.csv: the chunks over 512 tokens, with id, heading and tokens.
  - part_stats.csv: chunks, shortest, median, longest and count over 512 for each part.
  - baseline.csv: from baseline.py.
- search.py, when it is run by itself, builds the index on outputs/chunks.json and prints the checks of decision 25: every piece is at most 512 tokens with the model's own 2 tokens counted, the pieces of every section join back into its text, and how many pieces each long section got.
- baseline.py: the same twelve questions as in the old T2b script, word for word, with the column that says which set a question is from. One run, on the whole handbook. The run on only the 28 conduct sections is dropped (Ezra, Nov 24). Columns: set, question, top 5, and yes or no and the rank for conduct-2 and conduct-25. The numbers will differ a little from the T2b table, because 7 texts changed and 5 chunks were added. Put the new table in STATUS.md next to the old ranks.
- Delete, with a plain `rm` and without staging anything: src/t0_check_pdf.py, src/t1_conduct_baseline.py, src/t2a_chunk_policies.py, src/t2b_chunk_all.py, and in outputs/ the files chunks_conduct.json, chunks_policies.json, t1_baseline.csv, t1_footnotes.csv, t1_long_sections.csv, t2a_footnotes.csv, t2a_left_out.csv, t2a_long_sections.csv, t2_baseline_full.csv, t2b_footnotes.csv, t2b_long_sections.csv and t2b_part_stats.csv. Fix the line in rag/README.md that names src/t0_check_pdf.py.
- Code style: CLAUDE.md, and Ezra's spacing as in the two old chunking scripts (read them before deleting them). No comments and no docstrings. Black formatting.
- Do not: change any chunking rule beyond the two in step 2, split Support Services finer than the table of contents, touch rag/prompts/, the paper, this plan or CLAUDE.md, add a library, commit or push.
- If the same output in step 1 cannot be reached without a switch in the shared file, or anything in the old logic looks wrong, stop and tell Ezra.
- Done when, all run from inside rag/ and shown to Ezra:
  1. `python src/build_chunks.py` writes 165 chunks, with no empty chunk and no repeated id.
  2. Against the committed chunks.json: the 153 chunks that are not whole documents are the same in every field. Each of the 7 whole-document chunks differs only in its text, which is now its heading, one space and the old text, and in its token count. The 5 new chunks have the ids above and sit in the right place in the order.
  3. Every word printed on the pages of the three parts is in a chunk, or is a title of a part, a document or a chapter, a "SECTION N." label, or one of the 17 footnotes. Count the words of the PDF pages against the chunks to show it.
  4. `python src/search.py` prints its checks, and both hold.
  5. `python src/baseline.py` writes outputs/baseline.csv.
  6. No file in src/ or outputs/ has a task number in its name, and nothing reads a deleted file.
- STATUS.md entry as always, with "Differs from the proposal".

### T2c. Gold list sweep (about 2 h, after T2b, before Nov 25)
- Added Nov 19 (decision 16). It makes the answer key that T3 uses for recall and T5 uses for drafting questions.
- Needs first: outputs/chunks.json with the 165 chunks of T2d (not the 160 of T2b), the three prompt files in rag/prompts/ checked by Ezra, and ANTHROPIC_API_KEY in .env. The three examples in reference_definition.md that waited for Academic Information ids were filled in by the main session on Nov 24 (academic-25 to academic-24, academic-5 to academic-26, and academic-12), and each sentence was checked to be inside its chunk. If one of these is missing, stop and tell Ezra.
- Changed Nov 19 and Nov 23 (decisions 18 and 19). The prompt text is in three files in rag/prompts/. The script reads them and does not carry its own copy of the text. Do not change the prompt files. If one looks wrong, stop and tell Ezra.
- Do: one script, src/gold_sweep.py, with two steps. (No task number in the name, decision 28.)
  1. Reader. For each chunk, one call to Claude Sonnet 5.5 (`claude-sonnet-5-5`). The system prompt is reference_definition.md, then reader_instructions.md, then every section of the handbook with its id, heading, page and full text. The user message names the one chunk to read. It returns a list of records: quote, target_id, label, note. The script adds the source id.
  2. Evaluator. For each record that passes the checks, one call to Claude Opus 5.5 (`claude-opus-5-5`). The system prompt is reference_definition.md, then evaluator_instructions.md. The user message has the quote, the full text of the source chunk, and the full text of the target chunk or the name of the document. It does not get the reader's label or the reader's note. It returns is_reference, target, label and reason.
- Use the anthropic package that is already in requirements.txt, with structured outputs, so every reply is valid JSON in the fields above. Check the current SDK documentation for the exact calls. Do not write them from memory.
- Checks the script does by itself, with no model, because a model can make up a quote or a section id that looks real:
  1. Source id. The reader does not output it. The script knows which chunk it sent and fills it in.
  2. Quote. It must appear in the text of the source chunk, letter for letter, after runs of spaces are made into one space. A record that fails is marked, is not sent to the evaluator, and stays in the review file.
  3. Quote length. Over 300 characters, the record is marked.
  4. Target id. It must be a real chunk id, one of the four document names (conduct, ash, fraternity, hazing), or unknown. The answer form of the reader only allows these values, and the script checks again.
  5. Same section. A record whose target is its own source is marked and not sent to the evaluator.
  6. Copies. Two records with the same source, target and quote are kept once. If they differ only in the label, the stronger label is kept (explicit, then implicit, then term).
  7. Outside documents. A quote that contains "Republic Act", "R.A.", "RA" with a number, "BOR", "Presidential Decree", "Executive Order" or "Memorandum" gets a flag. It is only a flag and not a rejection, because one document in the handbook is itself named after Republic Act No. 8049.
- The verdict of each record is worked out by the script from the evaluator's answer and the reader's label:
  - correct: is_reference is true, the target is right, and the two labels are the same.
  - wrong_label: is_reference is true and the target is right, but the two labels differ.
  - wrong_target: is_reference is true and the target is wrong.
  - not_a_reference: is_reference is false.
  - unsure: the target is unsure.
  - failed_check: the record failed check 2, 3, 4 or 5 and was not sent to the evaluator.
- Keep the two model names as two constants at the top of the script, so they can be changed in one place (see the fallback in decision 16). The first part of every call is the same text (the definition file and the id list), so prompt caching may be used to lower the cost, but only if it stays simple.
- Cost: first run it on 5 chunks only. Show Ezra the records, the token counts and the estimated cost of the full run, and wait for Ezra's OK before the full run. Never print or commit the API key.
- Output: outputs/gold_review.csv with one row per record: the source id with its heading and page, the quote, the text around the quote (about 200 characters on each side, taken from the chunk by the script), the target id with its heading and page, the reader's label and note, the flags from the checks, the evaluator's answer and reason, the verdict, a column that says if the row is in Ezra's check (decision 17), and two empty columns for Ezra (ezra_verdict, ezra_note). Also outputs/gold_review.html, a plain HTML page with one block per record, in the same order and with the same row number as the CSV: the full text of the source chunk with the quote marked, next to the full text of the target chunk. No library is needed for it. Also print the number of records per label and per verdict.
- Also output: outputs/gold_sections_to_read.csv with 30 random chunk ids for Ezra to read in full (decision 17). Use one fixed random seed for this and for the term sample, and write the seed in STATUS.md.
- Done when: every chunk was read, every record has a verdict, the CSV exists, and the counts are in STATUS.md.
- After the task, by hand (Ezra): check the records in outputs/gold_review.csv as agreed in decision 16. The checked list is then saved as data/gold_references.csv. Its rows already have chunk ids, so the step in T3 that matches gold rows to chunks by their quoted sentence is not needed.

### T3. Reference graph (about 2 h, Nov 19 or Nov 25)
- Input: outputs/chunks.json.
- Do: explicit references by regex, resolved inside the same document. Implicit references by patterns and RapidFuzz matching to headings. Skip references to outside laws. Save outputs/edges.csv with source, target, type, and the matched text. Build the outgoing and incoming dicts.
- Done when: the edge conduct-25 -> conduct-2 exists, no edge points to an outside law, and Ezra has checked every edge by hand and filled in a "correct" column. Precision is then computed from that column.
- What the proposal promises (Section 2.4 and Section 3). Both kinds of references must be found automatically. The hand list of implicit links from the planning chat is only for planning and does not replace this step.
  1. Explicit patterns named in the proposal: "Section 2 (a)", "Sections 3 and 4", "the preceding section". Forms also seen in the handbook: "Sec. 20", "section 4 (c)", "Sections 3 and 4 hereof", "Rule I, Section 1". A section number is linked to that section in the same document where the reference appears. "The preceding section" is linked to the section right before it in the same document.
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
- Added Nov 23, from T2a:
  1. In the fraternity rules the section numbers start again at 1 in every Rule (chapter). A "Section 2" with no Rule named is linked to Section 2 of the same Rule, not only the same document. Forms with a Rule number exist and need the Rule to find the id: "Rule IV, Section 4" in fraternity-II-1, "Rule I, Section 1, (I) of these rules" in fraternity-VI-5, and "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities..." in org-guidelines.
  2. "The SDT Rules" means the conduct rules. The footnote that says so is removed from the text but listed in outputs/footnotes.csv (outputs/t2a_footnotes.csv before T2d). fraternity-VII-1, VII-3, VII-4, hazing-14 and hazing-16 use the name.
  3. The Privacy Notice chunk has section numbers of outside laws only ("Section 9 of RA 9500", "Sec. 11 (f) of the DPA"). They must be skipped like the other outside laws.
  4. Do not match on Rule titles (decision 22).
- Also save for the descriptive statistics (proposal Section 3): the number of explicit and implicit edges, the number of incoming and outgoing references per section, and the most-referenced sections.

### T4. Three retrieval conditions (2 h, Nov 25)
- Do: functions for (a) top-k, (b) top-k plus top-m neighbours ranked by the same similarity score, (c) top-(k+m). k and m in one config.
- Added Nov 24: the index and the ranking come from src/search.py (T2d). Import them, do not copy them. The script gets a plain name with no task number.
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
- Code style for every session (changed Nov 24, CLAUDE.md is the full version): small functions, plain names, scripts named by what they do and not by task number, one small script per layout or job, no comments and no docstrings. Ezra has to be able to explain the main logic and the interesting parts, not every line.
