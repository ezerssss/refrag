# Status

## T0. Repo and data (2026-11-16)
- Built: `.gitignore` in the repo root (plan entries, index files under `rag/outputs/`, plus `paper/references/` and `paper/guides/`). Inside `rag/`: `data/`, `src/`, `outputs/`, `notebooks/`, `requirements.txt` (plan versions as is), `.env.example`, `README.md`, `src/t0_check_pdf.py`, and `.venv/`.
- Handbook PDF moved from `paper/references/` to `rag/data/upv-student-handbook-for-ay-2024-2025.pdf` (not downloaded). It has 207 PDF pages.
- `paper/guides/` had two files tracked by git. Untracked with `git rm --cached`; they stay on disk.
- Checked: CPU-only torch 2.15.0 then `pip install -r requirements.txt` worked, every package is at the pinned version, and the LangChain FAISS / DistanceStrategy / HuggingFaceEmbeddings imports from the plan all work. `src/t0_check_pdf.py` prints one page.
- Differs from the plan:
  - Python is 3.14.10 here, not the 3.13 the plan tested. Everything installed and imported without changes.
  - Printed page 80 is PDF index 84, not 79 (PDF index = printed page + 4). Index 79 is printed page 75. Index 84 starts with "Rules and Regulations on Student Conduct and Discipline*" and SECTION 1, and ends with the footer "80 | UNIVERSITY OF THE PHILIPPINES VISAYAS".
- Noted for T1/T2: in justified lines, `get_text()` sometimes puts each word on its own line (e.g. "Gender\nSensitivity\nOrientation"). Chunk text should join lines with spaces before regex and fuzzy matching.
- Not tested yet: downloading BAAI/bge-small-en-v1.5 (first T1 run).

## T1. Conduct-rules slice and baseline (2026-11-16)
- Built: `rag/src/t1_conduct_baseline.py`. It reads PDF pages 84 to 95 (printed 80 to 91), starts at "SECTION 1." and stops at "Special Power as Regards Student Discipline", the text right after Section 28. It drops footers, underscore lines and footnotes, joins lines with spaces, splits on uppercase "SECTION N.", embeds with bge-small, indexes with the LangChain FAISS wrapper (cosine), and ranks all 28 sections for 5 penalty questions.
- Outputs in `rag/outputs/`: `chunks_conduct.json` (id, heading, text, tokens), `t1_baseline.csv` (top 5, yes/no and similarity rank for conduct-2 and conduct-25), `t1_footnotes.csv`, `t1_long_sections.csv`.
- Checked: 28 chunks, conduct-1 to conduct-28 with no gaps. conduct-2 starts with "Specific Misconduct.", conduct-25 with "Sanctions". Read the text of conduct-3, 4, 5, 25 and 28 against the PDF.
- Baseline: all 5 questions get both conduct-2 and conduct-25 in the top 5. conduct-2 ranks 1 to 3 and conduct-25 ranks 1 to 3. So for these questions the graph has nothing to add: both needed sections are already in the top 3. The plan says this means k is too generous or the questions are too easy. Note that every question names the act ("cheating", "gambling") and asks for a "penalty", and Section 25 repeats "penalized" and "suspension" many times.
- Sections over 512 tokens: only conduct-25 (Sanctions), 1525 tokens. bge-small reads only the first 512, so its vector comes from about the first third (Sanctions a. to about h.). It still ranked in the top 3 for gambling (2 e) and damaging property (2 j), whose penalties are past the cut. Input for open decision 3.
- Footnotes are found by font size (body 11 pt, footnotes 8 or 9 pt), not by position, because on page 85 the first line of Section 5 is printed below the footnotes. They are removed from the chunk text and listed in `t1_footnotes.csv` with the chunk they fall in:
  - conduct-2: the title footnote ("As approved by the Board of Regents at its 876th Meeting...").
  - conduct-4: three footnotes. One is "*—Section 2 (I) to 2 (l) were adopted...", the Section 2 footnote from finding 1. If kept, it would make a wrong edge conduct-4 -> conduct-2.
  - conduct-25: three footnotes, all in the right place.
  - conduct-26: "*—Sections 25(a) to 25(l) were adopted...", the Section 25 footnote from finding 1.
- Differs from the plan:
  - Section 3 and Section 28 get an empty heading. Section 28 has none (finding 4). Section 3's heading "Rules and Regulations Promulgated by Deans or Directors" runs straight into the sentence with no period, so the rule "heading = text up to the first period or asterisk, if 10 words or less" cannot find it. The text still has it. This matters for T3, where fuzzy matching runs on headings.
  - Removing footnotes also removes one with real content: "For U. P. Visayas, cases of cheating will go directly to the Student Disciplinary Tribunal (SDT)" (footnote ** of Section 25). It is not in any chunk now.
  - Token counts use the bge tokenizer from `transformers`, which comes with sentence-transformers. Not a new install.
  - Questions are embedded as they are, with no bge query prefix ("Represent this sentence for searching relevant passages: "). The plan does not mention the prefix.
- Ezra's answers to the T1 questions (2026-11-16). The main session still has to put them in the plan:
  1. Easy questions: the baseline is not judged on the 28-section index. Wait for the full index after T2. In T5, questions are written the way a student would ask them, not written so that the baseline fails.
  2. Footnotes: keep removing all of them for now. The paper says footnotes were dropped, and that one of them had real content (UPV cheating cases go straight to the SDT).
  3. Section 3's heading stays empty. No hand edits to the data. It costs nothing in T3 so far: the only reference to Section 3 is "in accordance with section 3 of these rules" in Section 26, which is found by its number, not its heading.
  4. No bge query prefix. The model makers say version 1.5 retrieves well without it, and leaving it out keeps the setup simpler.

## T2a. University Policies and Guidelines for Students (2026-11-19)
- Built: `rag/src/t2a_chunk_policies.py`. The config lists the 11 documents of this part in handbook order. Each entry has its PDF pages, the text its title starts with, and for three documents the text of the line right after it ends. The fraternity entry also says that its sections have no headings.
- How it reads the PDF: row by row. PyMuPDF sometimes breaks one printed row into one line per word ("Section", "25.", "Prescriptive"), so lines at the same height are joined back into one row. Each row is sorted: a footnote (under 10 pt), a chapter title (bold, starts with "Rule N - "), a section label, or body text that belongs to the section above it. The title of each document is its first row plus the rows right after it in the same font size and weight, and it becomes the `document` field.
- Terms (changed Nov 23, Ezra's decision): a document is one of the separate texts in this part, like the conduct rules or the Privacy Notice. The plan and the proposal call these rule sets. A chapter is what the handbook calls a "Rule", like "Rule IV - Prosecution of Cases". The chunk fields, the CSV columns and the names inside the script all use these two words.
- How a section starts: a row that begins with "SECTION 4." or "Section 4." (any case). An in-text reference like "Section 7 of this Code" does not start a row with a label and a period, so it is not taken as a new section. The section counts below show that no extra sections were made. When section numbers repeat inside a document (the fraternity rules start again at Section 1 in every chapter), the ids include the chapter number.
- Chapter titles are found because they are the only lines in bold. They are cut out of the chunk text and saved in a new field, `chapter`.
- Outputs in `rag/outputs/`: `chunks_policies.json` (id, heading, part, document, chapter, text, tokens), `t2a_long_sections.csv`, `t2a_footnotes.csv` (each footnote and the chunk it falls in), `t2a_left_out.csv` (text inside a document that is in no chunk).
- Id scheme: `conduct-N`, `ash-N` (Anti-Sexual Harassment Code), `fraternity-ROMAN-N` (Revised Rules and Regulations Governing Fraternities, Sororities and Other Student Organizations, like `fraternity-IV-7` for Rule IV, Section 7), `hazing-N` (Rules and Regulations Implementing RA 8049). The hazing rules also have chapters (Rule I to IV), but their sections run 1 to 17 straight through, so the id needs no chapter number.
- Checked:
  - Section counts match the review page: conduct 28, Anti-Sexual Harassment Code 33, fraternity 34 in 8 chapters, hazing 17. With the 7 whole-document chunks below, 119 chunks in total, in handbook order.
  - No empty chunks, and the ids are unique.
  - The 28 conduct chunks (id, heading and text) and the conduct footnotes are exactly the same as the T1 output.
  - 10 random chunks from the three new documents (seed 197, conduct left out because T1 checked it): hazing-3, ash-2, ash-17, ash-21, ash-3, ash-25, hazing-8, ash-16, ash-6, hazing-11. None of the 10 was a fraternity chunk, so I added fraternity-I-2, III-3, IV-7, V-3 and V-6, because the fraternity rules are the hardest to split. Each one was compared word for word with the PDF text from PyMuPDF's plain `get_text()`, which is a different way of reading the text than the chunker uses. All 15 match exactly, and each one stops right where the next section, chapter title or footnote begins in the PDF. I also read the short ones in full. After the whole documents were added, the sample (same seed) changed to fraternity-VII-4, special-power, ash-14, ash-18, pending-cases, hazing-16, ash-22, hazing-2, ash-13, ash-3. These were checked the same way, and so were all 7 whole-document chunks. All match exactly. This was a text comparison and not a look at the printed page, so Ezra may want to open two or three in the PDF.
  - No chunk contains a chapter title, the RA 8049 Nota Bene, or the note at the end of the fraternity rules.
- Length per document (tokens, bge tokenizer):

  | Document | Chunks | Min | Median | Max | Over 512 |
  |---|---|---|---|---|---|
  | conduct | 28 | 18 | 70.5 | 1525 | 1 |
  | ash | 33 | 24 | 174 | 998 | 3 |
  | fraternity | 34 | 25 | 79 | 1271 | 1 |
  | hazing | 17 | 20 | 73 | 674 | 1 |
  | whole documents | 7 | 217 | 488 | 7429 | 3 |

- Sections over 512 tokens (input for open decision 3): conduct-25 Sanctions (1525), fraternity-I-1 (1271, the list of acts and their penalties), ash-16 Procedures on the Determination of Sexual Harassment (998), ash-21 Formal Procedure under the ASH Hearing Committee (941), hazing-9 Hazing resulting in injuries, penalized (674), ash-4 Definitions (638), and three whole documents: privacy (7429), org-guidelines (2610), soa-policies (743). Nine in all.
- Footnotes: found by font size, as in T1. Body text is 11 pt in every document, and footnotes are 8 to 9.5 pt. The Anti-Sexual Harassment Code and the hazing rules have no footnotes. New ones in this part:
  - The footnote of fraternity Rule IV Section 7 ("*Section 7 is adopted from Section 19, Revised Rule on Summary Procedure") falls in fraternity-V-3. This is finding 1 in the plan. It is removed, so it makes no wrong edge.
  - The fraternity title footnote falls before the first section. It has real content for T3: it says that "SDT rules" means the Rules and Regulations on Student Conduct and Discipline. fraternity-VII-1, VII-3 and VII-4 and hazing-14 and hazing-16 refer to "the SDT Rules".
  - The whole documents add four: the Director of Student Affairs note in special-power, two "is now" name notes in org-guidelines ("UPV Dean of Students is now UPV Director of Student Affairs", "OSPS is now Office of Student Affairs"), and the approval line of soa-policies (below).
  - The note at the end of the fraternity rules ("As per Memorandum Circular No. 95-11-92 ... took effect at U. P. Visayas on December 20, 1995") is printed in 9.5 pt, so it is treated as a footnote and falls in fraternity-VIII-1.
- Differs from the plan:
  - The fraternity sections have no headings in the handbook. They read "Section 1. - Members and officers of...". All 34 get an empty heading. The new `chapter` field keeps the chapter title, like "Rule IV - Prosecution of Cases". This matters for T3, because fuzzy matching on headings cannot find a fraternity section. Whether T3 should also match on the chapter title is for Ezra to decide. I did not settle it.
  - The heading rule changed in two small ways so that the hazing headings are found. A heading now also ends at a dash (" - " or "–"), because hazing Sections 13, 14, 16 and 17 end their heading with a dash and not a period. And a heading can now be up to 15 words, not 10, because hazing Section 13's heading has 13 words. The conduct headings come out the same as in T1.
  - hazing-12 gets a cut heading: "Liability of faculty adviser, faculty members and other U". The heading ends at the period in "U.P". Left as it is (decision 13).
  - One opening paragraph sits between a chapter title and its Section 1, so it is in no chunk. It is fraternity Rule I: "These rules shall apply to all fraternities, sororities and other student organizations, regardless of whether or not they are officially recognized by the University, and without prejudice to the provisions of Republic Act No. 8094, otherwise known as the "Anti-Hazing Law."" It is saved in `t2a_left_out.csv`, together with the preambles below.
- Parts with no numbered sections (Ezra's decision, Nov 23): each is one chunk, with its title as the heading. The title is found by font: it is the first line of the part plus every line right after it in the same font size and weight. So "UPV Guidelines for Student Organizations / and Activities" (two 18 pt lines) is one title, and the bold 11 pt subheadings under it ("I. Background") stay in the text. The paper should say: parts with no numbered sections were kept as one chunk each, with their title as the heading.

  | Id | Title (heading) | Printed pages | Tokens | What it is |
  |---|---|---|---|---|
  | rights | Student Rights and Obligations | 78-79 | 488 | Prose and three lettered lists of student rights |
  | special-power | Special Power as Regards Student Discipline Granted to the Dean of Students | 91-92 | 286 | Quotes two Board of Regents decisions that let the Director suspend a student for up to 30 days at once |
  | pending-cases | Immediate Reporting of Students with Pending Disciplinary Cases | 92-93 | 361 | Quotes a 1978 memo: no clearance while a discipline case is pending |
  | org-guidelines | UPV Guidelines for Student Organizations and Activities | 115-122 | 2610 | An outline (I. to IV., then A., B., C.) on recognition, rights, advisers and activities |
  | soa-policies | Student Organizations and Activities (SOA) Program Policies for AY 2024-2025 | 123-125 | 743 | Items like "I.1 Hold over of Officers" |
  | soa-requirements | Student Organizations and Activities Updated List of Requirements for AY 2024-2025 | 126 | 217 | Three checklists: online, on-campus and off-campus activities |
  | privacy | UP Privacy Notice for Students | 150-167 | 7429 | Personal data, rights under the Data Privacy Act, breach forms, contact lists |

  - Why it matters for the graph: two of the few explicit references in the handbook are in these parts. org-guidelines has "pursuant to Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities" (to fraternity-VI-5, finding 2). soa-policies has "Please see the Updated List of Requirements on page 126" (to soa-requirements, finding 3). Both are now inside chunks.
  - The Privacy Notice has only section numbers of outside laws ("Section 9 of RA 9500", "Sec. 11 (f) of the DPA", finding 7). T3 must skip them, as it does for the other outside laws.
  - The approval line under the SOA Program Policies title ("(Approved as per Chancellor's NOA 23-1540 dated September 11, 2023)") is printed in 9.5 pt, so the footnote rule takes it out and lists it with the footnotes. The same line in the Guidelines is 11 pt, so it stays in that text.
  - org-guidelines, soa-policies and privacy are over 512 tokens. The model sees only the first fifth of org-guidelines and almost none of privacy. This goes to open decision 3 with the other long chunks.
- Still in no chunk: the preambles of the documents (the approval line and opening sentence of the Anti-Sexual Harassment Code, the "Whereas" clauses of the fraternity rules and of the hazing rules), the opening paragraph of fraternity Rule I (above), and the Nota Bene and Reference after hazing Section 17 (printed 148 to 149). The Nota Bene sums up RA 11053 and is full of that law's section numbers ("Sec. 2a", "Sec. 4", "Sec. 14"). Leaving it out also keeps them out of the graph (finding 7). `t2a_left_out.csv` lists all of these (4 rows) except the Nota Bene, because the hazing document ends right before it.
- Differs from the proposal (each one needs a choice: change the paper, or change the code to match the paper):
  1. Section 2.3 says the policies are split on "SECTION N." headings. In the handbook the documents also write "Section N.", and the fraternity rules have chapters ("Rule I - ...") whose sections start again at 1. Suggested: change the paper.
  2. Section 2.3 says each section becomes one chunk. Parts with no numbered sections are now one chunk each, with their title as the heading (Ezra's decision, Nov 23). Suggested: change the paper.
  3. Section 2.3 says each chunk keeps its heading. The 34 fraternity sections have none, so they keep their chapter title in the `chapter` field instead. If T3 also matches on chapter titles, Section 2.4 changes too. Suggested: change the paper.
  4. Section 2.4 says "Section 2" is linked to Section 2 of the same rule set (the proposal's word for a document). In the fraternity rules that is not enough, because every chapter has its own Section 2. It has to be the same chapter. Suggested: change both. T3 links inside the same chapter for the fraternity rules, and the paper says so.
  5. Section 2.2 lists what is excluded (messages, vision and mission, history, annexes). Some text inside the University Policies part is also in no chunk: the preambles of the documents, the opening paragraph of fraternity Rule I, and the Nota Bene after the hazing rules. Suggested: change the paper (one sentence).
  6. The proposal does not mention the 512-token limit of the embedding model. Nine chunks are over it (see above). Open decision 3. Not settled yet.
  7. The proposal does not say how the start and end of each document are found. They are set by hand in the script's config: the PDF pages (from the table of contents), the text the title starts with, and where needed the line right after the document. Inside each document the sections are found by pattern, as Section 2.3 says. For the 7 documents with no numbered sections, the config gives the whole chunk, and only the title is found by font. Ezra decided on Nov 23 to keep the config and not read the boundaries from the table of contents in code. The paper still needs the sentence. Suggested wording, not yet agreed: "The start and end of each document were taken from the table of contents, and each document was split into sections by pattern."
- Code clean-up (Nov 23, Ezra asked for simpler, more readable code): `t2a_chunk_policies.py` and `t1_conduct_baseline.py` were rewritten to read the PDF row by row (above). Checked by comparing outputs before and after. The four T1 outputs are byte-for-byte the same as the committed ones, baseline ranks included. In T2a, `chunks_policies.json` and `t2a_long_sections.csv` are byte-for-byte the same. `t2a_footnotes.csv` has the same rows, now in handbook order. `t2a_left_out.csv` now also lists the preambles (above). The T1 entry above describes the old T1 code, but its results still hold.

## T2b. Academic Information, Support Services, the full chunk file and the baseline (2026-11-24)
- Built: `rag/src/t2b_chunk_all.py`. It chunks Academic Information (printed pages 16 to 44) and Support Services and Facilities (45 to 77), adds the 119 policies chunks from `outputs/chunks_policies.json`, and writes `outputs/chunks.json` with 160 chunks in handbook order. Then it builds the search index with long sections split into pieces (decision 25) and runs the baseline questions. Run `src/t2a_chunk_policies.py` first, because T2b reads its output.
- Also changed: `src/t2a_chunk_policies.py` now saves `page`, the printed page where a section starts (PDF index minus 4, from T0). Nothing else changed: `chunks_policies.json` is the same as before apart from the new field, and the three T2a CSV files are byte-for-byte the same. The pages match the table of contents (conduct 80, Anti-Sexual Harassment Code 94, org-guidelines 115, privacy 150).
- Ezra's choices in this session (Nov 24), all as suggested:
  1. Academic Information: a section starts at every bold heading in capital letters (the 28 in the table of contents) and at every run-in heading, which is a bold phrase that ends in a period at the start of a line, followed by plain text. The run-in rule finds exactly four, all in Scholastic Delinquency: Warning, Probation, Dismissal and Permanent Disqualification. So 32 chunks. Smaller bold subheadings, like "Within the University" under Cross-Registration, stay inside their chunk. Probation is the chunk right before Dismissal, so "the preceding rule" in Dismissal can be linked by position in T3.
  2. Support Services: one chunk per heading in the table of contents. These are the office headings (A. to E., 14 pt) and the four services under the Office of Student Affairs (12 pt). So 9 chunks. The 11 pt bold lines in this part are a mix of subheadings, scholarship names, staff names and "VISION" or "MISSION", so they are not used.
  3. Ids: `academic-1` to `academic-32` and `support-1` to `support-9`, numbered in reading order. The handbook does not number these sections, so the numbers are ours.
  4. A cut between two pieces never falls inside a word. If token 510 is in the middle of a word (the tokenizer splits rare words into parts), the cut moves back to the start of that word. A piece can then be a few tokens shorter than 510, and the overlap a few tokens longer than 50.
- Fields: every chunk has id, heading, part, document, chapter, page, text and tokens. In the two new parts:
  - heading is the heading as printed, so the main headings are in capital letters ("LEAVE OF ABSENCE (LOA)"). A run-in heading loses its period ("Dismissal").
  - document is the main heading the chunk belongs to. For Academic Information that is the chunk's own heading, and for the four run-in sections it is "SCHOLASTIC DELINQUENCY". For Support Services it is the office heading, so the four services have "A. OFFICE OF STUDENT AFFAIRS (OSA)".
  - chapter is empty.
  - text starts with the heading. This is unlike the 7 whole-document chunks of T2a, whose title is not in the text, and like the numbered sections, whose text starts with their heading. So the count of chunks with no title in the embedded text stays at 41 (decision 23).
- How the text is read: the same row-by-row reading as T2a. Two small differences. Spans under 7 pt are dropped, because they are the raised footnote marks (the "1" after "SCHOLASTIC DELINQUENCY"). And a space is put after every bullet sign "●", because the PDF prints some bullets right against the next word. The tokenizer then read "●Grants" as "●" and "##grants" and not as the word "grants". 26 bullets in support-4, support-7 and support-9 had this.
- Footnotes: Academic Information has two, found by font size as in T1 (body 10.5 to 12 pt, footnotes 8 and 9 pt). They are removed and listed in `outputs/t2b_footnotes.csv`:
  - academic-11 (Registration): "* Please refer to the payment process through Land Bank from the Cash Office (page 169)". This is the "(page 169)" page reference in finding 3 of the plan. With the footnote removed, it is in no chunk. It points to the annexes, which are outside the corpus anyway.
  - academic-21 (Scholastic Delinquency): "OVPAA MEMORANDUM NO.: 2023-55", the source of the rules.
  - Support Services has no footnotes: no underscore line and no "*" note on any of its pages. Its tables and scholarship lists are printed at 8 to 9.5 pt, so the font-size rule would delete real text there. The rule is switched off for this part in the config.
- Length per part (tokens, bge tokenizer), also in `outputs/t2b_part_stats.csv`:

  | Part | Chunks | Min | Median | Max | Over 512 |
  |---|---|---|---|---|---|
  | Academic Information | 32 | 34 | 240.5 | 1476 | 4 |
  | Support Services and Facilities | 9 | 117 | 952 | 4226 | 7 |
  | University Policies and Guidelines for Students | 119 | 18 | 93 | 7429 | 9 |

- Sections over 512 tokens and how many pieces each got (20 in all, also in `outputs/t2b_long_sections.csv`): academic-5 Classification of Students (1476, 4 pieces), academic-6 Admission (816, 2), academic-11 Registration (580, 2), academic-30 Graduation with Honors (603, 2), support-2 Guidance and Counseling (566, 2), support-4 Scholarships and Financial Assistance (4226, 10), support-5 Residential Services (952, 2), support-6 Health Services (592, 2), support-7 Library Services (1125, 3), support-8 TLRC (1848, 4), support-9 Gender and Development (1494, 4), conduct-25 (1525, 4), ash-4 (638, 2), ash-16 (998, 3), ash-21 (941, 2), org-guidelines (2610, 6), soa-policies (743, 2), fraternity-I-1 (1271, 3), hazing-9 (674, 2), privacy (7429, 17). The index has 218 pieces for 160 sections.
- The search functions for T4: `build_index(chunks)` splits and embeds, and `rank_sections(index, question)` returns every section with its score, best first. A section's score is the score of its best piece. The piece size (510) and the overlap (50) are constants at the top of the script.
- Checked:
  - 160 chunks, no empty chunks, ids are unique, every chunk has a page.
  - Every piece is at most 512 tokens with the model's own 2 tokens counted.
  - The pieces of every section, joined back with the overlaps taken out, give the section's text exactly. The join uses only the piece texts: each piece is joined at the longest end of the text so far that it starts with.
  - The 10 random chunks (seed 197): support-3, academic-1, academic-9, academic-11, academic-2, academic-13, academic-8, academic-3, academic-32, academic-30. I compared all 41 new chunks, not only these 10, with the PDF text from PyMuPDF's plain `get_text()`, as in T2a. 39 match word for word. The other two differ only by their removed footnote: academic-11 matches exactly once the footnote is put back, and academic-21 also has the raised "1" glued to its heading in the plain text. As in T2a this was a text comparison, not a look at the printed page.
  - No text sits between the part title and the first heading in either part.
- Baseline (`outputs/t2_baseline_full.csv`): the 5 T1 questions word for word, Ezra's 6 new questions word for word, and the earlier shabu question marked "tried earlier". Each was run twice with the same code: on an index of only the 28 conduct sections, and on the whole handbook. Both indexes split long sections. Columns: index, set, question, top 5, and yes/no and rank for conduct-2 and conduct-25.

  | Question | conduct-2 rank (28 / whole) | conduct-25 rank (28 / whole) |
  |---|---|---|
  | T1 cheating | 2 / 2 | 1 / 1 |
  | T1 gambling | 1 / 1 | 2 / 4 |
  | T1 knife | 3 / 8 | 1 / 6 |
  | T1 drinking | 1 / 1 | 3 / 5 |
  | T1 damaging property | 2 / 2 | 1 / 1 |
  | new cheating | 2 / 2 | 1 / 1 |
  | new gambling | 1 / 2 | 2 / 8 |
  | new knife | 1 / 2 | 2 / 8 |
  | new drinking beer in the dorm | 1 / 1 | 5 / 27 |
  | new damaging property | 2 / 3 | 1 / 1 |
  | new shabu | 1 / 1 | 3 / 8 |
  | tried earlier shabu | 3 / 22 | 4 / 40 |

  - What the splitting changed: on the 28 conduct sections, the earlier shabu question now has conduct-25 at 4. In T1, with conduct-25 cut off at 512 tokens, it was 11. The other old ranks moved by at most one place.
  - What the bigger index changed: conduct-2 stays in the top 3 for 10 of the 12 questions. conduct-25 drops out of the top 5 for 6 of the 12 (the T1 knife question, the new gambling, knife, drinking and shabu questions, and the earlier shabu question). For four of them it is at 6 or 8, so a top 8 still has it. For the new drinking question it is at 27, while conduct-2 is at 1. That is the case the reference graph is meant for: conduct-25 refers to conduct-2. For the earlier shabu question both are far down (22 and 40).
  - What pushes conduct-25 down: mostly the fraternity rules on misconduct (fraternity-I-1 and I-3), ash-18 Preventive Suspension, and the Privacy Notice.
- Differs from the plan:
  - The plan says the six new questions had never been run. They had: `src/t1_conduct_baseline.py` already lists them, and `outputs/t1_baseline.csv` has them as rows 7 to 12 (commit 0b831b7). That run was on the 28 conduct sections without the split. I did not change either file.
  - The Privacy Notice (privacy, 17 pieces) is in the top 5 for 5 of the 12 whole-handbook questions (the new cheating, gambling, knife and shabu questions, and the earlier shabu question), though it has nothing on penalties. Scoring a section by its best piece gives a section with many pieces many chances to score high. Ezra decided on Nov 24 to keep scoring by the best piece. Why it happens, from the scores of all 17 pieces:
    - Only its best one or two pieces reach the top 5, and only just (for the new cheating question its best piece scores 0.613, and the 5th section also scores 0.613). Its middle piece scores 0.575 and is in the top 5 for no question. So the many pieces are what let it in.
    - It happens only for the casual questions (5 of the 7), never for the 5 T1 questions. With casual wording every section scores lower: the 5th place needs 0.54 to 0.63, against 0.63 to 0.73 for the T1 questions. So a loosely related piece gets in more easily.
    - The pieces that win are about students and rules, and are written to "you": "determine your academic progress and compliance with the University's retention and other rules; ... act on appeals on such matters", "any offense that you have committed ... for which disciplinary proceedings may be conducted". My guess, not measured: the model matches "a student in trouble with the rules", not penalties.
  - The last four subheadings of Library Services (Web and Online Services, Ways to Access eBooks, Online Assistance, Email Addresses) are followed by pictures only, so support-7 ends in four headings with no text.
  - Permanent Disqualification (academic-25) also holds the general paragraphs printed after it, on grades of INC and 4 in the GWA and on readmission of dismissed students. They belong to Scholastic Delinquency as a whole, but the run-in rule puts them in the last run-in section. Left as it is (decision 13).
  - Support Services chunks are much bigger than the other sections. Scholarships and Financial Assistance (support-4) is 4226 tokens and holds the whole list of about 30 scholarships.
- Differs from the proposal (each one needs a choice: change the paper, or change the code):
  1. Section 2.3 says the text is split on headings such as "SECTION N.". Academic Information and Support Services have no section numbers. They are split on bold headings in capital letters and, in Academic Information, on run-in headings like "Probation.". Suggested: change the paper.
  2. Section 2.3 says each section of the handbook becomes one chunk. In Support Services one chunk is one heading of the table of contents, which can hold many subheadings (support-4 holds about 30 scholarships). Suggested: change the paper.
  3. Footnotes (row 1 of the proposal log): the other two parts are now counted. Academic Information has 2, and one of them is a page reference. Support Services has none. Suggested: change the paper, in the same sentence as row 1.
  4. The ids of the two new parts are numbers in reading order that the handbook does not print. Section 2.3 only asks for a unique id, so this may need no change. Suggested: one phrase in the paper, if any.

## T2d. One chunking script per layout (2026-11-24)
- Built, all in `rag/src/`:
  - `chunkers/pdf_reader.py`: the one shared step. `read_fragments` gives, for each printed line, the PDF fragments at that height with their text, size and bold flag. `make_line` joins them into one line with its text, font size, bold or not and printed page, and drops page footers and underscore lines. `read_lines` does both. It decides nothing about headings, sections or footnotes.
  - Six chunkers, one per layout: `policy_sections.py` (conduct rules and the Anti-Sexual Harassment Code), `policy_fraternity.py`, `policy_hazing.py`, `policy_documents.py` (the 7 documents with no numbered sections), `academic.py` and `support.py`. Each has its own pages and title strings at the top and its own loop over the lines.
  - `build_chunks.py` runs the chunkers in handbook order, applies `data/chunk_corrections.csv`, counts tokens and writes `outputs/chunks.json`, `footnotes.csv`, `long_sections.csv` and `part_stats.csv`.
  - `search.py` has `split_into_pieces`, `build_index` and `rank_sections`, moved as they were. Run by itself, it prints the checks of decision 25.
  - `baseline.py` runs the 12 baseline questions on the whole handbook into `outputs/baseline.csv`.
- How the shared file stays free of switches: the old T2b script dropped fragments under 7 pt and noted the bold words at the start of a line. `academic.py` and `support.py` do this themselves. They call `read_fragments`, drop the small fragments, then call `make_line`. The policy chunkers call `read_lines`. No function in `pdf_reader.py` takes an argument that changes what it does.
- Why `support.py` also drops fragments under 7 pt: the title of the next part, "University Policies and Guidelines for Students", is printed in 4 pt on printed page 78, before "Student Rights and Obligations". Without the rule it would land at the end of support-9. The old T2b script already did this for both parts.
- Step 1, same output: with no rule changed, the new scripts wrote an `outputs/chunks.json` that is byte for byte the same as the committed one (`git show HEAD:rag/outputs/chunks.json`, checked with `cmp`). The 17 footnotes were the same too. Only one row changed: the fraternity title footnote now falls in `fraternity-preamble` and not "(before the first section)". The long sections and part stats were also the same.
- Step 2, the two rule changes of decision 29:
  - The text of each of the 7 whole-document chunks now starts with its title, then one space, then the old text.
  - Five new chunks hold the text that was outside every section: `ash-preamble` (60 tokens, page 94), `fraternity-preamble` (394, page 127), `fraternity-I-preamble` (60, page 128, chapter "Rule I - Actionable Misconduct and Penalties"), `hazing-preamble` (162, page 142) and `hazing-nota-bene` (621, page 148, heading "NOTA BENE"). The texts of the four preambles are the same, word for word, as the four rows of the old `t2a_left_out.csv`. Each page was checked against the PDF.
- Checks (the "Done when" list):
  1. `python src/build_chunks.py` writes 165 chunks, with no empty chunk, no repeated id, and a page for every chunk.
  2. Against the committed file: the 153 chunks that are not whole documents are the same in every field. Each of the 7 whole documents differs only in its text (its heading, one space, then the old text, checked exactly) and its token count. The old order is kept, and the 5 new chunks sit right before ash-1, before fraternity-I-preamble, before fraternity-I-1, before hazing-1, and after hazing-17.
  3. Word count, with PyMuPDF's `get_text("words")`, a different way of reading than the chunkers use. Printed pages 16 to 167 have 42,092 words once each page's footer and the 12 underscore lines are taken out. The chunk texts have 41,264, the titles of parts, documents and chapters 113, the "SECTION N." labels 258 and the 17 footnotes 457. That is 42,092 in all. Five words differ, and none of them is lost text. Four are footnote marks: the raised "1" after "SCHOLASTIC DELINQUENCY", the "[1]" in front of its footnote (both under 7 pt), and the "*" after the titles of the conduct rules, the special power document and the fraternity rules (the title loses its "*"). The fifth is one "-" more in my count of labels than on the page, because the check counted a dash after every fraternity "Section N." label, and not every label has one. The check was a one-off script outside the repo. Ezra decided not to keep it (Nov 24), so only this result remains.
  4. `python src/search.py`: every piece is at most 512 tokens with the model's own 2 tokens counted, and the pieces of every section join back into its text. 224 pieces for 165 sections.
  5. `python src/baseline.py` writes `outputs/baseline.csv`.
  6. No file in `src/` or `outputs/` has a task number in its name. A search of `src/`, the README and `.gitignore` finds no name of a deleted file.
- Also checked: `data/chunk_corrections.csv` has the header only. A test row whose find text was in the chunk 15 times stopped the build with an error, an unknown id stopped it too, and a good row was applied once. The file was then put back to the header only and the chunk file rebuilt.
- Deleted with `rm`, nothing staged: the four old scripts and the twelve old output files listed in the plan.
- Sections over 512 tokens: 21 now, not 20. The new one is `hazing-nota-bene` (621 tokens, 2 pieces). org-guidelines, soa-policies and privacy grew a little with their titles, but got no new pieces.
- Baseline on the whole handbook, ranks of conduct-2 and conduct-25, T2b then now:

  | Question | conduct-2 (T2b / now) | conduct-25 (T2b / now) |
  |---|---|---|
  | T1 cheating | 2 / 2 | 1 / 1 |
  | T1 gambling | 1 / 1 | 4 / 4 |
  | T1 knife | 8 / 8 | 6 / 6 |
  | T1 drinking | 1 / 1 | 5 / 6 |
  | T1 damaging property | 2 / 2 | 1 / 1 |
  | new cheating | 2 / 2 | 1 / 1 |
  | new gambling | 2 / 2 | 8 / 8 |
  | new knife | 2 / 2 | 8 / 8 |
  | new drinking beer in the dorm | 1 / 2 | 27 / 30 |
  | new damaging property | 3 / 3 | 1 / 1 |
  | new shabu | 1 / 1 | 8 / 8 |
  | tried earlier shabu | 22 / 22 | 40 / 39 |

  - Only the two drinking questions changed in a way that matters. The new `fraternity-preamble` (the "Whereas" clauses on violence and "erring students on campus") is 1st for the beer in the dorm question and 5th for the T1 drinking question. It pushes conduct-2 and conduct-25 down one place in the first case and conduct-25 down one place in the second. No other new chunk is in any top 5. Why the preamble scores so high is a guess, not measured: it talks about students' misconduct in general, as these questions do.
- Differs from the plan:
  - The plan says `hazing-nota-bene` runs "from NOTA BENE to the end of that note". The note is followed on the same page by a bold "Reference" line and one paragraph that gives RA 11053's full title and date ("Approved 29 June 2018"). That paragraph is in no section either, so under decision 29 it cannot be dropped. It is now the end of `hazing-nota-bene`, which runs to the end of the hazing pages. Splitting it off would make a 166th chunk. Ezra confirmed on Nov 24 that it stays in `hazing-nota-bene`.
  - The Nota Bene brings the section numbers of RA 11053 into a chunk ("Sec. 2a", "Sec. 4", "Sec. 14", finding 7). T3 must skip them as outside-law references, like those in the Privacy Notice.
  - `baseline.csv` has no column for which set a question is from, though the plan asks for one. Ezra dropped it on Nov 24, because the labels made the printout hard to follow. The 12 questions are the same, word for word and in the same order: the 5 T1 questions, then Ezra's 6 new ones, then the earlier shabu question. `baseline.py` now prints one short block per question: the question, the two ranks, and the top 5. The numbers did not change.
  - `long_sections.csv` has id, heading and tokens, as the plan says. The old T2b file also had the number of pieces. That number is now printed by `search.py`.
  - The hazing chunker has no footnote rule, because the hazing rules have no footnotes. The output is the same without it.
  - Black is not installed in `rag/.venv`. I ran it from a throwaway venv outside the project, and all 10 new files pass. Nothing was added to `requirements.txt`.
  - In `rag/README.md` I also changed "`src/`: one script per task", which is no longer true, besides the line that named `src/t0_check_pdf.py`. That line is now a three-step "Run" list.
- Differs from the proposal:
  - The five new chunks and the titles in the whole-document texts are row 24 of `docs/PROPOSAL-CHANGES.md`. They also close row 6 (text in no chunk): no text is left out now except headers, footers, footnotes and titles. Row 15 can now say 34 chunks have no title in their embedded text, not 41. Suggested for all three: change the paper.
  - New, small: the Nota Bene chunk also holds the reference line under it (above). It is covered by the same sentence as row 24. Suggested: change the paper, no new row needed.

## T2c. Gold list sweep (2026-11-24, Ezra's hand check of the records still to come)
- Built: `rag/src/gold_sweep.py`. Run from `rag/` with no arguments, it reads every chunk. Run with chunk ids after it, it reads only those chunks (this is how the trial ran). It reads the three prompt files in `rag/prompts/` and has no copy of their text.
  - Reader: one call per chunk to `claude-sonnet-5-5`. The system prompt is the definition, the reader instructions, then every chunk with its id, document, chapter (when it has one), heading, page and text. The user message is only "Section to read: <id>". The answer form allows only the 165 chunk ids, the four document names and `unknown` as target.
  - The script's own checks, in this order: copies (same source, target and quote, with spaces squashed) are kept once with the stronger label, then each record is checked for the quote being in the source, the quote length, a real target, a target that is not its own source, and the outside-document words.
  - Evaluator: one call per record that passed, to `claude-opus-5-5`. The user message has the quote, the source chunk and the target chunk in the same form the reader saw, or the name of the whole document. It does not get the reader's label or note.
  - Outputs, all in their own folder `outputs/gold/` (Ezra asked for this on Nov 24): `gold_review.csv`, `gold_review.html` and `gold_sections_to_read.csv`. It prints the counts per label, per verdict and per check group, and the tokens used by each model.
  - The random seed is 197. The 30 chunks to read are drawn first, from all 165 chunks, then the term sample from the term records.
  - Prompt caching: one cache mark at the end of each model's system prompt. It worked in the trial: the reader wrote the 99,069-token prompt once and read it from the cache for the other 4 calls. The evaluator wrote its 4,101-token prompt once and read it 13 times.
- Checked before any paid call: all 15 example sentences in `reference_definition.md` are inside their chunks. The key line exists in `rag/.env` (counted, not opened or printed). A run with a fake API client on made-up records showed that copies are merged with the stronger label kept, all four failing checks are caught and not sent on, a record with target `unknown` gets `unsure`, the outside-document flag fires on "RA 9500", "R.A. 11053", "BOR" and "Memorandum" but not on "BORDER", and the sample sizes are 34, 50, 66 and 81 for 50, 100, 200 and 500 term records, as in decision 17.
- Trial run, 5 chunks picked by Ezra from a mix I proposed: conduct-25 (many "Section 2"), academic-24 ("the preceding rule"), fraternity-II-1 ("Rule IV, Section 4"), hazing-14 ("SDT Rules") and privacy (7,434 tokens, with only section numbers of outside laws). It took 82 seconds for 19 calls.
  - 14 records, no copies, none failed a check. Labels from the reader: 5 explicit, 1 implicit, 8 term. Verdicts: 12 correct, 1 wrong_label, 1 not_a_reference. In Ezra's check: 7 explicit or implicit, 7 term records in the sample (with only 7 term records, the formula takes all of them).
  - Explicit: conduct-25 to conduct-2, conduct-20 and conduct-18 (the three links T1 found), academic-24 to academic-23 by "the preceding rule", and fraternity-II-1 to fraternity-IV-4. Implicit: hazing-14 to the whole conduct document by "the SDT Rules". All six correct.
  - The privacy chunk gave 8 term records, all to Academic Information sections (change of matriculation, dropping, leave of absence, readmission, graduation, graduation with honors, attendance, admission). The reader listed none of the outside-law section numbers, so the outside-document flag did not fire. The evaluator moved "submission of medical certificates in order for your absences to be excused" (to academic-17, Attendance) from term to implicit, and said the student pledge record (to academic-6) is not a reference.
- Tokens and cost of the trial (prices of Nov 2026: Sonnet 5.5 $2 in, $10 out, $2.50 cache write, $0.10 cache read per million; Opus 5.5 $4, $20, $5, $0.20):
  - Reader: 80 input, 99,069 cache write, 396,276 cache read, 3,029 output. About $0.32.
  - Evaluator: 105,063 input, 4,101 cache write, 53,313 cache read, 3,092 output. About $0.51.
  - Trial total about $0.83.
- Estimate for the full run: the reader costs about $3 (one cache write, 164 cache reads, output at the trial's rate). The evaluator costs about $0.017 per record when the source chunk is short, and the trial's $0.037 per record was raised by the long privacy chunk, which was the source of 8 of the 14 records. The number of records is not known. At 200 to 600 records the evaluator costs about $3.50 to $22. So the full run is likely about $8 to $15, and at most about $25. It should take under an hour.
- Full run (Nov 24, run by Ezra on his own laptop, on the 165 chunks of commit `4a71159`, both models at high effort):
  - Chunks read: 165 of 165. None was refused and none came back empty.
  - Records: 154, from 80 chunks. The other 85 chunks gave no record. No copies were found.
  - Labels from the reader: 92 term, 38 implicit, 24 explicit.
  - Verdicts: 131 correct, 6 wrong_label, 4 wrong_target, 2 not_a_reference, 6 unsure, 5 failed_check. Every record has a verdict.
  - In Ezra's check: 64 records are in it because the reader or the evaluator called them explicit or implicit. That is the 62 explicit and implicit records plus 2 term records the evaluator called implicit (rows 26 and 115). The other 90 term records gave a sample of 47. 43 records are not in the check.
  - `gold_sections_to_read.csv` has 30 different chunk ids.
  - 12 records point to a whole document (conduct, ash, fraternity or hazing), not to one section.
- What stands out in the full run, for Ezra's check:
  - The 5 failed checks. Row 83: ash-17 points to itself with "subject to compliance of requirements provided in this Section". Rows 104 to 107: one long sentence in soa-policies ("in conformance with the University Code, Rules and Regulations on Student Conduct and Discipline, UPV Guidelines for Student Organizations and Activities, Revised Rules and Regulations Governing Fraternities...") gave four records, one to each document it names (conduct, org-guidelines, fraternity, hazing). The quote is in the chunk, but it is over 300 characters, so the four records were not sent to the evaluator. They look like real references. All five are in Ezra's check.
  - academic-21 says "subject to the following minimum standards". The reader linked it to the four sections after it (academic-22 to academic-25). The evaluator said this points to a loose group of sections and not to one section, and gave 2 wrong_target and 2 unsure. Ezra's choice (Nov 24): count it as four explicit links, one to each standard. "The following" points by position, like "the preceding rule", which the plan already labels explicit. The sentence is only the opening of Scholastic Delinquency, and the chunking split the four standards into their own chunks.
  - 3 records have target `unknown` (rows 46, 111 and 127): "notwithstanding the provisions of the fore-going sections" in conduct-26, "as provided in these and other existing rules" in fraternity-II-2, and "under such rules that are favorable to the respondent" in fraternity-VII-6.
  - The outside-document flag fired on 6 records. All six name the hazing rules by their title "Rules and Regulations Implementing Republic Act No. 8049", or the fraternity rules by "as approved at the 1091st BOR Meeting". This is why it is a flag and not a rejection.
- Tokens and cost of the full run:
  - Reader: 2,689 input, 99,075 cache write, 16,248,300 cache read, 50,417 output. About $2.38. The cache was written once and read for the other 164 calls.
  - Evaluator: 251,117 input, 4,101 cache write, 594,645 cache read, 31,874 output. About $1.78.
  - Full run about $4.16. With the trial, about $4.99, which is what the API console shows for the key. It cost less than the estimate because there were only 154 records, not 200 to 600.
- Done-when check: every chunk was read (165 of 165), every record has a verdict (0 empty), `outputs/gold/gold_review.csv` exists with 154 rows numbered 1 to 154 in the same order as the HTML page, and the counts are above.
- Differs from the plan:
  - A record with target `unknown` is not sent to the evaluator, and its verdict is `unsure`. The plan did not say what to do with it, because the evaluator needs a target to judge. Ezra's choice (Nov 24). These records are almost always explicit or implicit, so Ezra checks them all anyway.
  - Each chunk in the reader's prompt also shows its document name. The plan names id, heading, page and text, and decision 22 adds the chapter.
  - Effort is set to `high` for both models. The plan says nothing on it. Opus 5.5 would otherwise use `medium`.
  - No refusal fallback. The API can rerun a refused call on another model, but that would bring in a third model without asking. A refused call is printed, and the chunk is listed as not read, or the record gets `unsure`.
  - The key is read from `rag/.env` by a five-line function, not by a library, so nothing is added to `requirements.txt`.
  - One record is one link, not one mention. conduct-25 says "Section 2" many times, and the reader gave one record for conduct-25 to conduct-2. This fits decision 19 (one row is one link). Recall in T3 is then counted per link.
  - The heading columns in the CSV show the chapter and the heading together ("Rule IV - Prosecution of Cases" for fraternity-IV-4), because the fraternity sections have no heading of their own. Each block of the HTML page also shows the labels, the verdict, the flags, the reader's note and the evaluator's reason above the two texts.
  - The full run waited for the second opinion on the chunks (T2e) and the hazing-12 heading fix, so the reader read the fixed chunk file.
- Seen in the trial: the text of conduct-25 started "Sanctions* a." T2e removed the footnote mark before the full run.
- Differs from the proposal: nothing new. Using the Claude API to draft the answer key is row 10 of `docs/PROPOSAL-CHANGES.md`, still open.

## T2e. A second opinion on the chunks (2026-11-24)
- What was done: the printed pages 16 to 167 were read as pictures, and a chunk list was made from them with the rules of decision 29 (and decisions 12, 20 and 27), without the chunking scripts or the chunk file. Then the list was compared with `outputs/chunks.json`, and every hard page was read against the chunk text that covers it. Nothing in `src/`, `outputs/chunks.json` or `data/chunk_corrections.csv` was changed.
- How: the pages were rendered as pictures at 110 dpi, and bigger where the print was small. Claude read them in five parts that start at a document start (16-44, 45-77, 78-114, 115-141, 142-167), one helper per part, working at the same time. Each helper got only the chunk rules, written out from the plan, and was told not to open `src/`, `outputs/` or this file. Step 3 was split the same way. The compare script was a throwaway outside the repo.
- Outputs in `rag/outputs/second_opinion/` (moved there from `outputs/` by Ezra's choice, so `outputs/` stays tidy. The plan names the old paths.)
  - `chunks.csv`: 166 chunks in reading order, with part, document, kind, heading, page, first eight words and last eight words. Its start pages run from 16, in order, and the last chunk (privacy) runs to 167, so no page is left out.
  - `hard_pages.csv`: 110 hard pages (tables, columns, boxes, pictures with words, footnotes, odd page breaks). 111 rows, because page 78 was listed by two helpers.
  - `differences.csv`: 32 findings. Columns as in the plan, plus `step` (2 or 3) and `kind`.
- Step 2, the counts:
  - Chunks in my list: 166. In the chunk file: 165. Same count in every document but one (the fraternity rules).
  - 162 chunks agree on the start page, the heading, the first eight words and the last eight words (lowercased words only).
  - 3 differ: the heading of conduct-3, the heading of hazing-12, and the first words of hazing-preamble.
  - 1 is only in my list: the "Note:" after fraternity Rule VIII, Section 1 on page 141. The chunk file drops it as a footnote. That is also why the fraternity rules have 37 chunks in my list and 36 in the file.
  - Each of the four differences was looked at again on the page. hazing-12: the page prints "...and other U.P official or employee.", so the chunk file is wrong (its heading stops at the period in "U.P"). conduct-3: the page has no mark where a heading would end, so the empty heading is right under the rule (decision 13). hazing-preamble: the line in brackets under the title is in the chunk, as decision 29 says. My list had taken it as part of the title. Page 141: see the findings below.
- Step 3: all 110 hard pages were read against the chunk text. On every page all the text is there, nothing extra came in, and the order is one a reader would follow, apart from the findings below. The two drawings in Academic Information (the Online Enrollment Flowchart on page 27 and the decision tree on page 35) are pictures: none of their words are in a chunk. The first line of conduct Section 5, printed below the footnotes on page 81, is in the right place. The tables (tuition discounts, dorm rates, the GE table, the Latin honors table, the deadline table) are read row by row.
- Findings, 32 in all, by kind (the CSV has each one with a quote and a suggested fix):

  | Kind | Rows | Chunk file wrong? |
  |---|---|---|
  | Space inside a web link | 11 | yes, sure |
  | Footnote mark left in the text | 5 | unclear |
  | Chunk boundary set by a rule | 4 | no (3), unclear (1) |
  | Heading field | 3 | yes (hazing-12), no (conduct-3), unclear (hazing-14) |
  | Small print removed as a footnote | 3 | yes (soa-policies), no (org-guidelines), unclear (page 141 note) |
  | Reading order | 2 | yes, not sure (grading scale), no (privacy addresses) |
  | Picture | 2 | no |
  | Printed typo | 1 | no |
  | Footnote list | 1 | no |

  15 say the chunk file is wrong, 9 say it is fine, 8 are unclear. 24 are sure, 4 likely, 4 not sure.
- The findings that need Ezra:
  1. Web links that wrap over two lines get a space where the line breaks, sometimes inside a word: "ADMINIST RATION", "PRELIMINAR Y", ".p df", "%2 0REPORT". One is in academic-5 (page 20, the UP ACTS Guide link), ten are in privacy (pages 150 to 163). The rule that joins lines with one space causes it. A fix could be a rule (no space where a line breaks inside a link) or rows in the corrections file.
  2. The approval line under the SOA Program Policies title (page 123, "(Approved as per Chancellor's NOA 23-1540 dated September 11, 2023)") is in no chunk. The footnote rule took it out because it is printed in small type. On the page it is not a footnote: it sits right under the title, with no rule line and no mark, the same as the approval lines on pages 94, 115 and 127, which are kept. Decision 29 drops only real footnotes. T2a noted this but did not raise it.
  3. The heading of hazing-12 is cut at "U" (known since T2a, left under decision 13). The corrections file only changes text, not the heading field.
  4. The "Note:" after the last fraternity section (page 141) says the rules took effect at UP Visayas on December 20, 1995. It sits under a footnote rule line in small print, but nothing in the text points to it. Is it a footnote (as now) or a note after the last section, like the hazing NOTA BENE (a 166th chunk)? The look-alike "Note:" at the end of org-guidelines (page 122, no rule line) is kept as text.
  5. Footnote marks stay in the text after their footnote is removed: "[*—]" in conduct-2, "**" and "***" in conduct-4, "Sanctions*", "honors.**", "(STFAP)*" and "*—" in conduct-25. The rules do not say whether marks go. The Academic Information chunker drops its raised marks, but the policy chunkers keep theirs. The T2c session saw "Sanctions*" too.
  6. The grading scale on page 32 is printed in two columns, and the chunk reads it across the rows: "1 - Excellent 2.5 - Satisfactory 1.25 - Excellent 2.75 ...". Each grade still sits next to its word. Not sure this needs a fix.
  7. hazing-14's italic heading on the page runs to a second dash: "Continuing Applicability of SDT Rules - All other provision of the SDT Rules -". The heading field stops at the first dash. Not sure which is the heading.
- Known and left as they are (listed so nothing is missed): the general paragraphs at the end of Permanent Disqualification (academic-25), the Scholastic Delinquency chunk that is only its heading and one sentence (academic-21), the library chunk that ends in four headings over pictures (support-7, so the library email addresses are in no chunk), the approval line at the start of ash-preamble, the run-on address list at the end of privacy, the misprint "2.25 - Very Good" on page 32, and the footnote list, which records where a footnote sits on the page, not the section it is about (finding 1 of the plan).
- What this check cannot see: step 2 compares only the first and last eight words of a chunk, so a problem in the middle of a chunk is caught only on a hard page in step 3. Eight words are not enough to get past a long title: the first eight words of soa-policies are all title, so step 2 missed its approval line and step 3 found it. Pages that no helper called hard were read in step 1 but not checked against the chunk text. The word count of T2d covers them for missing text, though it used the same PDF library.
- Differs from the plan:
  - The pages were read by five helpers at the same time, not by one session from start to end, because 152 page pictures do not fit in one session. Each got the same written rules. The same goes for step 3.
  - `second_opinion/differences.csv` has two columns more than the plan names: `step` and `kind`, so the counts above can be checked.
  - The step 3 helpers also found things on easy pages and in fields the plan does not name (heading fields, the footnote list). They are in the findings, marked by kind.
- Differs from the proposal: nothing new. If Ezra fixes the SOA approval line or the page 141 note, it touches row 1 (footnotes) and row 24 (no text dropped) of `docs/PROPOSAL-CHANGES.md`.
- Fixes made after the check (Ezra's choices, Nov 24, in this session). The plan had the main session make the fixes. Ezra asked for them here.
  1. Web links: 11 rows in `data/chunk_corrections.csv`, one per link (academic-5, and ten in privacy). Each row takes out the spaces that the line breaks put inside the link. These are the first rows of the file. Each row's `why` names the page.
  2. The SOA approval line is back in soa-policies. The rule in `policy_documents.py`: the line right after a title is never a footnote, whatever its size. This changed no other document. `footnotes.csv` now has 16 footnotes, not 17.
  3. Footnote marks ("*", "**", "***", "*—", "[*—]") are dropped from the text in `policy_sections.py`, `policy_fraternity.py` and `policy_documents.py`, the three chunkers whose documents have them. In `policy_sections.py` the heading is read before the marks are dropped, because the "*" after "Sanctions" is what ends conduct-25's heading. Without that order its heading would become "Sanctions a". The marks were in conduct-2, conduct-4, conduct-25, org-guidelines and fraternity-IV-7.
  - Kept as they are, by Ezra's choice: the page 141 note stays out as a footnote. The grading scale read across its two columns is a limitation, because each printed line is read across the whole width of the page.
- Checked after the fixes: `build_chunks.py` writes 165 chunks with the same ids in the same order. Compared with the chunk file before the fixes, only these chunks changed, and only in the ways above: academic-5, conduct-2, conduct-4, conduct-25, org-guidelines, soa-policies, fraternity-IV-7 and privacy. No heading changed. `search.py`: every piece is at most 512 tokens and the pieces join back into their text, 224 pieces as before. Black passes on the 8 files in `src/chunkers/` and `build_chunks.py`.
- The baseline moved. `baseline.py` was run again so that `baseline.csv` fits the new chunk file. No question or setting changed. Only the text changes above did. Ranks of conduct-2 and conduct-25, before the fixes then after:

  | Question | conduct-2 | conduct-25 |
  |---|---|---|
  | T1 knife | 8 / 8 | 6 / 4 |
  | new gambling | 2 / 3 | 8 / 7 |
  | new knife | 2 / 2 | 8 / 9 |
  | new drinking beer in the dorm | 2 / 2 | 30 / 12 |
  | tried earlier shabu | 22 / 23 | 39 / 28 |

  The other seven questions kept their ranks. My guess, not measured: conduct-25 is cut into 4 pieces by token count, and dropping its marks moved the cuts, so all 4 piece vectors changed. The privacy pieces changed the same way. The big move for the beer question shows that the rank of a long section can shift a lot from a small change in its text.
- Differs from the plan (fixes): the plan said this task changes nothing. Ezra decided the fixes here. The plan and the footnote count of 17 in it (task T2d, decision 12) are for the main session to update.
- Differs from the proposal (fixes): row 1 (footnotes) now counts 16 removed footnotes, not 17, and the paper can say that footnote marks are dropped too. Suggested: change the paper.
- Later the same day (Ezra's choice): the heading of hazing-12 is fixed through the corrections file. The file had no way to change a heading, so it got a `field` column, `text` or `heading`. The 11 link rows say `text`, and the new row says `heading`. `build_chunks.py` stops with an error if the field is anything else. Now hazing-12's heading is "Liability of faculty adviser, faculty members and other U.P official or employee", as printed. A rebuild changed only this heading. `baseline.csv` stayed the same, because headings are not embedded (decision 23). A test row with a wrong field and one whose find text was missing both stopped the build. The file was then put back.

## T3. Reference graph (2026-11-24, Ezra's hand check of the edges still to come)
- Built, all in `rag/src/`:
  - `references/explicit.py`: references by number or position. One pattern for "Section N" in all its forms ("Section 2 (a)", "Sec. 20", "Sections 3 and 4", "Section 2, (g)", "Rule IV, Section 4"), one for "the preceding section" and "the preceding rule", and one for "page N".
  - `references/implicit.py`: the three agreed pointing phrases, "the rules on X", "subject to X" and "as provided in X". The topic X is matched to every non-empty heading with `fuzz.ratio` on lowercased text, and the best heading is kept.
  - `build_graph.py`: runs both, writes the outputs below, and has `load_graph()`, which reads `outputs/references/edges.csv` and gives back the two dicts, outgoing and incoming (id to a set of ids). T4 imports it. The threshold is `THRESHOLD = 90` at the top.
- How a section number is resolved:
  - In the conduct rules, the Anti-Sexual Harassment Code and the hazing rules, "Section N" goes to `document-N`. In the fraternity rules it goes to Section N of the same chapter, or of the chapter named in front of it ("Rule IV, Section 4" gives `fraternity-IV-4`). These are two separate functions.
  - In every other document a section number gives no edge, because those documents have no printed section numbers. This is how the Privacy Notice's "Section 13" and "Sec. 16" (of the Data Privacy Act) and the library's "Section 188" are kept out.
  - A reference followed by "of" and a name other than "this" or "these" names another document, and gives no edge. This keeps out "Section 9 of RA 9500", "Sec. 11 (f) of the DPA", "Sec. 7 of the UP Charter", "page 6 of the minutes of the 946th BOR meeting" and "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities" (the cross-document reference that decision 31 leaves out). "Section 3 of these rules" and "Rule I, Section 1, (I) of these rules" stay in.
  - "The preceding section" and "the preceding rule" go to the chunk right before, if it is in the same document. The plan says "same part" for the rule. Same document is stricter and gives the same edge (Dismissal to Probation).
  - "page N" goes to the chunk that starts on that printed page, only when exactly one does. "page 126" gives soa-policies to soa-requirements.
  - A sentence with two targets gives two edges ("Sections 3 and 4 hereof" in hazing-5).
- Where the topic X ends: at the first punctuation mark or bracket, or before the first "and", "or", "who", "which" or "that". A leading "the" is dropped. So "in accordance with the rules on Dismissal and again fails so that..." gives the topic "Dismissal". I also tried matching every run of leading words and keeping the best. I dropped it, because it gave "subject to review by the Chancellor" a score of 100 against ash-31 "Review", a wrong link that no threshold could stop.
- Outputs in `rag/outputs/references/` (moved there at Ezra's request, like `outputs/gold/` and `outputs/second_opinion/`):
  - `implicit_candidates.csv`: all 38 hits of the three phrases (3 "the rules on", 32 "subject to", 3 "as provided in"), with the topic, the best heading and the score, sorted by score.
  - `edges.csv`: one row per link (source, target, type), not one per mention. Columns: source, target, type, matched (the first mention), mentions (how many times the link is made) and context (about 100 characters on each side). conduct-25 refers to Section 2 thirteen times, which is one edge with 13 mentions.
  - `unlinked_references.csv`: the 9 hits that got no edge, with the reason.
  - `section_degrees.csv`: the outgoing and incoming count of every chunk (distinct linked sections).
- The threshold (open decision 6): Ezra picked 90 from `outputs/references/implicit_candidates.csv` on Nov 24. Only two hits score 100, and both are real links: academic-12 "the rules on academic load" to academic-3 (ACADEMIC LOAD) and academic-25 "the rules on Dismissal" to academic-24 (Dismissal). The next best is 74.4 (conduct-5 "subject to the jurisdiction of the Student Disciplinary Tribunal" to conduct-4) and 74.3 ("subject to cross-examination" to CROSS-REGISTRATION, a spelling match only). So any value from 75 to 100 gives the same edges. The paper can say this, so the number does not look tuned.
- The Nota Bene (Ezra's choice, Nov 24): `hazing-nota-bene` sums up RA 11053 and cites that law's sections as "(Sec. 4)", "(Sec. 14)" with no law named next to them. The patterns link them to the hazing rules: 7 wrong edges, to hazing-2, 4, 5, 6, 7, 8 and 14. Ezra decided to keep them with no special case and mark them wrong in his check, so precision shows the error.
- The graph: 28 edges, 26 explicit and 2 implicit, from 16 sections to 22 sections. Without the 7 Nota Bene edges: 21 edges from 15 sections to 17.
  - Explicit: conduct-25 to conduct-2, conduct-20 and conduct-18. conduct-26 to conduct-3 and conduct-2. ash-2 to ash-1, ash-7 to ash-5, ash-11 to ash-16. soa-policies to soa-requirements (page 126). fraternity-I-2 to fraternity-I-1 (the preceding section), fraternity-II-1 to fraternity-IV-4, fraternity-VI-5 to fraternity-I-1. hazing-5 and hazing-10 to hazing-3 and hazing-4, hazing-12 to hazing-8 and hazing-9. academic-24 to academic-23 (the preceding rule). Plus the 7 from the Nota Bene.
  - Implicit: academic-12 to academic-3, academic-25 to academic-24.
  - Most referenced: hazing-4 (3 incoming, one of them from the Nota Bene), then conduct-2, fraternity-I-1, hazing-3 and hazing-8 (2 each). Most outgoing: hazing-nota-bene (7), conduct-25 (3), conduct-26 (2).
- Checked (the "Done when" list), run from `rag/` with `python src/build_graph.py`:
  - The edge conduct-25 to conduct-2 exists.
  - No edge points to an outside law, except the 7 Nota Bene edges, which Ezra decided to keep and mark wrong. All 9 hits with no edge are outside laws, outside documents, or numbers in documents with no numbered sections.
  - The precision step was tried on a scratch file with 20 rows marked by hand (one "no"). It printed 19 of 20 correct and listed the 6 rows not yet checked. `load_graph()` was tried on the same scratch copy and gives conduct-25 to {conduct-2, conduct-18, conduct-20} and conduct-2 from {conduct-25, conduct-26}.
  - Black passes on the three new files. Black is still not in `rag/.venv`, so I ran it from a throwaway venv, as in T2d.
- Not done yet:
  - Ezra's hand check. `data/edges_checked.csv` is made: the 28 edges with an empty `correct` column. Fill in yes or no. The script never writes that file. It matches rows on source, target and matched, so a new run of the graph keeps the check as long as those three stay the same.
  - Recall. `data/gold_references.csv` does not exist yet, so there is no recall step in the code. It is written when that file exists and its columns are known.
- Known misses, for the error analysis: conduct-3 "the rules on circularization" points to conduct-28, which has no heading, so it scores 54.5 against CROSS-REGISTRATION (finding 4 of the plan). The org-guidelines reference to fraternity-VI-5 (decision 31). The 9 sections that refer to a whole document (decision 31). ash-22 depends on ash-7 with no number or phrase (finding 6). Term mentions are not looked for (decision 15).
- Things the main session should know:
  - Only 2 implicit edges. The form-reference fallback is triggered by "fewer than 5 correct implicit edges after the T3 hand check", so it will fire, even if both are marked correct. That is open decision 7, for Nov 25.
  - The implicit group of questions can only use these 2 links if the questions are to test the graph (open decision 4).
  - The chunk file changed while this task ran: another session rebuilt `outputs/chunks.json` at about 04:03 with the T2e fixes (footnote marks dropped, the web links mended, the SOA approval line kept). I ran everything again on the new file. The candidates and the edges did not change.
  - For the introduction example: conduct-2 has two incoming edges, from conduct-25 and conduct-26. So for the beer in the dorm question, where conduct-2 is in the top 5, conduct-25 can be added by the reference search. Whether it wins one of the 3 slots is for T4.
- Differs from the plan:
  - The graph files are in `outputs/references/`, not straight in `outputs/` as the plan says (Ezra, Nov 24).
  - `edges.csv` has two columns more than the plan names, `mentions` and `context`, so the check can be done without the PDF. Edges are one per link, not one per mention.
  - Two new output files, `unlinked_references.csv` and `section_degrees.csv`. The second is the descriptive statistics the plan asks to save.
  - `THRESHOLD` starts as `None` in the code. With no value the script writes only the candidates and stops, so the threshold is never picked in code.
  - "The preceding rule" is resolved in the same document, not the same part (above). Same edge.
- Differs from the proposal (each needs a choice: change the paper, or change the code):
  1. Section 2.4 says references to outside laws are skipped, but not how. Here a reference is skipped when "of" and another name follow it, or when its document has no section numbers. Suggested: change the paper, one sentence.
  2. Section 2.4 says the topic X is fuzzy-matched, but not where X ends. Here it ends at punctuation or before "and", "or", "who", "which" or "that". Suggested: change the paper, one sentence.
  3. Section 2.4 says a link is accepted above a set threshold. The value is 90, picked after seeing the candidates, and any value from 75 to 100 gives the same edges. Suggested: change the paper, one sentence with both facts.
  4. Section 3 says precision is correct edges over extracted edges. An edge here is one link, however many times the text makes it. Suggested: change the paper, a few words.
  5. The page reference, the whole-document references and the cross-document reference are rows 25 and 26 already. The fraternity chapter rule is row 4 of T2a. Nothing new there.

## T4. Three retrieval conditions (2026-11-24)
- Built: `rag/src/retrieve.py`. `K = 5` and `M = 3` are at the top. The three conditions are three functions named as in Section 2.5 of the proposal. Each takes the full ranking of a question, which is every section id from `rank_sections` in `search.py`, best first.
  - `baseline`: the first k sections.
  - `quantity_control`: the first k+m sections.
  - `reference_aware`: the first k sections. Then it collects every section that one of those k refers to or is referred to by, from `load_graph()` in `build_graph.py`. Then it walks down the ranking and takes the first m of those that are not already in the k. Walking down the ranking is how the linked sections are ranked by the same similarity score. If fewer than m are found, it walks down the ranking again and takes the next sections that are not in the result yet (decision 32). It gives back the sections and how many came from links.
  - Run by itself, it builds the index, runs the three conditions on each question, writes `outputs/retrieval.csv` and prints its checks. Columns: question, baseline, reference_aware, quantity_control (the ids in order, separated by spaces), from_links and from_fill (how many of the m slots came from links and how many from the fill).
- The graph is the one the program found, with the 7 wrong Nota Bene edges in it (T3). For the earlier shabu question, hazing-7 is in the top 5, and the reference-aware search adds `hazing-nota-bene` through one of those wrong edges. So a wrong edge can take a slot.
- Checked, from `rag/` with `python src/retrieve.py`:
  - Reference-aware and quantity control return the same number of sections (8) for every question: True.
  - Reference-aware starts with the same 5 as the baseline: True.
  - No section comes twice in reference-aware: True. This check is not in the plan.
  - On the 12 questions all 3 slots came from links, so the fill never ran. They are all about conduct penalties: conduct-2 or conduct-25 is in every top 5, and those two link to each other and to conduct-26. To test the fill too, a throwaway script outside the repo used each of the 165 chunk headings as a question (the first 80 characters of the text where the heading is empty). Their top 5 had links for 0, 1, 2 and 3 slots (53, 48, 22 and 42 questions). All three checks held for all 165. For every question with fewer than 3 links, the filled slots were the next sections by rank that were not already in the result. Example: for "LEARNING DELIVERY MODES FOR AY 2024-2025" the top 5 has one link (soa-requirements to soa-policies, rank 8), so soa-policies is added, then academic-10 and org-guidelines (ranks 6 and 7) fill the other two slots.
  - Black passes on `retrieve.py` (run from a throwaway venv again, since Black is not in `rag/.venv`).
- Worked example, traced by hand from the full ranking and from `outputs/references/edges.csv`, not from the function. Question: "me and my friends were drinking beer in the university dorm, is that okay?"
  1. The top 5 (the baseline): fraternity-preamble (score 0.606), conduct-2 (0.579), fraternity-I-1 (0.562), academic-3 (0.556), fraternity-I-3 (0.548).
  2. Their links in edges.csv. fraternity-preamble and fraternity-I-3 have none. conduct-2 is referred to by conduct-25 (Sanctions, rank 12) and conduct-26 (rank 11). fraternity-I-1 is referred to by fraternity-I-2 (rank 19, "the preceding section") and fraternity-VI-5 (rank 62). academic-3 is referred to by academic-12 (rank 22, "the rules on academic load"). None of the five refers to another section.
  3. Five linked sections, by rank: conduct-26 (11), conduct-25 (12), fraternity-I-2 (19), academic-12 (22), fraternity-VI-5 (62). The 3 slots go to the first three: conduct-26, conduct-25, fraternity-I-2. No slot is left for the fill.
  4. Quantity control takes ranks 1 to 8: the same 5, then hazing-7, fraternity-I-preamble and hazing-9.
  5. The script gives the same 8 sections in the same order for both. So for this question the reference-aware search has both conduct-2 and conduct-25, and the top 8 has only conduct-2. conduct-25 gets in because it refers to conduct-2, which is the example in the introduction of the proposal.
- Differs from the plan:
  - There are no test questions yet (T5). The script runs on the 12 baseline questions, which it imports from `baseline.py`. T6 will run the same functions on `data/questions.csv`.
  - `baseline.py` keeps its own `K = 5` for its printout. The three conditions use the `K` and `M` in `retrieve.py`. I did not change `baseline.py`, because the plan does not ask for it and `retrieve.py` already imports its questions from there (the other way round would be a circular import).
  - The plan names no output file. It is `outputs/retrieval.csv`.
  - Open decision 1 says the final k is picked from the baseline only, before anyone looks at condition (b). The "Done when" check of this task needs a run of condition (b), so the run printed what it adds for the 12 baseline questions, and the worked example shows one of them in full. I did not count how many needed sections each condition finds. Ezra, Nov 24: open decision 1 stays open, and k stays 5 for now.
- Differs from the proposal: nothing new. The fill is row 27 of `docs/PROPOSAL-CHANGES.md`. The rest follows Section 2.5: the k come first, the linked sections are ranked by the same score, the top m are added after the k, and sections already retrieved are left out.

## T3b. "The preceding" is implicit, and a section number can point into another document (2026-11-28)
- Built, in `rag/src/references/explicit.py` only:
  - A link found by "the preceding section" or "the preceding rule" now gets the type implicit. It is found the same way as before.
  - A section number followed by "of" and a name is looked up in a short table of the names the handbook uses for its four documents with numbered sections: "Rules and Regulations on Student Conduct and Discipline" and "SDT Rules" (conduct), "Anti-Sexual Harassment Code" (ash), "Revised Rules and Regulations Governing Fraternities, Sororities and Other Student Organizations" (fraternity), and "Rules and Regulations Implementing Republic Act No. 8049" (hazing). A leading "the" is skipped. If the name is in the table, the number is resolved in that document, with the same two functions as before (a fraternity number goes to the chapter named in front of it). If it is not, the hit is dropped as "names another document", as before. With no "of", or with "of this" or "of these", the number stays in the document of the section it is in.
  - Only one hit in the handbook names one of the four: "Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities, Sororities and Other Student Organizations" in org-guidelines. It now gives the link org-guidelines to fraternity-VI-5, type explicit.
- `build_graph.py` needed no change.
- `data/edges_checked.csv`: the new link is a new row, with an empty `correct`, in the same place it has in `edges.csv` (after ash-11 to ash-16). The two "preceding" rows have `implicit` in their `type` column now, so the file agrees with the graph. Nothing else in the file changed: every answer, every matched text, the row order and the line endings are as Ezra left them (checked with `diff`). The script matches rows on source, target and matched text, not on type, so this changes no result.
- `prompts/reference_definition.md` has one line at the top: the two models of the sweep saw the text below as it is, and since Nov 28 a position such as "the preceding section" counts as implicit (decision 40).
- Checked (the "Done when" list), from `rag/`, against copies of the outputs saved before the change:
  - `python src/build_graph.py`: 29 links, 25 explicit and 4 implicit. The 28 old links are all there, in the same order. academic-24 to academic-23 and fraternity-I-2 to fraternity-I-1 changed in `type` only, and no other old link changed in any column. The one new link is org-guidelines to fraternity-VI-5.
  - `outputs/references/unlinked_references.csv` has 8 rows: support-7 (RA 8293), special-power (the minutes of a BOR meeting), and six in privacy (RA 9500, the DPA, the UP Charter, and two numbers in a document with no numbered sections). None names a document of the handbook.
  - The precision printout: explicit 17 of 24 checked (70.8%), 1 not checked; implicit 4 of 4 (100.0%), 0 not checked; all 21 of 28 (75.0%), 1 not checked. The one not checked is org-guidelines to fraternity-VI-5.
  - `implicit_candidates.csv` is the same byte for byte. `section_degrees.csv` changed in two rows only: org-guidelines now has 1 outgoing link and fraternity-VI-5 1 incoming.
  - `python src/retrieve.py` wrote `outputs/retrieval.csv` again. None of the 12 rows changed, byte for byte. The new link could only matter when org-guidelines or fraternity-VI-5 is in a top 5, and org-guidelines is in none of them. fraternity-VI-5 was already added for the earlier shabu question, through its link to fraternity-I-1. The type of a link plays no part in the search, so the two relabelled links change nothing there either. The three checks of `retrieve.py` still hold.
  - Black passes on `explicit.py` and `build_graph.py` (from a throwaway venv, as before). No comments or docstrings.
- Ezra still has to mark the new link yes or no in `data/edges_checked.csv` (or on the hand check page). My reading of the page text: the guidelines say that extra requirements for recognition, like recent pictures, follow from Rule VI, Section 5 of the fraternity rules, so it looks correct. If Ezra marks it yes, precision becomes 22 of 29 (75.9%), explicit 18 of 25 (72.0%).
- Differs from the plan:
  - `explicit.py` now also gives implicit links (the two found by "the preceding"). The file name says less than it did. T8 moves the patterns anyway, so I left the names alone.
  - The plan says only to add a row to `data/edges_checked.csv`. I also changed the `type` of the two "preceding" rows there, so the hand check file does not say explicit where the graph says implicit. No answer changed.
  - The table of names has "SDT Rules" and the Anti-Sexual Harassment Code because the plan lists them, though no section number in the handbook is followed by either name today.
- Differs from the proposal: nothing new. "The preceding section" as implicit is row 36 of `docs/PROPOSAL-CHANGES.md`, and following a number into another document is row 38. Both are already there.

## Tool task. The real handbook pages with the chunks and references drawn on them (2026-11-29)
- Not part of the study. Nothing in the repo changed except this entry.
- Built: the artifact "Handbook Pages", https://claude.ai/artifact/PDqedj88x9Nje7kgKWCPXy, private. The check page "Handbook Hand Check" and its store were not touched.
- From now on, answers are changed on the new page. Its store started as an exact copy of the check page's store, and the old store is no longer kept up to date. When the main session reads Ezra's answers, it reads them from the new page.
- What the page shows: printed pages 16 to 167 as pictures, one under the other, loaded as the reader scrolls. Each chunk has a thin box with its id above the box. A chunk that runs over several pages has one box per page, and the later ones say "cont.". Each answer key quote is shaded in the colour of its label: blue explicit, orange implicit, green term, grey not a reference. The label is Ezra's where he gave one, and the models' label for the records outside his check. The words of each of the 29 program links are underlined in maroon, so what the program found can be told apart from what the answer key has. Six buttons at the top hide or show each kind of mark. A box at the top jumps to a printed page or a chunk id.
- A tap on a marked phrase opens a panel with the label, the quote, where it points, a button that goes to the target chunk and makes its box flash, what the two models said, and the answer buttons of the check page. A record has the label (with the hints of decision 44), whether the target is right, the right target and a note. A link has yes or no and a note. Where marks overlap, the panel lists all of them. A target that is a whole document or unknown says so instead of the button. A tap on a box opens a panel with the chunk's program links out and in and its answer key references out and in, each one a button that goes to the mark. For the 30 chunks to read, the panel also has "Nothing missed" and "Found a missed reference" with a note.
- The arrow: when the selected phrase and the box of its target are both on screen, a dashed arrow is drawn from one to the other in the label's colour. Otherwise the "Go to" button does the job.
- Laptop: the pages in the middle and the panel at the right. Phone: the pages fill the width and the panel slides up from the bottom.
- How the positions were found (a script in the session's scratch folder, `viewer/build_pages.py`, not in the repo). It reads every word on the pages with PyMuPDF, with its rectangle, and leaves out the footer. It makes one long string of the letters and digits of all the words, so that spaces, line breaks, hyphens at a line end and punctuation do not matter. Each chunk's text is matched to this string the same way: its first characters give where it starts and its last characters where it ends. A box runs from the first line to the last line of the chunk on each page, across the text column. A numbered section's box also takes in its "SECTION N." label. Each quote is looked for inside its source chunk only, and each link's words inside its source chunk only. A link's words must not run into a digit, so "Section 2" does not match "Section 20". Every mention of a link is marked, also later ones written in a shorter form ("Section 2 (e)" for the link first found as "Section 2 (a)").
- Pictures: 2 times the PDF size (842 by 1224 pixels), JPEG, 21 MB for the 152 pages.
- Checked:
  - Every chunk has a box, every box starts on the chunk's printed page, the boxes go down the pages in handbook order, and every page from 16 to 167 has at least one box.
  - All 154 answer key quotes were found whole on the pages, so no quote needed its first and last words, and none is missing. The plan said 151, 2 and 1 for the test of Nov 28. That test searched the plain text, and this one ignores spaces and punctuation, which also finds row 49 and the quotes that cross a line break.
  - All 29 link phrases were found. 28 have every mention marked (conduct-25 to conduct-2: 13 of 13). One link has fewer: hazing-10 to hazing-4 is named 3 times and 1 is marked, because the other mentions are written differently ("Section 4 (b) hereof").
  - Headless Firefox on a test copy of the page with a stand-in store, at 1400 and 400 pixels wide: the boxes and tags, the shading and underlines, the panel of a link (with "Yes" from the stand-in store shown as saved), the panel of a record, the panel of a chunk, and the arrow from academic-24 "the preceding rule" to academic-23.
  - The store of the new page has 111 records, 29 links and 30 chunks. Read back, every document is the same as in the old store, field for field: records 21 explicit, 28 implicit, 55 term, 7 not a reference; links 22 yes, 7 no; chunks 30 "nothing missed".
- Not checked:
  - The page on the live site in Claude, on a real phone or laptop. The screenshots came from a copy on my machine.
  - That an answer changed on the live page is still there after a reload. The code that saves is the one of the check page, but I could not tap the live page. Please change one answer, reload, and change it back.
  - The page in dark mode. The pages stay white paper, and the bar and panel turn dark.
- Things to know:
  - A box covers everything between the first and last line of its chunk, so the title of a document, a chapter title, a footnote or a picture that sits inside that span is inside the box too. Example: the decision tree on page 35 is inside the box of academic-21, because the chunk's heading is above it and its sentence is below it on page 36.
  - The answer buttons are on the 111 records of Ezra's check only, as on the check page. The other 43 are marked and can be tapped, but not answered.
  - The plan says the 43 records outside the check are all term. They are 42 term and 1 "not a reference" by the models' label.
  - The page has no picture on its card in the gallery. One can be set from the Share menu.
- Differs from the plan: the store copy and the tags above the boxes are as asked. The only extra is the button row that hides or shows each kind of mark.
- Differs from the proposal: nothing. The page is a tool for checking and is not part of the method.

## T2f. A second opinion on the labels: the evaluator only, with the new definition (2026-11-29)
- Built:
  - `rag/prompts/reference_definition_nov28.md`. A copy of `reference_definition.md` with the three labels in the wording of decision 44 and the rule of decision 42. Ezra OK'd the wording on Nov 29. The old file is not changed.
  - `rag/src/gold_second_opinion.py`. It reads the 154 records of `outputs/gold/gold_review.csv` and sends each one to `claude-opus-5-5`, with the new definition and `evaluator_instructions.md` as the system prompt. The call and the message come from `gold_sweep.py` (`ask`, `evaluator_message`, `section_block`, the same answer form and the same high effort). Run with row numbers after it, it sends only those rows. That is how the trial ran.
  - `rag/outputs/gold/second_opinion.csv`: row, source, target, is_reference, label, target_right, reason, ezra_label, ezra_target, checked, labels_agree. `label` is `none` when the model says it is not a reference, so it can be compared with Ezra's `none`.
- What changed in the definition:
  - The three labels: explicit gives the number of the target, implicit has no number but a word for a text (the list of decision 44, and its three kinds: a heading, a position, a whole document), and term has neither and only uses a concept another section is about. Then "Anything else is not a reference" and the "In short" line of decision 44.
  - Added to "What is never a reference": a heading or an opening sentence that introduces the parts that come after it, even when the handbook prints each part as a section of its own (decision 42). In general words only. The academic-21 sentence is not quoted, because the model judges those four records (Ezra, Nov 29).
  - One example changed its answer: Example 13, "the preceding section" in fraternity-I-2, from explicit to implicit.
  - Five examples kept their answer but got a new reason, because the old reason leaned on "pointing words", which the new wording no longer defines: Example 3 (ash-17, term), 4 (conduct-3, implicit), 7 (academic-25, implicit), 9 (academic-5, term) and 10 (hazing-11, implicit). The heading "Pointing words alone are not enough" became "Words like "subject to" are not enough", with the same rule under it.
  - The note at the top of the old file is left out, because every word in a prompt file is prompt text.
- Checked before any paid call: a run with a fake API client on all 154 records. It made 154 calls, all to the evaluator model. No message held the reader's label, the first evaluator's answer or Ezra's answer, and the old note was not in the system prompt. The CSV and the table came out right, and with random answers the table showed disagreements, so the comparison works.
- Trial, 5 records picked as hard cases (rows 8, 13, 46, 98, 147): 5 of 5 agree with Ezra. About $0.07.
- Full run, all 154 records: every record has an answer, none was refused.
- Agreement on the 111 records Ezra checked, his label (rows) against the model's (columns):

  | Ezra \ model | explicit | implicit | term | not a reference | All |
  |---|---|---|---|---|---|
  | explicit | 21 | 0 | 0 | 0 | 21 |
  | implicit | 0 | 28 | 0 | 0 | 28 |
  | term | 0 | 0 | 55 | 0 | 55 |
  | not a reference | 0 | 0 | 0 | 7 | 7 |
  | All | 21 | 28 | 55 | 7 | 111 |

  - The labels agree on 111 of 111.
  - 11 of the 111 are the same link as one of the examples in the definition (rows 18, 29, 43, 68, 101, 103, 108, 109, 131, 132, 141). Without them: 100 of 100.
  - Ezra had changed the label of the first two models on 14 records. The new pass agrees with Ezra on all 14.
- Disagreements on the label: none among Ezra's 111. Two among the 43 records Ezra did not check, where the label is still the one the first models gave:
  - Row 11, academic-20 to academic-3, "the normal academic load prescribed in the curriculum". First models: term. Now: not a reference. Its reason: the load is set by the curriculum, and academic-3 is about the maximum load, so it is an ordinary use of "academic load".
  - Row 129, hazing-4 to hazing-6, the three-day limit. First models: term. Now: not a reference. Its reason: the sentence states the limit itself and does not depend on hazing-6.
- Disagreements on the target, among Ezra's 111:
  - Row 3, academic-7 to academic-5, "on the same basis as new transfer students". The model says academic-5 is right, because it defines transferees. Ezra moved the target to academic-6 (Admission).
  - Row 125, fraternity-VII-3 to fraternity-I-1, "as defined in these rules". The model says the target is the whole fraternity rules, because misconduct is defined across several Rules. Ezra first gave the whole document, then set fraternity-I-1 on Nov 28 to match row 58 ("as defined by this Code").
  - Rows 46 and 111 have no target in the record (`unknown`). The model answered "right" and its reason says the target is unknown, so here "right" means "unknown is right". Ezra gave the whole conduct rules and the whole fraternity rules. These two are not counted either way.
  - Row 42, conduct-23 to conduct-18: the model says the target is wrong, and Ezra also moved it, to the whole conduct rules. They agree.
- Tokens and cost (Opus 5.5 at $4 in, $5 cache write, $0.20 cache read, $20 out per million):
  - Trial: 4,407 input, 4,226 cache write, 16,904 cache read, 1,288 output. About $0.07.
  - Full run: 262,900 input, 0 cache write (the trial's cache was still there), 650,804 cache read, 34,500 output. About $1.87.
  - In all about $1.94.
- What to keep in mind when the number goes in the paper: the new wording was written on Nov 28 while Ezra's answers on these same records were being looked at (decision 44 came out of that), and 11 of the records are examples in the prompt. So the 111 of 111 shows that the written definition gives Ezra's labels when a model follows it. It is not an independent check of the labels. The model is also the same one that judged the first time.
- Differs from the plan:
  - The three records with target `unknown` (rows 46, 111, 127) could not use `evaluator_message`, which needs a section or a document. They are sent with "Target: unknown. No section or document was named." in place of the target.
  - The 5 records that failed a check in the first run (row 83, and rows 104 to 107) are sent too, because the plan asks for an answer on all 154. They were never sent to the evaluator before.
  - The reasons of five examples and one heading in the definition were reworded (above). The plan only asks to change the answers.
  - `second_opinion.csv` has one column more than the plan names, `checked`, so the 43 records whose label is still the models' can be told apart.
  - The table counts "not a reference" as a fourth label.
- Differs from the proposal: the proposal has no answer key made by a model (row 10 of `docs/PROPOSAL-CHANGES.md`, and decision 43 says how the paper describes it). This second pass is one more use of the Claude API on the answer key. Suggested: change the paper, one sentence in the part that describes the answer key, with the agreement and the caution above.
- Ezra's answers on the two records the new pass questioned (Nov 29, after the run): row 11 (academic-20 to academic-3, "the normal academic load prescribed in the curriculum") is not a reference, as the new pass said. Row 129 (hazing-4 to hazing-6, the three-day limit) stays term. T2f does not write to `data/`, so the main session still has to put row 11 into `data/gold_references.csv` (label `none`, no target, checked `yes`). Then Ezra has checked 113 of the 154 records. The paper should say that these two were checked only because the second pass questioned them, so they are not part of the random sample. The sample stays at 47.

## T5. Test questions (2026-11-29, Ezra's check of the candidates still to come)
- Done: the look-up, `rag/prompts/question_instructions.md`, `rag/src/draft_questions.py`, a run with a fake API client, the trial of 3 calls, Ezra's OK on the style rules and the model (Opus 5.5), the full run, and the check page "Question Check" (https://claude.ai/artifact/B2tWA5ABMrmT1MseBPoY4o). The full run and the page are at the end of this entry.
- What this session saw of the graph: I read this file first, as the prompt says, and earlier entries list the links the program found. That knowledge played no part in the drafting. Every link of the answer key gets one call, in a fixed order, and the no-link and single-hop sections are drawn by a fixed seed. I did not open `outputs/references/`, `outputs/retrieval.csv` or `outputs/baseline.csv`, and no search was run.

### How students word their questions (the look-up)
- The searches were general (no name, no project). Six sources were opened. Where the web page gave only the raw bytes of a PDF, I took the text out with PyMuPDF and read that.
  1. Kucia and Gawlik, "Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation", CIKM 2026 (arXiv 2609.14579). Read in full. A faculty chatbot at a Polish university. 322 questions that 89 students wrote in a survey ("queries they recently needed answered regarding their studies"), against 1,851 questions written by Google's Gemini Notebook from the faculty pages. The students' questions are 6.8 words on average (median 6), the model's 15.7 (median 15). Students' examples: "Session end date?", "Timetable?". The model's: "What administrative conditions must a student meet to register for the next semester?". The model wrote "full, well-structured sentences" and spread its questions over all pages, while students asked mostly about a few administrative things (the top topic, class schedules, is 27.0% of their questions). 49% of the students' questions could not be answered from any one page. The authors say survey fatigue may have made the questions shorter than real chat.
  2. White, Richardson and Yih, "Questions vs. Queries in Informational Search Tasks", WWW 2015 Companion, pages 135 to 136. Read in full (two pages). US web search logs, 2011 to 2013. 3.18% of queries are written as a question. Questions average 7.39 words, keyword queries with the same kind of intent 3.80. About 70% of the time a person wants an answer to a question, they type keywords and not a question.
  3. Neagu, Messer, Johnson and Nelson, "'How Do I …?': Procedural Questions Predominate Student-LLM Chatbot Conversations", arXiv 2602.18372, 2026. Read in part: the first two thirds, up to the start of the discussion, through a web reader. 6,113 student questions to chatbots in two university courses. "How do I" questions are the most common kind. The students' own messages are short, often lowercase and loose: "How do i run main.py", "whats in part g?", "im not sure can you just tell me", "can u do it", "help with d) :(". No length numbers are given.
  4. Serrano, Belegal, Cañas-Llamas, Petrasanta and Almodiel, "Ask Iska and IskOU: Analysis of UPOU's Chatbot for Information Support Services", International Journal on Open and Distance e-Learning 7(1), 2021. Read in part: the description of the chatbot, the results and the users' comments. The UP Open University chatbot takes questions "in both English or Filipino". 41 users answered a survey. They say it fails "when my questions became more specific about my situation" and when they "ask too many in a single message". The paper gives no count of questions per language.
  5. Nguyen and Quan, "URAG: Implementing a Unified Hybrid RAG for Precise Answers in University Admission Chatbots", arXiv 2501.16276, 2025. Read in full, through a web reader. 500 real questions from high school students at admission events of a Vietnamese university, 427 asking for a fact and 73 asking for reasoning. It gives no example question and says nothing about how they are worded, so nothing from it is used.
  6. van Elburg, van der Putten and Marx, "Can we Evaluate RAGs with Synthetic Data?", arXiv 2508.11758, 2025. Read in part: everything up to the reference list, through a web reader. Questions written by GPT-4o are "generally more specific and technical" than people's, which are "often more general or even vague" (one dataset is the other way round). The systems scored worse on people's questions.
  - Not read: a 2017 study of English and Filipino mixed in Facebook posts of students of a Mindanao state university (Indonesian Journal of Applied Linguistics). The site refused the download. I saw only a search engine's summary of it, so it is not used.
- What this means for decision 26:
  - First person, the way a student types in a chat: supported in part. The chatbot messages of source 3 are in the first person and loose, and the users of source 4 ask about their own case. Against it in part: many real questions have no first person and are only a phrase ("Timetable?", source 1), and most people type keywords to a search engine (source 2). Decision 26 stays as it is. For the paper: the test questions are fuller than many real ones.
  - Everyday words, not the handbook's: supported. A model writing from the text makes longer, more complete, more technical questions than people do (sources 1 and 6). That is the habit the prompt has to push against.
  - No section numbers or document names, and written before any search: no source speaks to these. Nothing goes against them.
  - Added to the prompt from the sources: keep it short (one sentence, usually under 15 words, against a student average of about 7); ask about your own case and not for the rule; say only what a student would know; loose writing is fine (lowercase, no apostrophe, "im", "whats", "u"), but no spelling mistakes on purpose. The style examples in the prompt are the students' messages from sources 1 and 3, which are about other things, so no question is copied from them.
  - For the paper, a limit: real students ask mostly about a few administrative topics (source 1), and here the single-hop sections are drawn at random from all parts. So the test set spreads over the handbook more evenly than real questions would.
  - Mixed English and Filipino: the UP Open University chatbot takes both languages (source 4), but no source I read says how often students mix them. So this is not shown. The questions stay in English, as the plan says.

### The prompt and the script
- `rag/prompts/question_instructions.md`: the four rules of decision 26 word for word, the style rules above, the test of decision 49 word for word where it fits, the three tasks, and the answer form. Every word in it is prompt text. After the trial I fixed one sentence: it said the 7-word questions of source 1 were typed to a chatbot, but they were written in a survey.
- `rag/src/draft_questions.py`. One model, `claude-opus-5-5` at high effort, through `ask` and `load_api_key` of `gold_sweep.py`. The system prompt is the instructions and then every section of the handbook (with `section_block` of `gold_sweep.py`), with one cache mark at the end. The model gets the whole handbook so it can apply the test of decision 49: is a part of the answer also stated in some section it was not given? The user message names the task and gives the section or sections.
  - Linked: one call per link of the answer key (checked, explicit or implicit, with a section as target): 18 explicit and 12 implicit. A link with more than one row (fraternity-I-2 to fraternity-I-1 is rows 108 and 109, hazing-10 to hazing-4 is rows 136 to 138) is one call, with all its quotes.
  - No link: sections drawn at random (seed 197). For each, the model looks for a partner in the handbook. The script then drops the pair if the answer key has any row between the two, in either direction and under any label. A row that points to a whole document counts as a row to every section of that document. It stops at 10 kept, or after 30 tries.
  - Single-hop: 45 sections drawn at random (seed 197), by each part's share of the 165 chunks: 34 from University Policies, 9 from Academic Information, 2 from Support Services.
  - The script drops a candidate when the model says no natural question fits, when the needed sections are not exactly the ones of the task, or when the question has a section or rule number or the name of a document of the policies part. Dropped ones go to `outputs/questions/dropped.csv` with the reason.
  - `order` is a shuffled position inside each group, from seed 197.
- Checked with a fake API client, no paid call: 85 calls (30 linked, 10 no-link, 45 single-hop), with the cached system prompt. A made-up answer with "section 4" in the question and one with no natural question were both dropped. The no-link check refuses conduct-25 with conduct-2 (a row in the answer key) and hazing-14 with conduct-7 (hazing-14 has a row to the whole conduct rules). The `order` numbers run 1 to n in every group. Black passes, and there are no comments.

### The trial (3 calls, one of each kind)
- Linked, conduct-25 to conduct-2: "i got caught copying off my seatmate during the midterm, how bad is the penalty". Answer: cheating in an exam is misconduct; the penalty is suspension of at least one year, and no graduation with honors.
- No link, seed fraternity-VII-2: no natural question. The model said the section only keeps summary powers in force, which other sections also say, and that its one useful partner is the section it already points to.
- Single-hop, academic-1: "can my undergrad classes be fully online this sem". Answer: no; undergraduate courses are 50% to 75% face to face, fully online is for graduate courses, and an exemption can be asked from the Chancellor.
- Tokens: 3,755 input, 96,524 cache write, 193,048 cache read, 2,120 output. About $0.58 (Opus 5.5 at $4 in, $5 cache write, $0.20 cache read, $20 out per million). Most of it is the one cache write of the handbook.
- Estimate for the full run: 30 linked, 45 single-hop and 10 to 30 no-link calls, so 85 to 105 calls. Each costs about $0.04 to $0.06 (a cache read of the handbook, plus the output), plus one new cache write of about $0.48. So about $4 to $6.50.

### Differs from the proposal
- Section 2.6 says only that a language model drafts the questions and the researcher checks them. New here: the model is given the whole handbook so it can check that no other section also states the answer, and the single-hop sections are drawn at random by each part's share of the chunks. Suggested: change the paper, one or two sentences in 2.6.
- Style rules added to decision 26 from the look-up: short, about your own case, only what a student would know, loose writing allowed. This fills row 47 of `docs/PROPOSAL-CHANGES.md`: sources 1 and 3 above were read and can be cited for the question style. Suggested: change the paper, with row 19.
- A new limit for the paper: real students ask mostly about a few administrative topics, and the test set spreads over the whole handbook (source 1). Suggested: change the paper, one sentence in the limits.

### For the paper: the sources behind the question style (Ezra, Nov 29)
- Ezra wants these sources cited in the paper as the reason the questions are written the way they are (row 47 of `docs/PROPOSAL-CHANGES.md`). The main session writes `paper/report/`; this session did not touch it. Each claim below was read in the source itself.
  - Kucia, F. J., Gawlik, B. M.: Beyond Benchmark Scores: How Synthetic and Authentic Query Distributions Diverge in RAG Evaluation. In: Proceedings of the 35th ACM International Conference on Information and Knowledge Management (CIKM '26), Rome (2026). https://doi.org/10.1145/3799682.3839970. Read in full. Use it for: questions a model writes from the documents are longer and more complete than students' own (15.7 against 6.8 words on average), and real students ask mostly about a few administrative topics.
  - Neagu, A., Messer, M., Johnson, P., Nelson, R.: "How Do I …?": Procedural Questions Predominate Student-LLM Chatbot Conversations. arXiv:2602.18372 (2026). Read in part (up to the start of the discussion). Use it for: students' messages to chatbots are short and informal, and "how do I" questions are the most common kind.
  - White, R. W., Richardson, M., Yih, W.: Questions vs. Queries in Informational Search Tasks. In: Proceedings of the 24th International Conference on World Wide Web Companion (WWW '15 Companion), pp. 135–136 (2015). https://doi.org/10.1145/2740908.2742769. Read in full. Use it only if needed: on web search, questions are 7.39 words on average and most people type keywords.
  - Serrano, J. V., Belegal, J. A. C., Cañas-Llamas, A. M. E. F., Petrasanta, L. P., Almodiel, M. C.: Ask Iska and IskOU: Analysis of UPOU's Chatbot for Information Support Services. International Journal on Open and Distance e-Learning 7(1), starts on p. 63 (2021). Read in part. The last page number was not checked. Use it only for: a UP chatbot that takes questions in English or Filipino. It gives no share of mixed-language questions.
- Suggested sentence, not agreed: "Questions written by a language model from the source text tend to be longer and more formal than real student questions [Kucia and Gawlik], so the model was told to write short, informal, first-person questions about the student's own situation, following examples of real student messages [Neagu et al.]."

### The full run (Nov 29, after Ezra's OK)
- 90 calls: 30 linked, 45 single-hop, and 15 no-link tries to keep 10. Every call got an answer, and none was refused.
- Kept in `rag/outputs/questions/candidates.csv`: 74 candidates. 36 single-hop, 16 explicit, 12 implicit, 10 no link.
- Dropped, all because the model said no natural question fits (`rag/outputs/questions/dropped.csv` has each reason):
  - 2 of the 18 explicit links. ash-2 to ash-1: the Declaration of Policy is only a general aim, so the next section answers any question alone. hazing-10 to hazing-3: the seven-day notice rule of hazing-3 is also in soa-policies and in hazing-nota-bene, so by the test of decision 49 hazing-3 is not needed. All 12 implicit links gave a question.
  - 9 of the 45 single-hop sections: hazing-15, fraternity-VIII-1, fraternity-V-1, hazing-16, ash-32, hazing-preamble, ash-preamble, hazing-14 and hazing-3. They are preambles or carry-over clauses, or their one rule is also stated in another section.
  - 5 no-link tries: fraternity-VII-2, fraternity-VI-3, fraternity-V-1, ash-preamble and ash-4. No pair came back with a row between its sections, so the script's check refused none.
- Tokens: 90,825 input, 96,508 cache write, 8,589,212 cache read, 62,554 output. About $3.81. With the trial, about $4.39 for the task.
- Things Ezra should look at in his check:
  - The questions average 15.2 words (the longest is 23), about twice the students' 7 in source 1. Many multi-hop questions join two asks with "and" ("whats the penalty and can i ask them to reconsider"). That is one way a question needs two sections, but it is less natural than one ask.
  - implicit-11 and implicit-12 are almost the same question ("dean caught me in a frat fight inside our college, can he suspend me right away"). They come from two links of the same sentence area in fraternity-VII-3 (to conduct-26 and to fraternity-I-1). Ezra may want to fix one so the two differ.
  - explicit-01 and explicit-02 are both about the penalty for cheating, like the baseline questions. Their wording is new and was never searched.
  - Single-hop has 36 candidates. If Ezra keeps all 28 linked ones and 6 with no link, the target is 34, so only 2 single-hop candidates can be dropped. If more are dropped, more sections can be drawn with the same seed (the next ones in the draw), with one more call each.

### The check page
- "Question Check", https://claude.ai/artifact/B2tWA5ABMrmT1MseBPoY4o, private. It has its own store, collection `answers`, one document per candidate id, with `verdict` (keep, fix or drop), `note` and `updated`, and for a fix also `question`, `answer` and `needed` as Ezra edited them.
- Four tabs, one per group, each with how many are kept against the target (every linked one, 6 with no link, single-hop up to the multi-hop total) and how many are marked. Inside a group the candidates are in `order`. Each shows the question, the answer, and for each needed section its id, heading, page, what it adds and its full text. The test of decision 49 is at the top.
- The page and its data file were built by two scripts in the session's scratch folder, not in the repo. The data file holds the candidates and the text of the 74 sections they need.
- The main session writes `data/questions.csv` from the store after Ezra's check, as the plan says. This session does not.

### Done when
- Every needed id in `candidates.csv` is in `chunks.json`: yes, checked by a script.
- Every linked candidate matches a checked row of the answer key with that label (its rows, the label, and the two sections): yes, all 28. Every no-link candidate has no row between its two sections, in either direction, with whole-document rows counted for every section of the document: yes, all 10.
- No question has a section or rule number or the name of a policies document: yes, none of the 74.
- The check page: it was rendered in headless Firefox at 420 and 1300 pixels wide, from a copy on my machine with the trial data. It shows the tabs, the test, and the candidates with their sections. On the live site I checked only that the store answers and is empty. Not checked: the live page in Claude, all 74 candidates showing there, and an answer surviving a reload. I cannot tap the live page. Please mark one candidate, reload, and see that it stays.
- Black passes on `draft_questions.py`, and there are no comments.
- Tokens and cost: above. Links with no natural question: 2 of 30 (both explicit).

### Differs from the plan
- `outputs/questions/dropped.csv` is a second output file the plan does not name. It lists each candidate that was dropped and why, so the count of links with no natural question can be checked.
- `candidates.csv` has the columns of the plan. `needed` lists the sections in the order the model gave them, which for a linked candidate is not always source first.
- Every call gets the whole handbook in its system prompt, not only the sections of the task, so that the model can apply the test of decision 49. The plan says the linked call gets "the text of both sections and the quote". It gets those in the user message.
- The no-link candidates start from a section drawn at random, and the model finds its partner. The plan does not say how the pairs are found.

### Ezra's check, and what it showed (Nov 29)
- Read from the store of the check page: 58 keep, 3 fix, 13 drop. Kept (keep or fix) per group: single-hop 28 of 36, explicit 14 of 16, implicit 10 of 12, no link 9 of 10. Ezra's words: the fixes are small rewordings, and the drops are too specific for any student to ask. Ezra dropped all three questions on when a new rule takes effect (implicit-06, nolink-02, single-17, all needing conduct-28).
- Ezra saw the same questions come back, paraphrased, in different groups. A count over the candidates bears this out (word overlap with RapidFuzz only; the questions were not embedded, so no search was run):
  - 35 pairs of candidates in different groups need the same section. Examples: "how serious is that offense" on the harassment classes (ash-7) in explicit-06, nolink-09, nolink-10 and single-26; the initiation notice (hazing-4, hazing-8, hazing-10) in explicit-13, 14, 15, nolink-04, nolink-05 and single-15.
  - Among the 61 kept, 39 share a needed section with another kept question. By group: 13 of 14 explicit, 10 of 10 implicit, 8 of 9 no link, 8 of 28 single-hop. Inside one group, 16 pairs share a section, like explicit-01, 02 and 03 (all need conduct-25) and implicit-11 and 12 (both from fraternity-VII-3).
- Why it happens:
  - The linked half is set by the answer key. Its 30 links touch only 39 sections, and they crowd into the conduct, harassment and hazing rules. conduct-25 is the source of three links. Every link gets one question (decision 45), so the same section comes back in two to four questions.
  - The single-hop draw follows each part's share of the chunks, so 34 of 45 come from University Policies, the same documents as the links.
  - In the no-link task the model picks the partner, and it goes for the sections with the most to say (the harassment classes, the hearing committee).
  - Each call is blind to the others, so nothing stopped the same question being written twice.
  - What a student would ask about a rule is a small set: how serious it is, what the penalty is, whether it can be appealed. Source 1 found real questions cluster the same way.
- Why it matters: two near-copies in one group count as two questions but behave as one. That makes one topic weigh more, and it makes the signed-rank test think it has more independent questions than it does.
- Every multi-hop question needs exactly two sections. This was set by the prompt, not by the length rule: "The needed sections are exactly the ones the task names" and "If the answer would also need a third section, write another question". I set it because decision 45 groups a question by the link between "its two needed sections", and a question with three would hold two or three pairs and could fall in two groups. Decision 49 allows "two or more", so this narrows it. It was not raised before Ezra saw it. It belongs in the paper as a limit, or the prompt changes.

### Ezra's redo idea, and what the main session needs to plan (Nov 29)
- Ezra wants to redo the questions. Nothing has been rerun yet. His ideas, with what I found and think:
  1. Groups: only single-hop and multi-hop, with no limit on how many sections a question needs. Laksono and Rijati (read again in the PDF on Nov 29) did the same: 20 single-hop, and 20 multi-hop that need "two or more mutually referencing articles". They split the multi-hop ones after the fact into 14 with an edge in their graph and 6 without. The explicit and implicit groups came from the proposal (Section 2.6, and the second research question in Section 1.1), so dropping them changes the proposal. One way to keep the second research question: answer it per needed section and not per question. For each needed section that plain search missed, was it reached through an explicit link, an implicit link, or no link? That also handles a question whose sections are joined by a mix of links.
  2. Forward and backward: in Laksono and Rijati this is not a measure on the questions. It is a test of the search: the reference search run with only outgoing links ("forward") and with only incoming links ("reverse"). Reverse alone gave all of their gain (Full-Hit 0.925, against 0.800 for forward only, which equals their baseline). Here it would be two more runs of the reference search with half the links each. It is not on the CUT list, but it is new scope.
  3. Draft questions from what students ask, not from the links: draw sections at random as the topic, and let the model write a natural question about it. Which sections are needed is found afterwards. Supported by source 1 (real questions do not follow the structure of the text). Risk: few questions may cross a link, so the reference search may have little to show. That would be an honest result, but a small one.
  4. Decide the needed sections by going over every section one at a time instead of giving the model the whole handbook in one call. I agree, and it is also the only clean way to apply "stated in that section and in no other". Proposed steps: (a) draft the question from one seed section; (b) for every section of the handbook, in small calls, ask what that section says that answers the question; (c) write the answer from what was found, split into parts, each part with the sections that state it; (d) a section is needed when it is the only one that states some part; a part stated in two or more sections goes to Ezra to fix or drop. Single-hop or multi-hop is then a result, not a target. Cost not measured yet: about 80 questions times 165 sections, so roughly $15 to $40 depending on the model and how many questions go in one call. A trial would measure it.
- These change the plan (the groups, how questions are drafted, possibly two more search runs) and the proposal (Sections 1.1 and 2.6). The main session plans them with Ezra before any rerun.
