# CMSC 197 Mini-Project: Implementation Plan (draft v2, Nov 16)

This is the shared plan. Every Claude Code session should read this first, do ONE task, and stop.
Scope is fixed by the approved proposal. Do not add anything from the CUT list in the project instructions.

## Deadlines (from Ezra's calendar)
- Tue Nov 24: progress report 1 (informal: Ezra tells Ma'am Ambita where the project is, no document needed)
- Thu Nov 26, 11:59 pm: paper presentation slides PDF
- Fri Nov 27, 10:00 am: paper presentation (Laksono & Rijati)
- Tue Dec 1: progress report 2 (informal, same as the first)
- Fri Dec 4, 10:00 am: final presentation. The write-up is due the same day (confirmed by Ezra on Nov 16).
- Changed on Dec 2 (Ezra): the deadline moved to Tue Dec 8. Ezra still wants to be done by Dec 4. Nothing is dropped because of the date.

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
1. Decided on Nov 29. See decision 46.
2. Decided on Nov 24. See decision 32.
3. Decided on Nov 23. See decision 25. Ezra still wants to be asked before any part of it is changed (the piece size, the overlap, where a section is cut).
4. Decided on Nov 29. See decision 45.
6. Decided on Nov 24. See decision 34.
7. Whether to use the form-reference fallback below. Not now (Ezra, Nov 24): nothing has been tested yet, and the main comparison runs on the explicit links. Look at it again only after the first full results, and only if there is time.
8. Decided on Nov 19. See decision 15.
9. Decided on Nov 24. See decision 31.
10. Decided on Nov 24. See decision 31.
11. Decided on Nov 23. See decision 22.
12. Decided on Nov 23. See decision 23.
13. Decided on Nov 29. See decision 47.
14. Decided on Nov 29. See decision 48.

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
12. Footnotes are removed from all chunks (decided Nov 16, after T1). Since Nov 24 the count is 16 (14 in University Policies, 2 in Academic Information), and the marks they leave in the text are dropped too (decision 33). The paper says that footnotes were dropped, and that one of them had real content: "For U. P. Visayas, cases of cheating will go directly to the Student Disciplinary Tribunal (SDT)" (footnote of conduct Section 25).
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
31. What the reference-finding program covers (decided by Ezra, Nov 24). The counts come from a search of the 165 chunks.
    - A reference with more than one target gets one edge per target. "Sections 3 and 4 hereof" in hazing-5 gives two edges.
    - A reference to a whole document is not an edge and is not used in the search. Nine sections have one: "the SDT Rules" (the conduct rules) in fraternity-VII-1, VII-3, VII-4, hazing-14 and hazing-16, "the Revised Rules and Regulations" (the fraternity rules) in hazing-9, hazing-11 and hazing-13, and a list of three documents in soa-policies. Ezra first thought of linking such a section to every chunk of the named document and letting the similarity score pick. It was dropped: it would add about 300 edges next to about a dozen real section-to-section links, every conduct section would get the same six extra neighbours competing for the 3 slots, and most of these references name no particular section. They are counted from the answer key, where their target is the document name, and the paper says the method follows only references to a section.
    - A reference to a page number is added to the patterns. There is one in the corpus: "Please see the Updated List of Requirements on page 126" in soa-policies, which points to soa-requirements. A page reference is linked to the chunk that starts on that printed page, and only when exactly one chunk starts there. "page 6 of the minutes of the 946th BOR meeting" in special-power names an outside document and must give no edge.
    - A reference to a section of another document is not added. There is one: "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities..." in org-guidelines, which points to fraternity-VI-5. Catching it needs a table of document names for a single link. It is reported as a miss.
    - Rows 25 and 26 in docs/PROPOSAL-CHANGES.md.
32. (Replaced on Nov 29 by decision 48: no fill.) When the search that follows references has fewer than m linked sections to add, the empty slots are filled with the next most similar sections that are not already in the result (decided by Ezra, Nov 24). So this search and plain search with k+m always return the same number of sections, 8 with k=5 and m=3, which the proposal promises in Section 2.5. When no section in the top k has any link, the two searches return the same 8 sections. Row 27 in docs/PROPOSAL-CHANGES.md.
33. Fixes to the chunks after the second opinion (decided by Ezra in the T2e session, Nov 24, checked by the main session). The second opinion read printed pages 16 to 167 as pictures. 162 of 165 chunks agreed with its own list on start page, heading, first words and last words, and no text was missing, extra or out of order on the pages it checked. It gave 32 findings in outputs/second_opinion/differences.csv.
    - Fixed by rule, in the chunkers: the line right under a document title is never a footnote. This brings back the approval line of the SOA policies ("Approved as per Chancellor's NOA 23-1540..."), which the footnote rule had removed because its print is small. So 16 footnotes are removed, not 17.
    - Fixed by rule, in the three policy chunkers: the footnote marks left in the text are dropped ("*", "**", "***", "[*—]", "*—"), because their footnotes are gone. They were in conduct-2, conduct-4, conduct-25, org-guidelines and fraternity-IV-7.
    - Fixed one by one, in data/chunk_corrections.csv: 11 web links that wrap over two or more printed lines and got a space at each line break (one in academic-5, ten in privacy), and the heading of hazing-12, which was cut at the period inside "U.P". The corrections file now has the columns id, field, find, replace, why, where field is text or heading. It has 12 rows.
    - Left as they are, as known limits: text printed in two columns side by side is read across the rows (the grading scale in academic-18), the heading of hazing-14 is cut at its first dash, the note at the end of the fraternity rules stays a removed footnote, conduct-3 has no heading (decision 13), and words that are inside a picture are in no chunk (the enrollment flowchart on page 27, the decision tree on page 35, four pictures in Library Services).
    - Also left as they are, by Ezra on Nov 24 after the main session explained them: academic-21 (Scholastic Delinquency) holds only its heading and one opening sentence, because its four rules are chunks of their own (decision 27) and its decision tree is a picture. The three general paragraphs printed after the fourth rule sit at the end of academic-25 (Permanent Disqualification), because a chunk runs until the next heading. Moving them with two correction rows was offered and Ezra said no.
    - The fixes came from the page and not from any search result. They still moved the baseline, because dropping a few marks moves where a long section is cut into pieces. For the beer in the dorm question conduct-25 went from rank 30 to rank 12. Rows 1, 23 and 28 in docs/PROPOSAL-CHANGES.md.
34. Two choices Ezra made in the T3 session (Nov 24).
    - The fuzzy threshold is 90. Of the 38 implicit candidates only two score 100, and both are real: "the rules on academic load" (academic-12 to academic-3) and "the rules on Dismissal" (academic-25 to academic-24). The next best score is 74.4, so any value from 75 to 100 gives the same two edges. The value was picked before any search was run.
    - The 7 edges from `hazing-nota-bene` stay in the graph. They are section numbers of RA 11053 that the patterns read as sections of the hazing rules. No special case is written for them. Ezra marks them wrong in the hand check, and they count against precision.
    - The graph on Nov 24: 28 edges, 26 explicit and 2 implicit. 9 hits got no edge because they name another document or sit in a document with no numbered sections. The files are in outputs/references/ (Ezra asked for the folder), and the hand check goes in data/edges_checked.csv.
    - With 2 implicit edges the trigger of the form-reference fallback (fewer than 5 correct implicit edges) will fire. Open decision 7 is still open.
35. Links stay per section when a long section matched on one piece (Ezra, Nov 24, after reviewing T4).
    - Ezra's finding: the graph is per section, but the search matches on pieces (decision 25). When one piece of a long section gets it into the top 5, the reference search follows every link the whole section has, also the ones named only in its other pieces.
    - Measured by the main session on the 12 baseline questions. Only 3 long sections have outgoing links: conduct-25 (4 pieces: pieces 1 and 2 name only Section 2, piece 3 names Sections 2, 18 and 20, piece 4 names none), soa-policies (both pieces name the target) and hazing-nota-bene (the 7 wrong links). 4 of the 12 questions got a section added through conduct-25 that the matching piece does not name.
    - Kept, because the result is the whole section, so the reference is in the text that is returned. A short section can also match on one sentence and have its reference in another. A rule per piece would depend on where the 510-token cut falls.
    - It is noted in the paper as a limit (Ezra asked for this). Row 33 in docs/PROPOSAL-CHANGES.md. Nothing in the code changes.
36. The paper shows how another reader can use the method on their own corpus (Ezra, Nov 24, after his adviser's feedback).
    - The adviser's point: the chunking is written for this handbook only. She called it a nice-to-have, not a need.
    - The paper says which part is the same for any corpus (one chunk per section, the graph of references, the three ways of searching) and which part a reader must supply (where a section starts, what a reference looks like and which section it points to). The rules of a chunk (decision 29) are given as the general recipe.
    - A chunker that works on any document is future work, not built. So is a run on a second corpus.
    - Two cautions that hold for the paper. "Works on other data" is not tested until a second corpus is run, so the paper says the method is built to be moved, not that it was moved. "Policy documents benefit most" is not a result until the test has run, so before that the paper only says what kind of document the method is meant for: numbered sections that refer to each other.
    - Ezra's rule for the paper, Nov 24: every claim is checked before it stays. It needs a real source that says it, or a result of this project that shows it. The wording waits for the sitting on the whole log (row 34 in docs/PROPOSAL-CHANGES.md).
37. The reference finding gets one file for the handbook, so another corpus can bring its own (Ezra, Nov 24). It holds the patterns for numbered references, the pointing phrases of the fuzzy matching ("the rules on", "subject to", "as provided in"), and the step that turns a match into a chunk id. It is done only after the numbers are locked in T7, and the graph must come out the same. Task T8.
38. The search stays embeddings only, and the paper says how that differs from Laksono and Rijati (Ezra, Nov 28).
    - Their three conditions sit on a hybrid search: BM25 keyword search plus embedding search, joined by Reciprocal Rank Fusion. This project uses embedding search only, as the proposal planned. Hybrid search stays on the CUT list.
    - The paper gets two or three sentences on it, with their own numbers (Recall 0.904 for the hybrid, 0.879 for embeddings alone, read from their Table II). Draft wording is in row 35 of docs/PROPOSAL-CHANGES.md and waits for the sitting.
    - What it means for the results: they show what references add on top of an embedding search only.
39. Ezra's two hand checks are done on one page that works on a phone (Ezra, Nov 28).
    - The page is the artifact "Handbook Hand Check" (https://claude.ai/artifact/7JUN9DK6abP6s24nqS1pNL). It has the 28 links of data/edges_checked.csv, the 111 records of outputs/gold/gold_review.csv that are in Ezra's check (64 explicit or implicit, 47 term sample), and the 30 chunks of outputs/gold/gold_sections_to_read.csv. Answers are saved in the artifact, so the check can go on from any device.
    - What Ezra answers. For a link: yes or no. For a record: what the sentence is (explicit, implicit, term, or not a reference) and whether the target is right, with the right target if it is not. For a chunk: nothing missed, or a note on what was missed.
    - The page only collects the answers. When Ezra is done, the main session reads them from the artifact and writes them into the `correct` column of data/edges_checked.csv and into data/gold_references.csv. Ezra looks over both files before they are committed.
    - The old page "Handbook Reference Review" belongs to the first answer key, which decision 16 replaced. It is not used.
40. Explicit means the number is given. Everything else that sends the reader to another section is implicit (Ezra, Nov 28).
    - Explicit: the sentence gives the label and number of the target, like "Section 2 (a)", "Sec. 20" or "Rule IV, Section 4". A page number counts too ("page 126").
    - Implicit: the sentence sends the reader to another section and gives no number. Four kinds are in the handbook: it names a heading ("the rules on Dismissal"), it points by position ("the preceding rule", "the following minimum standards"), it names a whole document ("the SDT Rules"), or it can only be followed by understanding the sentence ("subject to validation").
    - Where it comes from: both source papers call a reference explicit when it uses the number (Prior et al., "name the target provision directly, as in § 437 BGB"; Sannier et al., "defined using the alphanumeric labels of the legal text"). Sannier et al. give "this section" and "the following paragraphs" as implicit.
    - What changes: the 2 links found by "the preceding rule" and "the preceding section" (academic-24 to academic-23, fraternity-I-2 to fraternity-I-1) were labelled explicit and become implicit. The graph then has 24 explicit and 4 implicit links, and of the 21 correct ones 17 are explicit and 4 implicit. Task T3b.
    - The answer key sweep is not run again. Its two models worked with the older wording, where a position counted as explicit. Ezra's hand check sets the label of each record by this rule. rag/prompts/reference_definition.md keeps the wording the models saw, and a note at its top says so.
    - What the program can find: explicit ones, implicit ones that name a heading, and "the preceding". It cannot find the ones that name a whole document (the target is not one section) or that need the sentence to be understood. The paper reports this as the answer to the second research question.
41. Patterns may be added when they reach a real link (Ezra, Nov 28). Tested the same day in a scratch run by the main session: 18 more pointing phrases ("in accordance with", "pursuant to", "under", "as defined in" and others) gave 190 candidates and no new correct link at any threshold that keeps the wrong ones out. The one link a pattern can still reach is a section number that names another document of the handbook: "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities" in org-guidelines, to fraternity-VI-5. It is added in task T3b.
    - Ezra's 28 answers on the links are in data/edges_checked.csv since Nov 28: 21 yes and 7 no (the hazing note). Precision is 21 of 28 (75.0%).
42. Scholastic Delinquency stays five chunks, and its opening sentence is not a reference (Ezra, Nov 28).
    - Ezra asked whether the five chunks (academic-21 to academic-25) should be one. They stay as they are. A merge would turn 2 of the 4 implicit links into pointers inside one section ("the preceding rule" and "the rules on Dismissal", the proposal's own example), change the ids of the seven chunks after it, and redo the index, the graph and the search results.
    - Rows 13 to 16 of the answer key (academic-21 to each of its four rules, by "subject to the following minimum standards:") are marked "Not a reference". The sentence is a heading introducing its own parts. That is the structure of the document, and no other opening chunk is linked to its sections. This replaces Ezra's choice of Nov 24 to count them as four explicit links. Ezra sets the four on the check page himself.
    - The paper names the weak spot: the chunk of the heading holds only the title and one sentence (34 tokens), so a general question about scholastic delinquency can return a chunk with almost nothing in it. Row 39 of docs/PROPOSAL-CHANGES.md.
43. The paper describes how the answer key was made (Ezra, Nov 28, decided by himself and not held for Ma'am Ambita).
    - What it says: one model listed the candidate references, a second model judged each one, a script ran its own checks, and Ezra checked all explicit and implicit records, a sample of the term records sized by a formula, and 30 chunks read in full.
    - Why: recall cannot be reported without saying where the answer key came from. The limits go in with it: drafted by models, checked by one researcher who also built the system (rows 10 and 40 of docs/PROPOSAL-CHANGES.md).
    - This ends the hold in decision 16. Ezra can still tell Ma'am Ambita at the Dec 1 progress report.
44. The test for the three labels, by the words of the sentence only (Ezra, Nov 28). It sharpens decisions 15 and 40.
    - Explicit: the sentence gives the number of the target.
    - Implicit: no number, but the sentence points to a text. It has a word for a text or a place in one: rule, rules, provision, section, Code, guidelines, regulations, "as provided", "as defined in", preceding, following, foregoing, below, herein. Three kinds: it names a heading ("the rules on Dismissal"), a position ("the preceding rule"), or a whole document ("the SDT Rules").
    - Term: no number and no word for a text. The sentence only uses a concept that another section is about (its heading, or what it defines), as in "they may apply for leave of absence (LOA)".
    - Anything else is not a reference.
    - In short: explicit and implicit refer to a text, with or without its number. A term refers to a thing, and some section is about that thing.
    - The fourth kind of implicit in decision 40 ("only by understanding the sentence") is dropped. Such a sentence is a term, or not a reference. Example: "Courses taken outside the University are subject to validation" is a term.
    - The paper says that in the wide sense of Prior et al. a term mention is an implicit reference too, gives the share of each of the three, and says term mentions are not put in the graph. That a graph with every term mention would mostly add noise is said as something to expect, under future work. It was not tested.
    - Ezra labels the answer key by this test. The models' labels came from the older wording and are not redone. On the answer key as the models left it, 26 of the 31 implicit records have a text word and 5 of the 92 term records do.

45. (The groups and the drafting from links are replaced by decision 50, later on Nov 29.) The test questions (Ezra, Nov 29). It closes open decision 4 and replaces the three groups of the proposal.
    - Single-hop and multi-hop questions come in equal numbers, as in Laksono and Rijati (20 single-hop, 14 multi-hop with an edge, 6 without). There is no fixed total. Ezra, Nov 29: more than 40 is fine, and the more even the better.
    - A multi-hop question is put in one of three groups by the answer key (`data/gold_references.csv`, Ezra's labels) and by nothing else: its two needed sections are joined by an explicit reference, by an implicit reference that points to one section, or by no reference at all.
    - Whether the program found the link plays no part in drafting, checking or grouping a question. After the questions are fixed, the evaluation marks each linked question as "link in the graph" or "link not in the graph" from `outputs/references/edges.csv`. The expectation, written down before any run: the reference search helps on questions whose link is in the graph, and does not help on single-hop questions, on questions with no link, or on questions whose link the program missed.
    - Every link of the answer key gets a question where a natural one exists: up to 18 explicit and up to 12 implicit, so no link is picked over another. The no-link group has 6 (the main session's number, taken from Laksono and Rijati; Ezra has not confirmed it). The single-hop count is matched to the multi-hop total, so about 30 to 36 each.
    - The paper names the model that drafted the questions (Claude Opus 5.5 through the Claude API, unless Ezra picks another at the first stop of T5).
    - Rows 3 and 125 of the answer key keep Ezra's targets (academic-6 and fraternity-I-1). The second opinion of T2f said otherwise on both.
47. Other values of k and m are tried, as a side table (Ezra, Nov 29). This lifts "sweeps over k or m" from the CUT list, for this table only.
    - Only after T7 has locked the main numbers at 5 plus 3.
    - The table shows Recall, Full-Hit Rate, average sections and average tokens for each setting. It does not replace the main result, and no setting is reported as "the best" result: a setting picked on the same questions it is scored on looks better than it is. The paper may say which setting did best on these questions and that choosing one needs a separate set of questions.
    - The settings: k of 3, 5 and 10 with m of 1, 3 and 5 (the main session's proposal, not confirmed).
    - So the evaluation takes k and m as inputs from the start.
46. The main result is run with 5 results plus 3 added (Ezra, Nov 29). It closes open decision 1. The evaluation also reports, for each way of searching, the average number of sections returned, how many of the added sections came from links and how many from the fill, and the average number of tokens returned per question. The token count is there to show what a longer list costs.

48. The search that follows references does not fill its empty slots (Ezra, Nov 29). It replaces decision 32.
    - It returns the top 5 plus the linked sections it finds, at most 3, so 5 to 8 sections. Plain search with 8 always returns 8. The filled version is not reported at all.
    - The sentence in Section 2.5 of the paper that the two "retrieve exactly the same number of sections" is changed. The paper says instead that the reference search never returns more than plain search with 8, and reports the average sections and tokens of each.
    - How the result is read, written down before any run: if the reference search scores higher than plain search with 8, it does so with the same or fewer sections. If it scores the same, it is the cheaper one in tokens. If it scores lower, the paper says that plain search with 8 had more sections, so the two cannot be told apart on that number alone.
    - The first research question in the paper also says "a baseline that retrieves the same number of sections", and so does the abstract. Both are reworded in the sitting (row 45 of docs/PROPOSAL-CHANGES.md).
    - `src/retrieve.py` still fills today. The change is part of T6.
49. What "the sections needed to fully answer" means (drafted by the main session, agreed by Ezra on Nov 29).
    - Every question has one written answer of one to three sentences that says what the question asks for and nothing more.
    - A section is needed when a part of that answer is stated in that section and in no other. The test: cover the section. If the answer can no longer be written from the handbook, the section is needed.
    - A section that only repeats, gives background, or is about the same topic is not needed.
    - A question is fully answered by a search when every needed section is in what the search returned.
    - A single-hop question has one needed section. A multi-hop question has two or more, and each adds a different part of the answer. A candidate whose answer part can be found in two different sections is fixed or dropped at Ezra's check.
    - Ezra thought about counting "any one of these sections" for a fact that the handbook states in more than one place, and chose to avoid the case: fix or drop.
    - The limits, for the paper (Ezra agreed): "fully" is measured against the written answer, and one researcher judged it. Recall here measures the least a correct answer needs. A section that gives background or is about the same topic could make an answer better, and it is not counted, because the study does not grade answers.
50. The test questions are made again, in a simpler way (Ezra, Nov 29, in the T5 session and then with the main session). It replaces the groups and the drafting of decision 45.
    - What went wrong in the first round: every multi-hop question had exactly two needed sections, 18 of the 38 joined two asks with "and" (two single-hop questions glued together), and the same question came back in several groups. The two-section limit came from the wording of decision 45 ("its two needed sections") and from drafting one question per link. Ezra never asked for a limit.
    - Groups: single-hop (one needed section) and multi-hop (two or more, with no upper limit). The group is not chosen when the question is drafted. It follows from the needed sections.
    - As in Laksono and Rijati (their Section H, read from the PDF on Nov 29): the multi-hop questions are then split into those where at least one pair of needed sections is joined by a reference, and those where none is. Here the reference is one of the answer key (explicit, or implicit to one section). The first kind is split once more by whether that link is in the graph.
    - Explicit against implicit, the second research question, is no longer a group of questions. It is counted per needed section: for each needed section that plain search with 5 missed, was it joined to a returned section by an explicit link, an implicit link or none, and did the reference search bring it back.
    - Questions are not drafted from links. Each is drafted from one seed section as its topic, with the whole handbook as background, and the model is not told how many sections the answer should need. One question is one ask: no "X and Y" questions. Each call sees the questions already written and must not ask the same thing again.
    - The needed sections come from a pass over every section of the handbook, one section per call, so no section is skipped and the context stays small (Ezra's idea). Then the answer is written in parts, and decision 49 decides which sections are needed.
    - Confirmed by Ezra on Nov 29, with a budget of 40 dollars for the round: (a) the 28 single-hop questions Ezra kept in the first round stay as questions and go through the same pass, and the 33 multi-hop ones of the first round are not used; (b) the seed sections of the new round are the sections that take part in a reference of the answer key, one question per section, so that questions land where references are; (c) the pass uses `claude-sonnet-5-5` for the section-by-section step and `claude-opus-5-5` for the answer step.
    - The side table of decision 47 also gets two rows: following only outgoing links and only incoming links, as in the ablation of Laksono and Rijati. Depth 2 stays cut.
51. Twenty and twenty, by a draw (Ezra, Nov 29, in the T5b session; written here by the main session on Dec 2). It adds to decision 50.
    - The test set is 20 single-hop and 20 multi-hop questions. Single-hop questions cannot show an effect of the reference search, so more of them add nothing.
    - More questions were made with the same method to get enough multi-hop ones: the topics are sections that take part in a checked term reference of the answer key, in a fixed random order (seed 197). The model is still told nothing about links or how many sections an answer needs.
    - After Ezra's check, a random draw with a fixed seed picks 20 of the kept single-hop questions, and 20 of the kept multi-hop ones if more than 20 are kept. Nothing is picked by hand. The main session does the draw when it writes `data/questions.csv`.
    - State on Dec 2: 79 candidates, 54 single-hop and 25 multi-hop. Ezra's check had not started (the store collection `answers2` was empty). 6 of the 25 multi-hop candidates have two needed sections joined by an explicit or implicit link of the answer key. Whether those links are in the graph was not looked at, and is not looked at before the check is done.
52. A third round of questions, with two kinds made on purpose (Ezra, Dec 2). It changes two points of decision 50: questions may be drafted from the references again, and the model may be told to aim at an answer that takes more than one section.
    - Why: in the second round only 9 of 25 multi-hop candidates passed Ezra's check, and the main session found 6 of those solid. Most were multi-hop only because the answer said more than was asked. The topics were sections that take part in a reference, so the questions crowded into fraternity and harassment cases.
    - Kind 1, reference questions: one question for each link of the answer key (18 explicit, 12 implicit to one section), whose answer takes both ends of the link. Drafted from the answer key and never from the program's graph, so the links the program missed get a question too. Laksono and Rijati did the same in effect: 14 of their 20 multi-hop questions have a linked pair.
    - Kind 2, everyday questions: the topic is a section of Academic Information or Support Services, the parts students ask about most. The model is asked for a question where the student's situation touches another rule too, as in Ezra's example of a leave of absence for health reasons and graduating with honors. No upper limit on sections.
    - Kept: the 26 single-hop questions Ezra kept in the second round. From the second round's multi-hop: q16, q20, q32, q40, q53 and q70 stay as questions; q76 and q77 stay with fewer needed sections to be settled by the new pass; q59 is dropped.
    - What does not change: every question goes through the pass over all 165 sections, the answer is written in parts, decision 49 decides what is needed, there is no limit on the number of sections, and Ezra checks every candidate. The group follows from the needed sections.
    - The answer step is made stricter: a part belongs in the answer only if the question is not answered without it.
    - Ezra does not write questions himself. The paper says which questions came from which kind.
    - The results table is the one of Laksono and Rijati: single-hop, multi-hop with a link, multi-hop with no link, and the linked ones split by whether the link is in the graph.
    - Postponed until after the first real numbers (Ezra, Dec 2): more link phrases, and term mentions as a second graph. On Nov 28, 18 more phrases gave no new correct link.
53. The three prompts of the question pipeline are made simple, and the one-ask rule is dropped (Ezra, Dec 2). It changes decisions 50 and 52 on these two points.
    - No prompt says anything about the study, the search program or what the output is used for. Each prompt asks for one thing.
    - The drafting prompt: write a question a student would ask and that the handbook answers, in one section or in several, in the tone and style of real students. The style rules Ezra OK'd on Nov 29 stay, in fewer words.
    - The section pass: does this section help answer this student's question, yes or no, with the words copied.
    - The answer step: answer what was asked and nothing more, split the answer into parts, list every section that says each part. This is the one place that cannot be made shorter than that, because decision 49 needs every section of every part.
    - A question may hold two asks ("how do i file a leave and can i still be cum laude"). Such a question is multi-hop almost by its form; Ezra accepts that. The script no longer lists or drops questions with "and".
    - The wording Ezra saw is in the T5c brief. The session writes the files from it and may only change the answer form at the end of each.54. The test set is 25 single-hop and 25 multi-hop questions (Ezra, Dec 2). It replaces the numbers of decision 51; the draw with a fixed seed stays.
    - After the third round, Ezra's check, the strict read and his rewording, 61 questions were left: 36 single-hop and 25 multi-hop (`outputs/questions/roster.csv`).
    - All 25 multi-hop questions go in. A draw of 20 would have thrown away 5 of the questions the comparison depends on.
    - 25 of the 36 single-hop questions are drawn with seed 197, so the groups are even and nothing is picked by hand. The draw: the single-hop ids sorted, then `random.Random(197).sample(ids, 25)`. Left out: q003, q010, q013, q019, q020, q023, q028, q032, q072, q080, q097.
    - `data/questions.csv` was written by the main session on Dec 2 from the roster (question, needed, group) and `outputs/questions/candidates.csv` (answer). The answer of a question the strict read changed may say more than its needed sections do. Answers are not graded.
    - Of the 25 multi-hop questions, 10 have an explicit or implicit link of the answer key between two needed sections (4 explicit, 6 implicit) and 15 have none.
    - Ezra's defence of questions with two asks (Dec 2): the two asks are about one situation of the student and belong together, the way a student would ask them in one message. The paper says this, and says how many of the 25 are of this form.
55. The paper does not cite sources on how students word questions, and does not compare the length of the questions to them (Ezra, Dec 2). It replaces what he asked for on Nov 29.
    - The paper describes the questions the way Laksono and Rijati describe theirs (their Section H, read again on Dec 2: drafted with a language model, checked by one researcher, how many were revised; no prompt, no claim about style, no length). On top of that it gives the model, the instructions the model got (first person, everyday words, no section numbers), the steps that find the needed sections, and how many questions Ezra dropped, reworded or wrote.
    - The paper makes no claim that the questions are worded like those of real students in other studies. What it can say: the researcher is a student of the university and kept only the questions he found natural.
    - The look-up of T5 stays in docs/STATUS.md as a note. Three example questions in `prompts/question_instructions.md` came from it. The paper does not need to say where the examples came from.
56. The demo answers: four questions, each answered twice, once from the sections of the reference search and once from the plain top 8 (Ezra, Dec 3, at the stop of T7 before the paid call). It replaces the three questions with the plain top 5 and the reference search of the T7 brief.
    - No answer from the plain top 5 is shown, because the list of the reference search starts with the same five sections. The file marks which sections were added by a link.
    - The four are the first of each kind in `outputs/results/per_question.csv`, so nothing is picked by hand: q022 (a link brings in a needed section the plain top 8 misses), q068 (the plain top 8 finds a needed section the reference search misses), q079 (all three miss one), q001 (single-hop).
    - Model `claude-opus-5-5`, told to answer from the returned sections only and to name the section behind each statement. The answers are not graded.
    - Jupyter (`jupyter==1.1.1`) is in `requirements.txt` with Ezra's OK, only for the notebook the course asks for.
57. The repo is split into the system and the evaluation, and the leftovers are deleted (Ezra, Dec 3). Task T9.
    - `rag/` holds only the system: the chunkers, the search, the reference finding and the graph, and the reference-aware search (the top k plus the linked sections). Its data is what the system needs (the handbook and the corrections file), and its outputs are the chunks and the references. The plain top 5 and the plain top 8 exist only to be compared against, so they go to the evaluation (Ezra, Dec 3).
    - A second folder at the root, `evaluation/`, holds the experiment: the test questions, the answer key and the hand check of the links, the evaluation scripts, the results and figures, the notebook, the demo answers, and how the data was made (answer key, questions, chunk check).
    - Deleted for good (git keeps them): the files of question rounds 1 and 2, the 12 trial questions, and the old baseline run with its script. The questions carried over from rounds 1 and 2 get no file of their own (Ezra, Dec 3: keep it simple). They are in the final question files, and the `origin` column of `roster.csv` says where each one came from.
    - The paper does not talk about rounds. What it has to say, because 28 of the 50 questions were first drafted in rounds 1 and 2: the questions were drafted in three ways (from one section as the topic, 23 of the 50; from a link of the answer key, 8; from an everyday situation, 18) and one was written by the researcher. Every one of them went through the same pass for its needed sections and the same check. No retrieval was run on any question before the test set was fixed.
    - `CLAUDE.md` gets the new layout from the main session after T9 is checked.
58. The main analysis becomes a same-size comparison, scored by F1 (Ezra, Dec 10, after talking with his adviser). It replaces the comparison of top 5 + 3 against top 8 as the result of the paper.
    - Why (the adviser's two points): questions need one to three sections, so lists of 5 and 8 are long, and a search that returns more sections finds more needed ones only because it returns more. The old quantity control (top 8) always got 3 extra sections while the links averaged about one, so it was not a fair match.
    - What: the reference-aware search starts from top k (k = 1 to 5) and adds the sections linked to them, up to a limit of 1, 2, 3, 4, 5 links or no limit. For each question, semantic search returns exactly as many sections as the reference-aware search did. Both are scored by Recall, Precision and F1, averaged over the 50 questions, with the average number of sections. The Wilcoxon signed-rank test is run on the F1 of each question, one test per row.
    - Dropped from the paper: the top 5 + 3 against top 8 result, Full-Hit Rate, and the token counts. The old result files stay in `evaluation/outputs/results/` as they were.
    - "An all-links vs. similarity comparison" is lifted from the CUT list for this, so the "no limit" table can show that a higher limit stops changing anything on this handbook.
    - Kept for the discussion: the questions whose needed sections are linked in the graph (7 of 7 fully answered), and the other data, to be listed with Ezra before it is written.
    - Built by the main session with Ezra's go on Dec 10: `evaluation/src/compare_same_size.py`, which writes `evaluation/outputs/results/same_size.csv`, and three cells in the notebook.
    - F1 needs its source read before it goes in the paper (Manning, Raghavan and Schutze, Introduction to Information Retrieval, section 8.3); the book's site refused the connection on Dec 10.
59. The comparison is simplified again, the same day (Ezra, Dec 10). It replaces the same-size comparison of decision 58, whose script and file are deleted.
    - The system is one fixed setting: top k (1 to 5) plus up to m links (1 to 5). It is compared with plain search of the top k+m sections, as in the proposal. Recall, Precision and F1, the average sections the system returned, and the Wilcoxon signed-rank test on each question's F1.
    - Split by kind of question: all, single-hop, multi-hop, link in the graph (7), link not in the graph (3), multi-hop with no link (15). And by direction: both, outgoing only, incoming only.
    - No "no limit" row: it has no top k+m to compare with. The CUT list line on all-links stays lifted but unused.
    - The paper does not compare this study with Laksono and Rijati head on. It cites them as related work and where a choice follows them, and describes this study's own decisions, experiments and reasons. Any difference is left for the reader to see.
    - For the paper: the graph numbers, the main table, the split, the directions, two demo answers. The dataset and the limits are covered briefly. The missed-section analysis is dropped.
    - Built by the main session: `evaluation/src/compare_limits.py` writes `evaluation/outputs/results/limits.csv`; the notebook shows it.
60. The comparison stops at 5 sections allowed (Ezra, Dec 10, late night). Every configuration with k + m from 2 to 5 (10 configurations) is reported; the runs from 6 to 10 sections are dropped from the paper.
    - Why (for the presentation only, not written in the paper, as Laksono and Rijati also give no reason for their sizes): every question needs at most 3 sections (25 need 1, 24 need 2, 1 needs 3), so 5 allowed leaves room for two extra. Before this, k and m each ran to 5 only because the proposal started at k = 5, which gave 10 by accident.
    - What it costs: the 7 linked questions are no longer significant anywhere (best p 0.0625, top 3 + 2 against top 5); the paper says the gain is large but not significant.
    - Not in the paper either (Ezra): questions that ask several things at once as a weak point, and the claim that referring sections explain the thing themselves.
61. Full-Hit Rate is taken out of the code too, not only the paper (Ezra, Dec 11). The code goes in the submission zip and should not report a measure the paper dropped. Task T10. This changes the note of decision 58 that the old result files stay as they were: they lose the full hit column, and every other number in them stays the same.
62. New demo answers (Ezra, Dec 11). The old ones were made at the top 5 plus up to 3 links against the top 8, outside the two to five sections of decision 60. The new demo is one question, q022 ("the dean gave me a 2 week suspension, when does it actually take effect"), answered twice: once from reference-aware retrieval at the top 4 plus one link, both directions, and once from the top 5 of cosine similarity search alone. It is the example of Section 4.2 of the paper: the link adds conduct-18, a needed section the top 5 misses. Same model (`claude-opus-5-5`) and same instructions as before. Two paid calls. The old answers are replaced; git keeps them. Task T11.
63. The demo question changes to the beer in the dorm question of the introduction (Ezra, Dec 11, night): "me and my friends were drinking beer in the university dorm, is that okay?" q022 was not relatable and the link helped it at only one configuration. The beer question closes the loop with the introduction: Section 2 is 2nd and Section 25 (Sanctions, the penalty) only 12th by similarity, and at the top 3 plus two links the link from Section 25 to Section 2 brings Section 25 in, while the top 5 takes Academic Load and a fraternity rule instead. It is not one of the 50 test questions, which the paper says in one sentence; the demo is not graded. Configuration: the top 3 plus two links against the top 5, both directions. Two paid calls. The q022 answers are replaced; git keeps them. Task T12.
64. The demo question is reworded to ask for the penalty (Ezra, Dec 11, late night): "me and my friends were drinking in the university dorm, what happens if we get caught?" The T12 wording ("is that okay?") is answered by Section 2 alone, so Section 25 was not really needed. With the new wording Section 2 is 1st and Section 25 is 10th by similarity. Configuration: the top 2 plus three links against the top 5. The baseline top 5 has no Section 25; reference-aware retrieval adds fraternity-I-2, conduct-26 and conduct-25. Starting from the top 3, Section 25 loses the two link slots to fraternity-I-2 (8th) and conduct-26 (9th), and 3.5 says so in one sentence. Every wording tried was checked on the local search before choosing, and the table of them is in NOTES.md. The introduction example uses the same wording. Task T13. In the demo files, "cosine similarity search alone" becomes "the baseline".
65. Code the paper does not use is taken out before the submission zip (Ezra, Dec 11, near midnight). The paper reports only the comparison of `compare_limits.py` at two to five sections allowed, the graph numbers of `graph_recall.py`, the chunk figure of `plot_section_lengths.py` and the demo. The older three-way comparison (top 5, top 5 plus up to 3 links, top 8), the test on Recall, the missed-section analysis, the side table of other k and m, and the Recall figure are removed, and `compare_limits.py` stops at five sections allowed. No number in the paper may change. Task T14.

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
- (Changed in T2e, decision 33: the file now has a field column, text or heading, and 12 rows, and 16 footnotes are removed, not 17.) The corrections file: data/chunk_corrections.csv with the columns id, find, replace, why. build_chunks.py applies each row to the text of that chunk and stops with an error if `find` is not in the text exactly once. The file starts with the header only. No correction exists yet, and only Ezra decides one.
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

### T2e. A second opinion on the chunks (about 1.5 h, after T2d, before the full run of T2c)
- Done on Nov 24, commits `8083f2e` and `4a71159`, checked by the main session. Its three files are in outputs/second_opinion/ as chunks.csv, hard_pages.csv and differences.csv, not under the names used below (Ezra asked for the folder). Unlike what this task says, the session also made fixes, each one on Ezra's word in that session. They are decision 33.
- Added Nov 24 (decision 30). The point: every check so far compared the chunks with text that the same PDF library took out of the file. If the library reads a table or a page in the wrong order, all those checks agree and all are wrong. This task looks at the printed pages themselves.
- This session checks. It changes nothing: not outputs/chunks.json, not the scripts in src/, not data/chunk_corrections.csv. Only Ezra decides a fix.
- Stay independent. Do not open src/chunkers/, src/build_chunks.py, outputs/chunks.json or any other file in outputs/ until step 1 is finished and saved. The rules for a chunk are in decision 29 of this plan, with decisions 12, 20 and 27. Work from those and from the pages.
- The pages: printed pages 16 to 167 of data/upv-student-handbook-for-ay-2024-2025.pdf. A printed page is 4 less than its place in the PDF counted from zero (T0). Look at the pages as pictures, the way a person reads them, not at text taken out by code.
- Step 1, your own list. Go through the pages in order and decide where every chunk starts and ends under the rules. Save outputs/second_opinion.csv with one row per chunk, in reading order: the part, the document, the kind (section, whole document, preamble, note), the heading as printed, the printed page it starts on, its first eight words and its last eight words. The first words follow decision 29: a chunk starts with its own heading when it has one, and a numbered section starts after its "SECTION N." label. Save the file after every document, so nothing is lost if the session runs long.
  - While reading, also note every page where the text could be read in more than one order or is not plain running text: tables, text in columns, lists inside boxes, pictures that hold words, text that is cut by a page break in an odd way. Save these as outputs/second_opinion_pages.csv: the printed page and what is there.
- Step 2, compare. Only now open outputs/chunks.json. Compare the two lists with a small throwaway script outside src/: the number of chunks per document, and for each chunk the start page, the first words and the last words (compare lowercased words only, so quotes and spacing do not count). For every difference, look at the page again and decide which side is right.
- Step 3, the hard pages. For every page in second_opinion_pages.csv, read the text of the chunk that covers it against the picture of the page: is all the text there, and is it in an order a reader would follow?
- Output: outputs/second_opinion_differences.csv with one row per finding from steps 2 and 3: the chunk id, the printed page, what the page shows, what the chunk file has, which one is right in your view, how sure you are (sure, likely, not sure), and a suggested fix in words. If there is no finding, the file has the header only. Do not leave out a finding because it looks small.
- Do not judge a chunk by what it would do to a search result, and do not run a search. Do not propose a different rule for what a chunk is. If a rule gives a chunk that looks wrong on the page, write it as a finding and name the rule.
- Done when: second_opinion.csv covers every page from 16 to 167 with no gap, every difference from step 2 was looked at again on the page, every page in second_opinion_pages.csv was read in step 3, and the counts are in STATUS.md (chunks in your list, chunks in the file, how many agree, how many findings and of which kind).
- After the task: the main session goes through the findings with Ezra. Agreed fixes go into a chunker when they are a rule, or into data/chunk_corrections.csv when they are a one-off (decision 28).

### T2c. Gold list sweep (about 2 h, after T2b, before Nov 25)
- Added Nov 19 (decision 16). It makes the answer key that T3 uses for recall and T5 uses for drafting questions.
- State on Nov 24: the script (src/gold_sweep.py) and a trial on 5 chunks are done and checked by the main session. The full run is not done. Agreed with Ezra or noted in the trial, all now part of this task:
  1. The three output files are in outputs/gold/ (Ezra asked for the folder). The file names stay.
  2. A record whose target is `unknown` is not sent to the evaluator and gets the verdict `unsure` (Ezra's choice).
  3. One record is one link, not one mention. conduct-25 names Section 2 many times and gives one record. Recall in T3 is counted per link.
  4. Each chunk in the reader's prompt also shows its document name.
  5. No refusal fallback to another model. A refused call is printed and the chunk is listed as not read.
  6. Both models run at high effort. Ezra has not confirmed this yet.
  7. The full run reads the chunk file as it is after decision 33 (165 chunks, commit `4a71159`). The main session checked on Nov 24 that the example sentences in reference_definition.md are still inside their chunks. Estimated cost: about 8 to 15 dollars, at most about 25. It needs Ezra's OK.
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
- Output: outputs/gold/gold_review.csv with one row per record: the source id with its heading and page, the quote, the text around the quote (about 200 characters on each side, taken from the chunk by the script), the target id with its heading and page, the reader's label and note, the flags from the checks, the evaluator's answer and reason, the verdict, a column that says if the row is in Ezra's check (decision 17), and two empty columns for Ezra (ezra_verdict, ezra_note). Also outputs/gold/gold_review.html, a plain HTML page with one block per record, in the same order and with the same row number as the CSV: the full text of the source chunk with the quote marked, next to the full text of the target chunk. No library is needed for it. Also print the number of records per label and per verdict.
- Also output: outputs/gold/gold_sections_to_read.csv with 30 random chunk ids for Ezra to read in full (decision 17). Use one fixed random seed for this and for the term sample, and write the seed in STATUS.md.
- Done when: every chunk was read, every record has a verdict, the CSV exists, and the counts are in STATUS.md.
- After the task, by hand (Ezra): check the records in outputs/gold/gold_review.csv as agreed in decision 16. The checked list is then saved as data/gold_references.csv. Its rows already have chunk ids, so the step in T3 that matches gold rows to chunks by their quoted sentence is not needed.

### T3. Reference graph (about 2 h, Nov 19 or Nov 25)
- State on Nov 24: built and committed by the T3 session as `957d497` (src/build_graph.py, src/references/explicit.py and implicit.py). The main session rebuilt it in a scratch folder and got the same four output files. The main session also read the three files: plain functions, no comments, and the fraternity case is its own function. Still to do: Ezra's hand check of the 28 edges in data/edges_checked.csv, and the recall step once data/gold_references.csv exists. T4 reads the graph as the program found it, wrong edges included, because the test is of the automatic method.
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
- Added Nov 24, before the task started (decisions 28 and 31):
  1. Files. No task number in any name. The two kinds of reference are found by two separate files, because they work differently: src/references/explicit.py (numbers and positions: "Section 2 (a)", "Sections 3 and 4", "Rule IV, Section 4", "the preceding section", "the preceding rule", "page 126") and src/references/implicit.py (named rules: the pointing patterns and the fuzzy match to headings). src/build_graph.py runs both and writes outputs/edges.csv. It also has the one function T4 imports, which reads edges.csv and gives back the two dicts, outgoing and incoming. Follow the rule of decision 28: where two documents need different handling (a "Section N" in the fraternity rules is resolved inside the same chapter), write the two cases as two plain functions, not one function with a switch.
  2. One edge per target, page references in, references to another document's section out, whole-document references out (decision 31). Do not build a table of document names.
  3. The hand check does not live in a generated file. outputs/edges.csv is written new on every run and has no hand column. Ezra's check goes into data/edges_checked.csv (source, target, type, matched text, correct), which the script never writes over. When it exists, the script joins the two on source, target and matched text, computes precision from the checked rows, and lists the edges that are not checked yet. When it does not exist, the script says so and stops there.
  4. Recall needs data/gold_references.csv, the checked answer key. If the file does not exist yet, skip the recall step and say so in STATUS.md. Do not use outputs/gold/gold_review.csv in its place, because Ezra has not checked it.
  5. `hazing-nota-bene` holds section numbers of RA 11053 with no law named next to them ("(Sec. 4)", "(Sec. 14)"). They will look like references to the hazing rules. Do not add a special case for this chunk. Show Ezra what the patterns do with it and let him decide.
  6. The session's part is done when edges.csv and implicit_candidates.csv are written, Ezra has picked the threshold, the checks below hold, and the counts are in STATUS.md. Ezra's hand check of the edges comes after the session.
- Also save for the descriptive statistics (proposal Section 3): the number of explicit and implicit edges, the number of incoming and outgoing references per section, and the most-referenced sections.

### T4. Three retrieval conditions (2 h, Nov 25)
- Do: functions for (a) top-k, (b) top-k plus top-m neighbours ranked by the same similarity score, (c) top-(k+m). k and m in one config.
- Added Nov 24: the index and the ranking come from src/search.py (T2d). Import them, do not copy them. The script gets a plain name with no task number.
- Added Nov 24 (decision 32): when fewer than m linked sections exist, fill the remaining slots with the next most similar sections that are not already in the result. Save for each question how many of the m slots were filled from links and how many by the fill, because the paper needs that count. The graph comes from the function in src/build_graph.py (T3).
- Done when: a test shows (b) and (c) return the same number of sections for every question, (b) always starts with the same k as (a), and one worked example is traced by hand.

### T5. Test questions (about 3 h for the session, then Ezra's check; Nov 29 and Nov 30)
- Why: decisions 26, 45, 46 and 49. Read them first. Decision 49 says what a needed section is; put its test in the prompt and on the check page.
- The one rule that must not break: no search is run on a test question in this task, and the session does not open `outputs/references/`, `outputs/retrieval.csv` or `outputs/baseline.csv`. Which links the program found must not be known while questions are drafted, picked or checked. The questions are grounded in the answer key only.
- Read: `data/gold_references.csv` (use the rows with `checked` yes) and `outputs/chunks.json`.
- First step, before any drafting (Ezra, Nov 29): look up how real students word questions like these. About 45 minutes, with web search. Look for datasets of questions students asked a university help desk, chatbot or forum, and for studies of how people word questions to a search or chat system (length, first person, missing context, informal spelling, mixed languages). Keep the searches general: no name, no project details.
  - For each source: title, authors, year, link, what it is, and whether it was read in full, in part or only as an abstract. Only what was actually read may be used. A source that could not be opened is listed as not read.
  - Write the findings in the STATUS.md entry under their own heading, and list which rules of decision 26 they support, which they add to, and which they go against.
  - Do not change decision 26. Put the style rules that follow from the findings in `prompts/question_instructions.md` and show them to Ezra at the stop. If nothing usable is found, say so, and the prompt holds decision 26 as it is.
  - The questions stay in English. If the sources show that students here mix English and Filipino, report it; the main session logs it as a limit.
- Build `src/draft_questions.py`. It drafts candidates with the Claude API, model `claude-opus-5-5` at high effort, with `ask` and `load_api_key` from `src/gold_sweep.py`. Never print or commit the API key. The prompt text goes in `prompts/question_instructions.md` and holds the rules of decision 26 word for word.
  1. Linked multi-hop candidates: one call for each distinct link whose label is explicit (18 links) or implicit with a section as target (12 links). The model gets the text of both sections and the quote, and writes one question a student would ask whose answer needs both sections, the answer, and one line per section on what that section adds. It may answer that no natural question exists for the link. A link whose target is a whole document or unknown is skipped.
  2. Multi-hop candidates with no link: 10 candidates. Two sections that together answer one question, with no record between them in `data/gold_references.csv` in either direction and under any label, term included. The script checks this, not the model.
  3. Single-hop candidates: 45, from sections drawn at random with a fixed seed, spread over the three parts of the handbook by their share of the 165 chunks. The answer must come from that one section.
- Stop once, before the full run: show Ezra what the look-up found and the style rules in the prompt, run 3 calls (one of each kind), show the three questions and the cost so far with an estimate for the rest, and wait for his OK. He may also change the model here.
- Output: `outputs/questions/candidates.csv` with id, kind (single-hop, multi-hop), link (explicit, implicit, none, empty for single-hop), needed (section ids with a space between), answer_key_rows, question, answer, what_each_section_adds, and order. `order` is a shuffled position inside each group from a fixed seed. No column says whether the program found the link.
- The check page: a small private artifact, "Question Check", that works on a phone, with its own saved store (decision 39). Each candidate shows the question, the answer, and the full text of each needed section. Ezra answers keep, fix (he edits the question, the answer or the needed sections) or drop, with a note. Candidates are shown group by group in `order`, with a count of how many are kept in each group. Targets: every linked candidate is checked and all that pass are kept; 6 with no link; single-hop until the count equals the multi-hop total. Put the link in `docs/STATUS.md`.
- The session does not write `data/questions.csv`. The main session writes it from the store after Ezra's check: question, answer, needed, group, link, validated.
- Done when:
  - Every needed id in `candidates.csv` exists in `chunks.json`.
  - Every linked candidate matches a checked row of the answer key with that label, and every no-link candidate has no row between its two sections.
  - No question has a section number or a document name in it.
  - The check page opens, shows every candidate, and an answer is still there after a reload. Say which of these were checked on the live page and which were not.
  - Black passes and there are no comments.
  - `docs/STATUS.md` has the entry, with the tokens and the cost, and how many links gave no natural question.
- Prompt: `Do task T5 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T5b. Test questions, second round (about 3 h for the session, about 15 to 40 dollars, then Ezra's check)
- Why: decision 50. Read it first, then decisions 26 and 49, and the T5 entry in docs/STATUS.md from "Ezra's check, and what it showed" to its end.
- The rule that must not break is the one of T5: no search is run on a test question, and the session does not open `outputs/references/`, `outputs/retrieval.csv` or `outputs/baseline.csv`.
- Keep the first round: `outputs/questions/candidates.csv` and `dropped.csv` are renamed to `round1_candidates.csv` and `round1_dropped.csv`. The store collection `answers` of the check page is not changed.
- Step 1, the questions. Change `src/draft_questions.py` and `prompts/question_instructions.md`.
  - Kept from round 1: the single-hop questions Ezra marked keep or fix (read them from the `answers` collection of the "Question Check" page, with his edits). Only the question text is kept. Their answers and needed sections are made again in step 2.
  - New: one question for each section that is the source or the target of a checked explicit link, or of a checked implicit link to one section, in `data/gold_references.csv`. The section is the topic. The model gets the whole handbook as background, as in round 1, and is not told about any link, any other section, or how many sections the answer should need.
  - Rules for a new question, on top of decision 26 and the style rules Ezra OK'd in round 1: one ask, so no question that joins two asks ("X and Y"); it must not ask the same thing as any question already in the list, and the call is given that list; the model may say that no natural question fits the section.
- Step 2, the needed sections. New script `src/find_needed_sections.py`, new prompt files in `prompts/`.
  - For every question and every one of the 165 sections, one call with `claude-sonnet-5-5`: the question and that one section, nothing else. It answers whether the section states anything a complete answer to the question would use, and if so quotes it. When unsure it says yes.
  - Then one call per question with `claude-opus-5-5`: the question and only the sections that said yes, with their quotes. It writes the answer in one to three sentences, splits it into parts, and lists for each part every section that states it. By decision 49 a section is needed when it is the only one that states some part. A part that two or more sections state is marked for Ezra to fix or drop.
  - The group follows: one needed section is single-hop, two or more is multi-hop.
- Stop once, after a trial on 5 questions (2 kept from round 1 and 3 new): show Ezra the 5 questions with their answer parts and needed sections, how many sections said yes per question, the cost of the trial, and the cost and time estimated for the full run. Wait for his OK. If the estimate is over 40 dollars, say so first.
- Output: `outputs/questions/candidates.csv` with id, origin (round 1 or the seed section), question, answer, needed, group; `outputs/questions/answer_parts.csv` with one row per answer part and the sections that state it; `outputs/questions/section_pass.csv` with one row per question and section that said yes, and the quote.
- The check page: the same "Question Check" artifact, with the new candidates and a new store collection `answers2`. Each candidate shows the question, the answer part by part with the sections that state each part and the quoted words, the needed sections, a mark on every part stated in more than one section, and the sections that said yes but ended up not needed. Ezra answers keep, fix or drop with a note, as before. No tab per group; one list, with a filter for single-hop and multi-hop.
- The session does not write `data/questions.csv`. The main session does, from the store.
- Done when:
  - Every question has a row for each section that said yes, and the number of calls of the section pass equals questions times 165.
  - Every needed id exists in `chunks.json`, and no question has a section number or a document name.
  - No new question joins two asks. Say how this was checked.
  - STATUS.md says how many questions came out single-hop and multi-hop, how many needed sections the largest one has, how many parts were stated in more than one section, and the tokens and cost.
  - The check page shows every candidate, and the old answers are still in `answers`. Say what was checked on the live page and what was not.
  - Black passes and there are no comments.
- Prompt: `Do task T5b only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T5c. Test questions, third round (about 3 h for the session, about 20 dollars, then Ezra's check)
- Why: decision 52. Read it first, then decisions 26, 49, 50 and 51, and the T5 and T5b entries in docs/STATUS.md.
- The rule that must not break: no search is run on a test question, and the session does not open `outputs/references/`, `outputs/retrieval.csv`, `outputs/baseline.csv` or `outputs/results/`.
- Keep what exists: rename nothing of round 1. Copy the second round's `candidates.csv`, `answer_parts.csv` and `section_pass.csv` to `round2_...` names first. The store collections `answers` and `answers2` of the check page are not changed. Copy `answers2` into `data/round2_check.csv`, as was done for round 1.
- Step 1, the questions (`src/draft_questions.py`, `prompts/`). Three sources, and `questions.csv` gets a `kind` column:
  - Kept: the second-round questions Ezra marked keep or fix, except q59. Their text does not change.
  - Reference questions: one for each distinct link of `data/gold_references.csv` that is checked, explicit or implicit, with a section as target. The model gets the two sections and the quote, with the whole handbook as background, and writes one question a student would ask whose answer takes both sections. A round 1 question for that link that Ezra kept (`data/round1_check.csv`) and that asks one thing is used as it is; say in STATUS.md which were reused. The model may say that no natural question fits a link.
  - Everyday questions: one for each section of Academic Information and Support Services (41 sections) as the student's situation, whole handbook as background. The model writes a question this student would ask where the answer also depends on another rule of the handbook, the way a leave of absence touches graduating with honors. It is not given the other section. It may say none fits.
  - Rules for every new question: not the same as any question already in the list; no section number and no document name. There is no one-ask rule (decision 53).
  - The prompts are rewritten to the wording below (decision 53). Nothing about the study goes into any of them. Add only the answer form at the end of each.
    - `prompts/question_instructions.md`, followed by every section of the handbook:
      "Below is the student handbook of the University of the Philippines Visayas, section by section. Write one question that a student would ask and that the handbook answers. The answer may be in one section or in several. The message says what to write about, and lists the questions that are already written. Do not write one of those again. How students type: in the first person, about their own case. Everyday words, not the words of the handbook. Short and loose: lowercase, "im", "whats", "sem" are fine. No section numbers and no names of documents. In English. Examples of the style, from real students, about other things: "how do i run main.py", "whats in part g?", "Session end date?". If no student would ask about this, say so."
    - The message for a reference question: "Write a question that needs both of these sections to answer." and the two sections. The quote of the reference is not given.
    - The message for an everyday question: "Write a question a student in this situation would ask that needs this section and at least one other section to answer." and the section.
    - `prompts/section_pass_instructions.md`, followed by the one section:
      "Below is one section of the student handbook of the University of the Philippines Visayas. The message is a question a student typed. Does this section help answer the question? Yes if it states something the answer would use. Copy those words exactly. No if it is only about the same topic. If unsure, yes."
    - `prompts/answer_instructions.md`:
      "The message has a question a student typed and some sections of the handbook that may help answer it. 1. Answer the question in one to three sentences, using only these sections. Answer what was asked and leave out anything the student did not ask. 2. Split the answer into parts. A part is one thing the answer says. 3. For each part, list every section that says it. If two sections say the same thing, list both. If the sections do not answer the question, say so."
  - The section pass prompt changed, so the saved section answers of round 2 are not reused: every question, kept or new, goes through the pass again. Move the old folder to `section_answers_round2/` first.
- Step 2, the needed sections (`src/find_needed_sections.py`): as in T5b, with the new prompts. Every question gets a new pass and a new answer. For the kept single-hop questions, say in STATUS.md which ones come out with different needed sections than the ones Ezra checked.
- Stop once, after a trial of 6 new questions (3 reference, 3 everyday): show Ezra the questions, their answer parts and needed sections, the cost so far and the estimate. Wait for his OK. Budget for the round: 20 dollars; say so first if the estimate is higher.
- Output: `candidates.csv` (id, kind, origin, question, answer, needed, group, problem), `answer_parts.csv`, `section_pass.csv`.
- The check page: the same "Question Check" artifact, new store collection `answers3`, with the new candidates, and the kept ones whose needed sections came out different from what Ezra checked. One list with filters for kind and group. Each card as in the simpler layout of T5b.
- The session does not write `data/questions.csv`.
- Done when:
  - Every reference question's two sections are a checked link of the answer key. Say for how many links the pass found both ends needed, and for how many it did not.
  - The section pass made one call for every new question and section.
  - No new question names a section number or a document.
  - STATUS.md gives the counts by kind and group, the largest number of needed sections, the tokens and the cost.
  - The check page shows every new candidate, and `answers` and `answers2` are unchanged.
  - Black passes and there are no comments.
- Prompt: `Do task T5c only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T6. Evaluation script (about 3 h; can be built while Ezra checks the questions of T5b)
- Why: decisions 46, 47, 48 and 50. Read them first.
- The rule that must not break: this task never searches a test question. It does not open `outputs/questions/` or the "Question Check" page, and `data/questions.csv` does not exist yet. Everything is built and tested on the 12 trial questions of `src/baseline.py`, which were searched long ago and are not part of the test set.
- Another session (T5b) may be working in the repo at the same time. Do not touch `src/draft_questions.py`, `src/find_needed_sections.py`, `prompts/` or `outputs/questions/`. Add the STATUS.md entry at the very end of the file, in one edit, right before stopping.
- 1. Change `src/retrieve.py`:
  - No fill (decision 48). The search that follows references returns the top k plus the linked sections it finds, at most m. The `from_fill` column goes away.
  - k and m become arguments with 5 and 3 as defaults, and the direction of the links becomes an argument: both (the default), outgoing only, incoming only.
  - Run it on the 12 trial questions and say in STATUS.md which rows of `outputs/retrieval.csv` changed.
- 2. New file `data/trial_questions.csv`, the 12 trial questions in the form the test questions will have: id, question, answer (empty), needed (`conduct-2 conduct-25`), group (multi-hop).
- 3. New script `src/evaluate.py`. It takes the question file as its argument, so the same script later runs on `data/questions.csv`. For each question and each of the three ways of searching (plain with k, following references, plain with k+m):
  - Recall: the share of the needed sections that were returned. Full hit: 1 when all were returned.
  - The number of sections returned, the number that came from links, and the tokens returned (the sum of the `tokens` field of the returned chunks).
  - Output `outputs/results/per_question.csv`, one row per question and way.
  - Output `outputs/results/summary.csv`: for each way and each group the number of questions, mean Recall, Full-Hit Rate, mean sections, mean tokens, mean from links. The groups: all, single-hop, multi-hop, multi-hop with a link, multi-hop with no link, and multi-hop with a link split by "link in the graph" and "link not in the graph".
    - A multi-hop question has a link when at least one pair of its needed sections is joined, in either direction, by a checked row of `data/gold_references.csv` whose label is explicit, or implicit with a section as target. This is the rule of Laksono and Rijati ("at least one ground-truth article pair"). The link is in the graph when such a pair is also in `outputs/references/edges.csv`.
  - Output `outputs/results/tests.csv`: the Wilcoxon signed-rank test (SciPy, two-sided) on the per-question Recall, plain with k against following references, and following references against plain with k+m, for each group. When every difference in a group is zero the test cannot be run: write "no difference" and no p-value, do not let the script fail.
  - Output `outputs/results/missed_sections.csv`, for the second research question: one row for each needed section that plain search with k did not return. Columns: the question, the section, the kind of reference in the answer key between it and any section plain search did return (explicit, implicit, none; explicit wins when there are both), whether that link is in the graph, whether following references returned the section, and whether plain search with k+m did. And a small table of counts by kind.
- 4. New script `src/graph_recall.py`: how many links of the answer key the graph has. It reads `data/gold_references.csv` (checked rows) and `outputs/references/edges.csv`, prints found and total for explicit links and for implicit links to one section, counts the implicit references to a whole document apart, and writes the missed links to `outputs/references/missed_links.csv`. Expected today: 18 of 18 explicit, 4 of 12 implicit, 14 to a whole document.
- 5. New script `src/compare_settings.py` (decision 47): it runs `evaluate` for k of 3, 5 and 10 with m of 1, 3 and 5, and for k 5 and m 3 with outgoing links only and incoming links only, and writes `outputs/results/settings.csv` with Recall, Full-Hit Rate, mean sections and mean tokens for each row and way. In this task it is run on the trial questions only. On the test questions it is run in T7, after the main numbers are locked.
- Not in this task: no demo answers, no figures, no notebook (T7). No effect size. No depth 2.
- Done when:
  - On the 12 trial questions with 5 and 3: plain with 5 has Recall 0.667 and both sections on 5 of 12, following references 0.917 and 11 of 12, plain with 8 0.833 and 9 of 12 (the main session counted these on Nov 29; every trial question got 3 sections from links, so dropping the fill should not move them). If a number differs, say why.
  - The Recall and the full hit of 2 questions match a calculation done by hand, shown in STATUS.md.
  - A made-up question whose top 5 have no links shows that following references returns 5 sections and plain with 8 returns 8.
  - A group where every difference is zero does not make the script fail.
  - `graph_recall.py` prints 18 of 18, 4 of 12 and 14.
  - Black passes and there are no comments.
- Prompt: `Do task T6 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T7. Results notebook, figures and demo answers (about 2 to 3 h, under 1 dollar)
- Why: the course wants one Jupyter notebook in the final zip, the paper needs figures, and the proposal says answers are generated only as a demo and are not graded.
- Before this task starts, the main session runs the final numbers and locks them (Ezra's go needed): from `rag/`, `python src/evaluate.py data/questions.csv` and `python src/compare_settings.py data/questions.csv`. From then on `data/questions.csv`, `outputs/chunks.json`, the graph and `src/retrieve.py` do not change. This task changes none of them and no number.
- Read first: decisions 46, 47, 48, 50, 52 and 54, and the T6 entry in docs/STATUS.md.
- Do:
  1. Run the two commands again. Every file in `outputs/results/` must come out byte for byte the same as the committed one. If one differs, stop and tell Ezra.
  2. `src/plot_results.py`: reads `outputs/results/summary.csv` and writes two figures to `outputs/figures/`, as PDF and PNG. One for Recall and one for Full-Hit Rate: the three ways of searching side by side, for the groups all, single-hop, multi-hop, multi-hop with a link, multi-hop with no link. Plain matplotlib, readable in black and white, no title inside the figure (the paper gives the caption).
  3. `src/answer.py`: takes a question id and a way of searching, gets the sections with the functions of `src/retrieve.py`, and asks the model to answer from those sections only and to name the section behind each statement. Model `claude-opus-5-5`. It writes `outputs/demo_answers.md` with the question, the sections each way returned and the answer. Run it for 3 questions, each with the plain top 5 and with the reference search: one multi-hop question where the reference search found a needed section the plain top 5 missed, one where it did not help, and one single-hop question. Take the first of each kind in `outputs/results/per_question.csv`, so nothing is picked by hand. If no question of a kind exists, say so and take the next kind.
  4. `notebooks/results.ipynb`: runs the scripts of the method in order (`build_chunks.py`, `build_graph.py`, `graph_recall.py`, `evaluate.py`, `compare_settings.py`, `plot_results.py`) and shows the tables and the figures, with one or two plain sentences above each. It adds no logic of its own. It does not run the scripts that call the model (`gold_sweep.py`, `gold_second_opinion.py`, `draft_questions.py`, `find_needed_sections.py`, `answer.py`); it shows `outputs/demo_answers.md` as it is. It is run from `rag/`.
- Stop and ask Ezra before: any paid call (show the 3 questions and the estimated cost first), and before adding a package. Jupyter is not in `requirements.txt` today; say which package and version you would add and wait for his OK. Never print or commit the API key.
- Do not: change a question, a chunk, the graph, `retrieve.py`, `evaluate.py` or any number. Do not grade the answers. Do not write the paper.
- Done when:
  - The rerun gave the same files.
  - The two figures exist in both formats and show the numbers of `summary.csv` (check three bars by hand and say which).
  - `outputs/demo_answers.md` has 3 questions with two answers each, and every section an answer names was among the sections returned.
  - The notebook runs from top to bottom on a fresh kernel with no error, and `outputs/results/` is still the same after it.
  - Black passes and there are no comments.
- Differs from the proposal: say in STATUS.md which model wrote the demo answers and how the 3 questions were chosen.
- Prompt: `Do task T7 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`
- State on Dec 3: done, committed by the task session as `d8a2992`, and checked by the main session. The demo is four questions with the reference search and the plain top 8 (decision 56), not three with the plain top 5. Nothing locked changed since `a97ea3e`. The main session's own checks: each of the four questions is the first of its kind in `per_question.csv`; all 30 bars of the two figures match `summary.csv`; the q022 answer agrees with the text of conduct-18 and conduct-23; no key and no path of the machine is in the new files; Black passes on `evaluate.py`, `compare_settings.py`, `answer.py` and `plot_results.py`. The brief left out the group "link in the graph" (7 questions) from the figures; the main session added it on Dec 3 with Ezra's OK (one line in `plot_results.py`, figure 8 inches wide, notebook run again, no result file changed).

### T3b. Label "the preceding" as implicit, and follow a section number into another document of the handbook (about 1 h)
- Why: decisions 40 and 41.
- Do, in src/references/explicit.py and src/build_graph.py only:
  1. A link found by "the preceding section" or "the preceding rule" gets the type implicit. Nothing else about how it is found changes.
  2. A section reference that is followed by "of" and the name of another document of the handbook is resolved in that document. Today every such hit is dropped with the reason "names another document". The four documents with numbered sections and the names the handbook uses for them: the conduct rules ("Rules and Regulations on Student Conduct and Discipline", "SDT Rules"), the Anti-Sexual Harassment Code, the fraternity rules ("Revised Rules and Regulations Governing Fraternities, Sororities and Other Student Organizations"), and the hazing rules ("Rules and Regulations Implementing Republic Act No. 8049"). A name that is not one of these (RA 9500, the DPA, the minutes of a meeting) is dropped as before.
  3. Run src/build_graph.py and then src/retrieve.py, so outputs/references/ and outputs/retrieval.csv match the new graph.
  4. Add one line at the top of prompts/reference_definition.md: the models of the answer key sweep saw the text below, and since Nov 28 a position such as "the preceding section" counts as implicit (decision 40).
- Do not: add any other pattern, change the threshold, change the three pointing phrases, or touch the chunking. Do not write a special case for hazing-nota-bene.
- data/edges_checked.csv holds Ezra's hand check. Keep every row and every answer in it. A new link is added as a new row with an empty `correct` cell. The script matches rows by source, target and the matched words, so do not change the matched words of an old link.
- Done when:
  - The graph has 29 links: the 28 from before and org-guidelines to fraternity-VI-5. 25 are explicit and 4 implicit.
  - academic-24 to academic-23 and fraternity-I-2 to fraternity-I-1 have the type implicit, and no other old link changed in any column but `type`.
  - outputs/references/unlinked_references.csv has 8 rows, and none of them names a document of the handbook.
  - src/build_graph.py prints the precision with exactly 1 link not checked.
  - outputs/retrieval.csv is written again. Say in STATUS.md which of the 12 rows changed, if any.
  - Black passes and there are no comments.
- Prompt: `Do task T3b only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`
- State on Nov 28: done and checked by the main session. 29 links, 25 explicit and 4 implicit. Not committed yet. The new link waits for Ezra's yes or no.

### T2f. A second opinion on the labels: the evaluator only, with the new definition (about 1 h, about 1 to 2 dollars)
- Why: Ezra, Nov 28. The two models of the answer key worked with the older wording of the labels. Ezra labelled by the new test (decisions 40, 42 and 44). A second pass of the evaluator with the new wording shows how far a model agrees with Ezra under the same definition. The reader is not run again: the definition changes labels, not which sentences are candidates, and Ezra's read of 30 chunks found nothing missed.
- It does not change the answer key. Ezra's labels in data/gold_references.csv stay as they are. The output is a list of disagreements for Ezra to look at, and one agreement number for the paper.
- Do:
  1. Write prompts/reference_definition_nov28.md. It is a copy of prompts/reference_definition.md with the part on the three labels replaced by the wording of decision 44, word for word where possible: explicit gives the number of the target; implicit gives no number but points to a text, with the list of words for a text and the three kinds (a heading, a position, a whole document); term only uses a concept another section is about. Add the rule of decision 42: a heading or opening sentence that introduces the parts of its own section is not a reference. Go through the examples in the file and change the answer of every example that the new wording changes ("the preceding section" is implicit now). List each changed example in STATUS.md. Leave prompts/reference_definition.md alone.
  2. Write src/gold_second_opinion.py. It reads the 154 records of outputs/gold/gold_review.csv and asks the evaluator model about each one, with the new definition file and the evaluator instructions. Reuse the functions of src/gold_sweep.py for the call and the message. The model must not see the first evaluator's answer, the reader's label, or Ezra's answer.
  3. It writes outputs/gold/second_opinion.csv: row, source, target, the new answer (is it a reference, label, target right or not, reason), and next to it Ezra's label and target from data/gold_references.csv, with a column that says whether the labels agree. It prints, for the 111 records Ezra checked, a table of his label against the model's label and the number that agree.
- Stop before any paid call. Show Ezra the new definition file and wait for his OK on the wording. Then run 5 records, show the answers, the tokens and the estimated cost of all 154, and wait for his OK again. Never print or commit the API key.
- Do not: write to outputs/gold/gold_review.csv, outputs/gold/gold_review.html or anything in data/. Do not run the reader. Do not change a label of Ezra's.
- Done when: every one of the 154 records has an answer, the CSV exists, the agreement table and the list of disagreements are in STATUS.md, Black passes and there are no comments.
- Prompt: `Do task T2f only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### Tool task, optional and not part of the study. The real handbook pages with the chunks and references drawn on them (about 3 to 4 h)
- Why: Ezra asked for it on Nov 28, twice. In his words: "like the pdf itself in which we kind of put a box or something on a chunk and then if i click on it i can see its implicit and explicit links", with "the phrase or term or explicit link" marked "like the arrow from the source to the destination", "in a different artifact", where "i can also edit answers". He wants the real PDF pages, not the chunk text set again.
- It can be done. The main session tested it on Nov 28 with PyMuPDF on data/upv-student-handbook-for-ay-2024-2025.pdf:
  - The PDF page index is the printed page plus 4 (printed page 86 is index 90). A page is 421 by 612 points. The corpus is printed pages 16 to 167, so 152 pages.
  - `page.search_for(text)` gives the rectangles of a phrase on a page. Looking only on the pages of the source chunk, it found 151 of the 154 answer key quotes whole, 2 more by their first and last five words, and 1 not at all (row 49). It found the matched words of all 29 graph links, and the first four words of 163 of the 165 chunks (not academic-21 and conduct-25, whose first words are a heading set in another way).
  - A page as a JPEG picture at 110 dpi is 644 by 935 pixels and 70 to 110 KB, so about 15 MB for all 152. A PDF of only pages 16 to 167 is 6 MB.
- Build a new artifact, private, next to the check page ("Handbook Hand Check", https://claude.ai/artifact/7JUN9DK6abP6s24nqS1pNL), which stays as it is:
  1. A script in the session's scratch folder, not in the repo. It renders the 152 pages as pictures and writes one data file with, for every page: the box of each chunk on that page (from where the chunk starts to where the next one starts, across the text column; a chunk that runs over several pages has one box per page), the rectangles of each answer key quote, and the rectangles of the matched words of each graph link. Where a phrase is not found whole, use its first and last words, and list every phrase that still has no rectangle.
  2. The page shows the handbook pages one under the other, loaded as the reader scrolls. Each chunk has a thin box with its id. Each reference phrase is marked in a colour for its label (explicit, implicit, term, not a reference): Ezra's label where he gave one, the models' label for the 43 term records he did not check. The matched words of the 29 graph links get a second kind of mark, so what the program found can be told from what the answer key has.
  3. A tap on a chunk box opens a panel with its links out and in. A tap on a marked phrase opens a panel with the label, the target, a button that goes to the target chunk and flashes its box, and the answer buttons of the check page (label, target right or not, the right target, a note). A target that is a whole document or unknown says so.
  4. The arrow: when the source phrase and the target chunk are both on screen, draw a line from one to the other. When they are not, the "go to the target" button is the arrow. Do the line last, and leave it out if it costs more than half an hour.
- Ezra's answers: the new artifact has its own store, since a store belongs to one artifact. Copy the three collections of the check page into it once (`records`, `edges`, `chunks`, same ids and fields: see decision 39 and the notes of Nov 28). From then on the new artifact is where answers are changed. Tell Ezra that plainly in the reply and in STATUS.md, so the main session reads the answers from the new store and not from the old one.
- The labels follow decisions 40, 42 and 44. Use their wording for the button hints.
- Do not: change the check page or its store, change any file in the repo other than a short entry in docs/STATUS.md, or commit.
- Done when: all 152 pages show on a phone and on a laptop, every chunk has a box, the phrases without a rectangle are listed in STATUS.md, a tap on a marked phrase shows its target and jumps to it, an answer changed there is still there after a reload, and the copied store has 111 records, 29 links and 30 chunks. Say in STATUS.md what was checked and what was not.
- Prompt: `Do the optional tool task in docs/implementation-plan.md ("The real handbook pages with the chunks and references drawn on them") only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### Critical review of the paper (Ezra, Dec 2; after the paper changes are in, before the zip)
- Why: Ezra wants one sweep over the finished paper for claims that say too much, the way his professor might read it, and then to reword, weaken or drop what does not hold.
- Who: a fresh session that did not write the paper, so its reading is not tied to the main session's. It changes nothing. It reads `paper/report/main.tex`, the result files in `rag/outputs/results/`, `docs/STATUS.md`, and the cited sources in `paper/references/` where they are on disk.
- What it gives back, as a list:
  - Every claim in the paper, with what backs it: a result file and the number in it, or the source and the place in it. A claim with nothing behind it is marked.
  - Every number in the paper checked against the result files.
  - Claims that say more than the result shows (for example "improves" where the test did not reach significance), and wording that is stronger in the abstract or conclusion than in the results.
  - Things that are in the wrong place (a result in the method, a limit missing from the limits).
  - The ten questions a professor is most likely to ask, each with the honest answer from the project. Ezra also uses these for the three minutes of questions.
- Then the main session goes through the list with Ezra and edits the paper only where he agrees.
- Prompt: `Do the task "Critical review of the paper" in docs/implementation-plan.md only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### Tidy-up after the lock (Ezra, Nov 29)
- After T7 has locked the numbers and before the zip is made, the main session lists every script in `src/` as either part of the method (the results depend on it) or a one-off (the answer key run, the second opinion, the trial questions, the question drafting), and Ezra decides what stays in the zip. Nothing is removed before then.

### T8. One handbook file for the reference patterns (about 1 h, only after T7 has locked the numbers)
Decision 37. It changes no result. The numbers were locked on Dec 3 (commit `a97ea3e`), so it can run. Also check that every file in `outputs/results/` is the same byte for byte after a new run of `python src/evaluate.py data/questions.csv`.
- Why: right now a reader with another corpus would have to edit `references/explicit.py` and `references/implicit.py` in several places. After this task they write one file like the handbook's and leave the rest alone.
- Do: make `src/references/handbook.py` and move into it everything in the reference finding that is about this handbook:
  - the patterns for numbered references, "the preceding section or rule" and "page N", and the pattern that spots another document's name after a number,
  - the pointing phrases of the fuzzy matching and the rule for where the topic ends,
  - the list of documents with numbered sections, and the functions that turn a match into a chunk id (Section N of the same document, Section N of a chapter of the fraternity rules, the chunk before, the chunk that starts on a page),
  - the threshold, since it was picked from this handbook's candidates.
- `explicit.py` and `implicit.py` keep only what is the same for any corpus: run each pattern over each chunk, ask the handbook file which chunk a match points to, match a topic to the headings, and build the hit rows. `build_graph.py` keeps its job.
- Keep it plain: a module of constants and small functions. No classes, no registry, no switch on the corpus name. Another corpus would be another file of the same shape.
- Do not: change, add or drop any pattern. Do not touch the chunkers, `search.py` or `retrieve.py`. Do not try a second corpus.
- Done when:
  - The four files in `outputs/references/` are the same byte for byte before and after (copy them aside first, then `diff`). 29 links.
  - `outputs/retrieval.csv` is the same byte for byte after a new run of `retrieve.py`.
  - A text search shows that "conduct", "ash", "hazing", "fraternity", the pointing phrases and every pattern appear in `handbook.py` only, not in `explicit.py`, `implicit.py` or `build_graph.py`.
  - `data/edges_checked.csv` still matches all 29 links (the precision printout lists none as not checked).
  - Black passes and there are no comments.
- STATUS.md entry: what moved where, and what a reader with another corpus has to write. The main session uses it for the paper.
- State on Dec 3: done, committed by the task session as `fc5fb34`, and checked by the main session. The main session ran `build_graph.py`, `graph_recall.py`, `retrieve.py`, `evaluate.py` and `compare_settings.py` again and git shows no tracked output changed (the task had not run `compare_settings.py`). No handbook word, pattern or `re` import is left in `explicit.py`, `implicit.py` or `build_graph.py`; Black passes; no comments. `handbook.py` is 102 lines: the threshold, the document names, four patterns, the three pointing phrases and three functions that turn a match into chunk ids.

### T9. Split the repo into the system and the evaluation (about 2 h, no paid call)
Decision 57. It changes no result. The numbers were locked in commit `a97ea3e`; every file under today's `rag/outputs/results/`, `rag/outputs/references/`, `rag/outputs/chunks.json` and `rag/outputs/figures/` must have the same bytes after the move as before it.
- Why: Ezra wants `rag/` to be only the system, the experiment in its own folder, and nothing left over from earlier tries.
- Before anything moves: copy `rag/outputs/` and `rag/data/` to a scratch folder and write down a checksum of every file, so the end can be compared with the start.
- The layout to end with. Paths are from the repo root.
  - `rag/` (the system; scripts run from inside `rag/`, as now):
    - `data/`: the handbook PDF, `chunk_corrections.csv`.
    - `src/`: `chunkers/`, `references/`, `build_chunks.py`, `build_graph.py`, `search.py`, `retrieve.py` (the reference-aware search only).
    - `outputs/`: `chunks.json`, `part_stats.csv`, `long_sections.csv`, `footnotes.csv`, `references/` (`edges.csv`, `implicit_candidates.csv`, `unlinked_references.csv`, `section_degrees.csv`).
    - `README.md`, `requirements.txt`, `.env.example`. Do not open, move or print `rag/.env`. Do not move `rag/.venv/`.
  - `evaluation/` (the experiment; scripts run from inside `evaluation/`):
    - `data/`: `questions.csv`, `gold_references.csv`, `edges_checked.csv`.
    - `src/`: `evaluate.py`, `compare_settings.py`, `graph_recall.py`, `plot_results.py`, `plot_section_lengths.py`.
    - `outputs/`: `results/`, `figures/`, `missed_links.csv`.
    - `notebooks/results.ipynb`.
    - `demo/`: `answer.py`, `demo_answer_instructions.md`, `demo_answers.json`, `demo_answers.md`.
    - `dataset/answer_key/`: `gold_sweep.py`, `gold_second_opinion.py`, their four prompt files, `gold_review.csv`, `gold_review.html`, `gold_sections_to_read.csv`, `gold_sections_read.csv`, `second_opinion.csv`.
    - `dataset/questions/`: `draft_questions.py`, `find_needed_sections.py`, their three prompt files, `candidates.csv`, `questions.csv`, `dropped.csv`, `section_pass.csv`, `answer_parts.csv`, `answers.json`, `roster.csv`, and Ezra's check of the final candidates (`round3_check.csv`, renamed `check.csv`).
    - `dataset/chunk_check/`: the three files of today's `rag/outputs/second_opinion/`.
- Delete with `git rm`: `rag/data/round1_check.csv`, `rag/data/round2_check.csv`, `rag/data/trial_questions.csv`, every `round1_*` and `round2_*` file in `rag/outputs/questions/`, `rag/outputs/baseline.csv`, `rag/outputs/retrieval.csv`, `rag/src/baseline.py`, and the `.gitkeep` files of folders that are no longer empty or no longer exist.
- Code changes this needs, and no others:
  1. `retrieve.py` is split. It imports the 12 trial questions from `baseline.py`, and its `retrieve`, `print_checks` and `main` only serve that trial run: take all of that out. `K`, `M`, `neighbours_of` and `reference_aware` stay in `rag/src/retrieve.py`, because the reference-aware search is the system's own search step. The two functions `baseline` and `quantity_control` are only the comparisons, so they move to `evaluation/src/evaluate.py` (or one small file next to it if that reads better), and `compare_settings.py` and `answer.py` import them from there. The body of each of the four functions is moved as it is, not rewritten.
  2. `build_graph.py` prints the precision from `data/edges_checked.csv`. That is the experiment's data, so the precision printout moves to `evaluation/src/graph_recall.py`, which then prints precision and recall. `build_graph.py` still prints its other checks.
  3. The evaluation scripts import from the system (`search`, `retrieve`, `build_graph`) and read the system's outputs. Give each one the same two plain lines at the top that add `../rag/src` to the import path, and point their file paths at `../rag/outputs/...`. No package, no install step, no config file.
  4. `answer.py`, `draft_questions.py`, `find_needed_sections.py` and `gold_second_opinion.py` import helpers from `gold_sweep.py` (`ask`, `load_api_key`, `read_prompt`, `section_block` and a few more). Move exactly those shared helpers into one small file, `evaluation/src/ask_model.py`, and import them from there in all five scripts. `load_api_key` keeps reading `rag/.env`, now by its path from `evaluation/`.
  5. `draft_questions.py` reads four files of rounds 1 and 2 to carry questions over (`kept_from_round2`, `reused_from_round1` and their constants). Those files are deleted, so take the two functions and their constants out. The script then goes on from the `questions.csv` that exists, which it already knows how to do. No new file is made for the carried-over questions. Say in STATUS.md that the script in the repo drafts the reference and the everyday questions, and that the questions with a `round 1` or `round 2` origin in `roster.csv` were drafted by an earlier version that is only in the git history.
  6. The notebook: its cells call the scripts at their new places, in the same order, and it moves up to the folders it needs the same plain way it does now. Its text is brought up to date.
  7. `.gitignore`: the paths of the saved section answers and of the index files follow the move. The saved answers of round 2 (`section_answers_round2/`, not tracked) are no longer named.
- `rag/README.md` is rewritten, and `evaluation/README.md` is new. Each says in a few plain lines what the folder is, how to set it up, and which script to run in which order. Ezra's writing style in `CLAUDE.md` applies.
- Do not: change a pattern, a chunker, the search, a question, a result, or any file in `docs/` other than your `STATUS.md` entry. Do not touch `paper/`. Do not make a paid call. Do not rename the columns or the values of any data file (the `origin` column of `roster.csv` keeps its words).
- Done when:
  - From `rag/`: `python src/build_chunks.py` and `python src/build_graph.py` give `chunks.json` and the four files of `references/` with the same checksums as at the start.
  - From `evaluation/`: `python src/graph_recall.py` prints precision 22 of 29 (18 of 25 explicit, 4 of 4 implicit) and recall 18 of 18, 4 of 12, 14, and `missed_links.csv` has the same checksum. `python src/evaluate.py data/questions.csv` and `python src/compare_settings.py data/questions.csv` give all six result files with the same checksums. `python src/plot_results.py` and `python src/plot_section_lengths.py` give the three PDFs with the same checksums.
  - `demo/answer.py` can write `demo_answers.md` again from the saved answers with no call, and the file has the same checksum.
  - The notebook runs from top to bottom on a fresh kernel with no error, and nothing it writes differs.
  - Every moved script that calls the model can be imported with no error, and a dry run with a fake client (as T2c and T2f did) shows that `gold_sweep.py` and `find_needed_sections.py` still build the same messages. No real call.
  - `git status` shows no stray file, and a search of the tracked files finds no `round1`, `round2`, `trial_questions` or `baseline.csv` outside `docs/` and the `origin` column of `roster.csv`.
  - Black passes and there are no comments.
- STATUS.md entry: a table of every old path and its new path (or "deleted"), the code changes, and how each line of "Done when" was checked. The main session uses the table to read the older notes.
- Stop and ask Ezra before: deleting anything not on the list above, and anything that would change a tracked data file.
- Prompt: `Do task T9 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`
- State on Dec 3: done, committed and pushed by the task session as `35cc681`, and checked by the main session. Of the files in that commit, every moved data and output file is a pure move (git shows them as renames with the same content), 25 files are deleted, and the content changes are the ones the brief lists. The main session ran the whole method again from the new folders (`build_chunks.py`, `build_graph.py`, `graph_recall.py`, `evaluate.py`, `compare_settings.py` and both figure scripts) and git shows no tracked file changed. `neighbours_of` and `reference_aware` in `retrieve.py` and `baseline` and `quantity_control` in `evaluate.py` have the same bodies as before. No tracked file outside `docs/` names a deleted file. The three empty folders the move left in `rag/` were removed, `rag/.env.example` got its stale line fixed, and `CLAUDE.md` has the new layout.

### T10. Take Full-Hit Rate out of the code (about 1 h, no paid call)
Decision 61. The paper no longer reports Full-Hit Rate (decision 58). The code still computes it, writes it to three result files, draws a figure of it and names it in the README and the notebook. This task removes it and changes no other number.
- Before anything changes: copy `evaluation/outputs/` to a scratch folder and write down a checksum of every file, so the end can be compared with the start.
- Where it is today (run from `evaluation/`):
  - `src/evaluate.py`: `score` sets `full_hit`, and `summarize` sets `full_hit_rate`. They end up in `outputs/results/per_question.csv` and `outputs/results/summary.csv`.
  - `src/compare_settings.py`: the printed line names `full hit`, and `outputs/results/settings.csv` has a `full_hit_rate` column (it comes from `summarize`).
  - `src/plot_results.py`: `METRICS` has a `full_hit_rate` entry, which draws `outputs/figures/full_hit_rate.pdf` and `.png`.
  - `README.md`, line 3: "It reports Recall, Full-Hit Rate and the Wilcoxon signed-rank test."
  - `notebooks/results.ipynb`: a text cell says "a full hit means all of them did", and the saved outputs show the column and the printed lines.
- Do:
  1. Take the full hit out of `score` and `summarize`. The other fields keep their names and their order.
  2. Take `full hit` out of the line `compare_settings.py` prints.
  3. Take the `full_hit_rate` entry out of `METRICS` in `plot_results.py`, and delete `outputs/figures/full_hit_rate.pdf` and `full_hit_rate.png` with `git rm`.
  4. Rewrite line 3 of `README.md` so it says what the scripts report today, with no Full-Hit Rate. Read `compare_limits.py`, `evaluate.py` and `compare_settings.py` to get it right, and keep it to the few plain lines it has now.
  5. Take the full hit sentence out of the notebook's text cell, then run the notebook from top to bottom on a fresh kernel so its saved outputs no longer show the column.
  6. Run `python src/evaluate.py data/questions.csv`, `python src/compare_settings.py data/questions.csv`, `python src/compare_limits.py data/questions.csv` and `python src/plot_results.py` again to write the files.
- Do not: change a question, the answer key, the graph, the search, any other measure or column, or any file in `rag/`, `paper/` or `docs/` other than your `STATUS.md` entry. Do not tidy other old parts of the code you notice (for example the top 5 + 3 against top 8 comparison). List them in STATUS.md instead. Do not make a paid call.
- Done when:
  - A search of the tracked files outside `docs/` and `paper/` finds no `full_hit`, `full hit` or `Full-Hit` (case ignored).
  - `per_question.csv`, `summary.csv` and `settings.csv` equal the copies from the start with the full hit column taken out: same rows, same values, same order. Show the check.
  - `tests.csv`, `missed_sections.csv`, `missed_counts.csv`, `limits.csv`, `sections_allowed.csv`, `recall.pdf`, `recall.png` and both `section_lengths` figures have the same checksums as at the start.
  - The notebook runs from top to bottom on a fresh kernel with no error.
  - Black passes and there are no comments.
- STATUS.md entry: what was removed and where, how each line of "Done when" was checked, and any other leftover of the old design you noticed but did not touch.
- Stop and ask Ezra before: changing anything not on the list above, or if a result other than the full hit column changes.
- Prompt: `Do task T10 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T11. New demo answers for q022 (about 30 min, two paid calls)
Decision 62. The paper's Section 3.5 shows one question answered from two sets of sections. The demo in `evaluation/demo/` still answers four questions from the top 5 plus up to 3 links and from the top 8. This task makes it answer q022 from the top 4 plus one link and from the top 5.
- Before anything changes: write down the checksum of every file in `evaluation/outputs/` and `rag/outputs/`. Neither may change.
- Where it is today (run from `evaluation/`):
  - `demo/answer.py`: `WAYS` names "Reference-aware (top 5 + linked)" and "Quantity control (top 8)". `returned_sections` calls `reference_aware(ranking, outgoing, incoming)` and `quantity_control(ranking)` with the defaults K = 5 and M = 3. `question_block` marks a section "added by a link" when its place is K or later. `write_markdown` writes a header that names the plain top 8.
  - `demo/demo_answers.json` and `demo/demo_answers.md`: the old answers for four questions.
  - `README.md`, line 36, and the notebook's demo text cell (it says "four questions" and "the top 8 of cosine similarity search alone").
- Do:
  1. Change `answer.py` so the two ways are reference-aware retrieval at the top 4 plus one link, both directions, and cosine similarity search alone of the top 5. Use `reference_aware(ranking, outgoing, incoming, k=4, m=1)` and the top 5 of the ranking. Give the two ways plain labels, for example "Reference-aware retrieval (top 4 + 1 link)" and "Cosine similarity search alone (top 5)", and make the "added by a link" mark use the same k. Keep the way names on the command line short and plain. Keep the rest of the script as it is.
  2. Move the old `demo_answers.json` and `demo_answers.md` aside (delete them with `git rm`; git keeps the old ones), so the new files hold only the new answers.
  3. Before the paid calls, run only the retrieval part for q022 and show Ezra the sections each way returns. It must match the paper: the top 4 are conduct-20, ash-18, conduct-23 and conduct-25; the link adds conduct-18; the top 5 adds fraternity-I-3 instead. If it does not match, stop and tell Ezra.
  4. Run `python demo/answer.py q022 <way>` once for each way. That is two paid calls, no more. If a call fails, stop and tell Ezra before trying again.
  5. Update `README.md` line 36 and the notebook's demo text cell so they describe the new demo in the paper's words ("reference-aware retrieval", "cosine similarity search alone", "configuration"). Rerun the notebook on a fresh kernel so it shows the new `demo_answers.md`.
- Do not: change the search, the graph, the questions, any result file, or any file in `rag/`, `paper/` or `docs/` other than your `STATUS.md` entry. Do not answer other questions. Do not grade the answers.
- Done when:
  - `demo/demo_answers.md` has q022 with two answers, and the sections listed for each way are the ones in step 3.
  - Every section an answer names was among the sections returned for that way (`answer.py` prints this).
  - `python demo/answer.py` can write `demo_answers.md` again from the saved answers with no call, and gives the same file. If the script has no way to do this without a call, say so in STATUS.md rather than adding one.
  - The checksums of `evaluation/outputs/` and `rag/outputs/` are unchanged.
  - The notebook runs on a fresh kernel with no error. Black passes and there are no comments.
- STATUS.md entry: what changed in `answer.py`, the sections each way returned, the token usage of the two calls as `answer.py` printed it, and in two or three plain sentences what each answer says and what the answer from the top 5 leaves out. The main session writes Section 3.5 of the paper from this.
- Stop and ask Ezra before: any paid call beyond the two, or if the sections in step 3 differ from the paper.
- Prompt: `Do task T11 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T12. Demo answers for the beer in the dorm question (about 30 min, two paid calls)
Decision 63. T11 made the demo answer q022 at the top 4 plus one link and the top 5. This task makes it answer the introduction's beer question at the top 3 plus two links and the top 5. Same model and same instructions.
- Before anything changes: write down the checksum of every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/`. None may change.
- Where it is today (run from `evaluation/`): `demo/answer.py` has `K = 4`, `M = 1` and `QUESTIONS = "data/questions.csv"`, and loads its question with `load_questions` from `evaluate.py`. `demo/demo_answers.json` and `demo/demo_answers.md` hold the q022 answers. The notebook's demo text cell and `README.md` describe q022.
- Do:
  1. Add `demo/demo_questions.csv` with the same columns as `data/questions.csv` (`id,question,answer,needed,group`) and one row: id `beer`, question `me and my friends were drinking beer in the university dorm, is that okay?`, answer left empty, needed `conduct-2 conduct-25`, group `multi-hop`. Do not add it to `data/questions.csv`: it is not a test question.
  2. In `answer.py`, set `K = 3`, `M = 2` and point `QUESTIONS` at `demo/demo_questions.csv`. Change nothing else unless the script breaks without it; if it does, say what and why in STATUS.md.
  3. Delete the old `demo_answers.json` and `demo_answers.md` with `git rm`, so the new files hold only the beer question.
  4. Before the paid calls, run only the retrieval for the beer question and show Ezra the sections each way returns. It must match: reference-aware retrieval, top 3 plus two links, returns fraternity-preamble, conduct-2, fraternity-I-1, then conduct-26 (Summary Actions) and conduct-25 (Sanctions) added by links; the top 5 returns the same first three, then academic-3 (Academic Load) and fraternity-I-3. If it does not match, stop and tell Ezra.
  5. Run `python demo/answer.py beer reference_aware` and `python demo/answer.py beer cosine`. Two paid calls, no more. If a call fails, stop and tell Ezra before trying again.
  6. Update the notebook's demo text cell and `README.md` so they describe the new demo: the introduction's beer question, not one of the 50 test questions, at the top 3 plus two links against the top 5. Use the paper's words: "reference-aware retrieval", "the baseline" (the top k+m sections by cosine similarity, with no links), "configuration". Rerun the notebook on a fresh kernel.
- Do not: change the search, the graph, the test questions, any result file, or any file in `rag/`, `paper/` or `docs/` other than your `STATUS.md` entry. Do not answer other questions. Do not grade the answers.
- Done when:
  - `demo/demo_answers.md` has the beer question with two answers, and the sections listed for each way are the ones in step 4.
  - Every section an answer names was among the sections returned for that way (`answer.py` prints this).
  - The checksums from the start are unchanged.
  - The notebook runs on a fresh kernel with no error. Black passes and there are no comments.
- STATUS.md entry: what changed, the sections each way returned, the token usage of the two calls, and in two or three plain sentences what each answer says, in particular whether each one gives the penalty for drinking in the dorm. The main session writes Section 3.5 of the paper from this.
- Stop and ask Ezra before: any paid call beyond the two, or if the sections in step 4 differ.
- Prompt: `Do task T12 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T13. Demo answers for the reworded drinking question (about 30 min, two paid calls)
Decision 64. T12 made the demo answer "me and my friends were drinking beer in the university dorm, is that okay?" at the top 3 plus two links and the top 5. This task rewords the question so it asks for the penalty and answers it at the top 2 plus three links and the top 5.
- Before anything changes: write down the checksum of every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/`. None may change.
- Do (run from `evaluation/`):
  1. In `demo/demo_questions.csv`, replace the one row: id `drinking`, question `me and my friends were drinking in the university dorm, what happens if we get caught?`, answer empty, needed `conduct-2 conduct-25`, group `multi-hop`.
  2. In `demo/answer.py`, set `K = 2` and `M = 3`. Rename the way `cosine` to `baseline`, and make its label "Baseline (top 5)". Make the header of `demo_answers.md` call it "the baseline, the top k+m sections by cosine similarity with no links" instead of "cosine similarity search alone". Change nothing else.
  3. Delete the T12 `demo_answers.json` and `demo_answers.md` (they hold the old wording), so the new files hold only the new question.
  4. Before the paid calls, run only the retrieval and show Ezra the sections each way returns. It must match: reference-aware retrieval returns conduct-2, fraternity-I-1, then fraternity-I-2, conduct-26 and conduct-25 added by links; the baseline returns conduct-2, fraternity-I-1, fraternity-I-3, fraternity-III-2 and hazing-9. If it does not match, stop and tell Ezra.
  5. Run `python demo/answer.py drinking reference_aware` and `python demo/answer.py drinking baseline`. Two paid calls, no more. If a call fails, stop and tell Ezra before trying again.
  6. Update the demo text cell of the notebook and `README.md` to the new question, configuration and command names, and rerun the notebook on a fresh kernel.
- Do not: change the search, the graph, the test questions, any result file, or any file in `rag/`, `paper/` or `docs/` other than your `STATUS.md` entry. Do not grade the answers.
- Done when:
  - `demo/demo_answers.md` has the new question with two answers, and the sections listed are the ones in step 4.
  - Every section an answer names was among the sections returned for that way (`answer.py` prints this).
  - The checksums from the start are unchanged. The notebook runs on a fresh kernel with no error. Black passes and there are no comments.
- STATUS.md entry: what changed, the sections each way returned, the token usage of the two calls, and in two or three plain sentences what each answer says, in particular whether each gives the penalty.
- Stop and ask Ezra before: any paid call beyond the two, or if the sections in step 4 differ.
- Prompt: `Do task T13 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

### T14. Take out the code the paper does not use (about 1 to 2 h, no paid call)
Decision 65. The submission zip has the code, and it should do what the paper describes and nothing else. Nothing in `rag/` is touched. The scripts in `evaluation/dataset/` stay: they show how the questions, the needed sections and the full reference list were made.
- Before anything changes: copy `evaluation/outputs/` to a scratch folder and take a checksum of every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/`.
- First, map the paper's numbers. Read `paper/report/main.tex` (read only, do not edit it) and list every number in Sections 2 and 3 and the Discussion that comes from a file in `evaluation/outputs/` or from a script in `evaluation/src/`, with the file or script it comes from. Check in particular: Tables 2 to 9; "28 of the 50 questions" with no link for the top 1; "higher on 21 questions, lower on 2 and the same on 27" and "Recall was higher on only 3 questions and lower on 2"; "rose on 15 questions and fell on 2"; "the F1 changed on only 4 or 5 of them"; "2 of the 30 comparisons" between the directions; the UP Privacy Notice among the top 5 for 10 of the 50 questions; 3.44, 3.58 and 3.88 sections returned. If a number comes from code you are about to remove and from nothing else, stop and tell Ezra before removing it.
- What is in use today (run from `evaluation/`): `src/compare_limits.py` writes `limits.csv` and `sections_allowed.csv` and imports `OUTPUT`, `groups_of`, `prepare`, `signed_rank_test` and `write_csv` from `src/evaluate.py`. `src/graph_recall.py` writes `outputs/missed_links.csv`. `src/plot_section_lengths.py` draws `section_lengths`. `demo/answer.py` imports `load_questions` from `evaluate.py` and `ask_model.py`.
- Do:
  1. `src/evaluate.py`: keep only what the kept scripts import, and the functions those need. Remove the three-way comparison (`baseline`, `quantity_control`, `evaluate`, `summarize`, `run_tests`, the missed-section analysis and its `main`) and anything else that only they use. If it is simpler, move the kept functions into the script that uses them and delete `evaluate.py`; pick whichever leaves less code.
  2. Delete `src/compare_settings.py` and `src/plot_results.py`.
  3. `src/compare_limits.py`: run only the configurations with k+m from 2 to 5 (decision 60), not up to 10.
  4. Delete the outputs no kept script writes: `per_question.csv`, `summary.csv`, `settings.csv`, `tests.csv`, `missed_sections.csv`, `missed_counts.csv`, `recall.pdf`, `recall.png`. Use `git rm`.
  5. Run `python src/compare_limits.py data/questions.csv` again.
  6. The notebook: take out sections 4, 5 and 7 (the three-way comparison, other k and m, the Recall figure), renumber the rest, and use the paper's words in its text cells: "reference-aware retrieval", "the baseline" (the top k+m sections by cosine similarity, with no links), "configuration". Rerun it on a fresh kernel.
  7. `README.md`: describe only what is left, in the paper's words. Line 3 still says "cosine similarity search alone".
- Do not: change any number the paper reports, the questions, the needed sections, the graph, the search, the demo answers, or any file in `rag/`, `paper/` or `docs/` other than your `STATUS.md` entry. Do not make a paid call. Do not tidy code beyond this list; list anything else you notice in STATUS.md.
- Done when:
  - The rows of `limits.csv` and `sections_allowed.csv` with k+m from 2 to 5 are equal to the rows of the old copies with the same k+m: same values, same order. Show the check.
  - Every number on your map still comes out of a kept script or file, and you say which.
  - `evaluation/data/` and `rag/outputs/` have the same checksums as at the start.
  - No kept file names a removed script or output (search for their names).
  - The notebook runs on a fresh kernel with no error. Black passes and there are no comments.
- STATUS.md entry: the number map, what was removed and why each piece was not used, how each line of "Done when" was checked, and anything else you noticed but did not touch.
- Stop and ask Ezra before: removing code that a paper number depends on, or if any kept number changes.
- Prompt: `Do task T14 only. Read CLAUDE.md, docs/implementation-plan.md and docs/STATUS.md first.`

## How to use sessions
- Planning chat: decisions, scope, and writing the paper. Since Nov 16 evening this is the main Claude Code session in this repo, not claude.ai. This file is the master copy of the plan.
- One Claude Code session per task. Start it from this project, tell it "Read docs/implementation-plan.md and docs/STATUS.md, then do task T1 only", and bring the result back to the planning chat.
- Code style for every session (changed Nov 24, CLAUDE.md is the full version): small functions, plain names, scripts named by what they do and not by task number, one small script per layout or job, no comments and no docstrings. Ezra has to be able to explain the main logic and the interesting parts, not every line.
