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
