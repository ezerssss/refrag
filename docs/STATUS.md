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

## T5b. Test questions, second round (2026-11-29, Ezra's check of the candidates still to come)
- Done: the round 1 files are renamed, Ezra's round 1 answers are copied out of the store, the two scripts and three prompt files, a run with a fake API client, the trial on 5 questions, Ezra's OK on all three points of the stop (the full run, the added sentence in the answer prompt, low effort for the section pass), the full run, and the round 2 check page. The full run and the page are at the end of this entry.
- What this session saw of the graph: I read this file first, as the prompt says, so I know the links the program found. That played no part here. The seed sections come from the answer key only, and no search was run. I did not open `outputs/references/`, `outputs/retrieval.csv` or `outputs/baseline.csv`.

### What was built
- Round 1 kept: `outputs/questions/candidates.csv` and `dropped.csv` are now `round1_candidates.csv` and `round1_dropped.csv`. The store collection `answers` is not changed. Its 74 documents are copied into `data/round1_check.csv` (id, verdict, note, question, answer, needed, updated), so the drafting script can read Ezra's edits. 28 single-hop questions are kept: 26 keep and 2 fix (single-05 and single-20, with Ezra's wording).
- `prompts/question_instructions.md`: the rules of decision 26 and the style rules Ezra OK'd in round 1 stay word for word. The part on needed sections and the three tasks are replaced by one task: one section as the topic, one ask (no "X and Y"), not the same as any question in the list, and "no natural question fits" is allowed. The model is told nothing about links, other sections, or how many sections an answer needs.
- `src/draft_questions.py`, rewritten. Seeds: every section that is the source or target of a checked explicit link, or of a checked implicit link to one section: 39 sections. One call each to `claude-opus-5-5` at high effort, in handbook order, with the whole handbook as background (cached, as in round 1). Each call is given every question written so far: the 28 from round 1 and the new ones before it. The script drops a question if the model says none fits, if it names a section number or a document, or if it has the same words as one already written. It writes `outputs/questions/questions.csv` (id, origin, question) and `dropped.csv` (seed, problem), and prints every new question that has "and", "or", "also", "plus", ";" or two question marks, to be read for two asks.
- `src/find_needed_sections.py`, new. Two steps.
  1. Section pass: for every question and every one of the 165 sections, one call to `claude-sonnet-5-5`. The system prompt is `prompts/section_pass_instructions.md` and then that one section, with a cache mark after the section. The user message is the question and nothing else. It answers `states` (yes or no) and `quotes`. The script checks that each quote is in the section, after squashing spaces. A call with no answer counts as yes. The script goes section by section, so each section is written to the cache once and read for every other question. It runs 8 sections at a time. Each section's answers are saved in `outputs/questions/section_answers/<id>.json` as they come, so a stopped run goes on where it stopped, and a question already asked is not asked again.
  2. Answer: one call per question to `claude-opus-5-5` at high effort, with `prompts/answer_instructions.md`, the question, and only the sections that said yes, each with its quotes. It writes the answer in one to three sentences, splits it into parts, and lists for each part every section that states it. The script then applies decision 49: a section is needed when it is the only one listed for some part. A part with two or more sections is marked. One needed section is single-hop, two or more is multi-hop, none is `none`.
  - Outputs: `candidates.csv` (id, origin, question, answer, needed, group, problem), `answer_parts.csv` (question, part, text, sections, shared) and `section_pass.csv` (one row per question and section that said yes: question, section, quotes, quotes_found, answered).
- `src/gold_sweep.py`: `ask` takes an optional `effort`, default high as before, so the section pass can run at low. No other caller changed.

### Checked before any paid call
- A fake API client on a scratch copy: the drafting run made 39 calls, kept the 28 round 1 questions with Ezra's two edits, dropped a "no natural question" answer and a question with "section 4", and listed every new question with "and". The section pass on 3 questions made 495 calls (3 x 165), caught made-up quotes, and marked a part with two sections. A second run with one more question made only 165 new pass calls and 4 answer calls, so saved answers are reused. The pass call has the instructions and one section as its system prompt and only the question as its message.
- Black passes on the three files, and there are no comments.

### The trial (5 questions)
- New questions, from the seeds conduct-25, ash-7 and academic-27 (one call each):
  - q29, seed academic-27: "im on my 6th year in a 4 year course, can i still enroll next sem"
  - q30, seed conduct-25: "i got caught cheating on an exam, can i still graduate with latin honors"
  - q31, seed ash-7: "a classmate keeps asking about my sex life, does that count as harassment"
- From round 1: q05 (single-05, Ezra's wording) "im on probation this sem, what do i need to do to fix it" and q27 (single-35) "can other people look at the records of my disciplinary case".
- Section pass: 825 of 825 calls answered, no quote missing from its section. Sections that said yes: q05 5, q27 10, q29 4, q30 3, q31 7. To see whether low effort misses sections, I searched every section for a keyword of each question (probation, confidential or records, residence, honors, sex life or verbal) and read the ones that said no. None of them states a part of the answer. Example: academic-30 (Graduation with Honors) said no for the cheating question, and it has nothing on discipline.
- First answer run: q05 multi-hop (academic-23, academic-24), q27 multi-hop (conduct-24, ash-27), q29 single-hop (academic-27), q30 single-hop (conduct-25), q31 multi-hop (ash-5, ash-7, one part shared with ash-2). Two answers said more than was asked. q05 added what happens if the student fails again, which made academic-24 needed. q27 added the rule for harassment cases only, which made ash-27 needed.
- So I added one sentence to `answer_instructions.md`, step 1: "Answer the student's own case: leave out what happens in other cases, and what comes next if the student did not ask about it." Rerun of the 5 answers only: q05 single-hop (academic-23), q27 single-hop (conduct-24), q29 and q30 the same, q31 still multi-hop (ash-7, ash-5, with "the Code covers students" stated in ash-2 and ash-5, marked). Ezra decides whether the sentence stays.
- Tokens and cost (Opus 5.5 $4 in, $5 cache write, $0.20 cache read, $20 out; Sonnet 5.5 $2, $2.50, $0.10, $10, per million):
  - Drafting, 3 calls: 5,331 input, 94,350 cache write, 188,700 cache read, 754 output. About $0.55, nearly all the one cache write of the handbook.
  - Section pass, 825 calls: 21,780 input, 195,350 cache write, 781,400 cache read, 15,670 output (about 19 per call). About $0.77.
  - Answers, 5 calls, twice: 42,001 input and 2,799 output, then 42,176 and 2,408. About $0.22 each time.
  - Trial total about $1.75. It took about 3 minutes for the section pass.
- Estimate for the full run, from the trial's rates: up to 67 questions (28 plus 39, fewer if some seeds give none). Drafting about $1.80. Section pass about 10,700 new calls, about $4.10. Answers about $3 to $4. In all about $9 to $10, with the trial about $11 to $12, under the 40 dollar budget. Time about an hour: about 15 minutes of drafting one call after another, about 40 minutes of section pass, and a few minutes of answers.

### Differs from the plan (so far)
- `data/round1_check.csv` is a new file: a copy of the store collection `answers`, so a script can read Ezra's round 1 edits. The store itself is not changed.
- `outputs/questions/questions.csv` (the questions of step 1) and `outputs/questions/section_answers/` (the saved section answers) are files the plan does not name.
- `candidates.csv` has one more column, `problem`: no section said yes, not answerable, or how many parts are stated in more than one section.
- The section pass runs at low effort. The plan does not say. The answer step and the drafting run at high, as in round 1.
- The sentence added to the answer prompt after the trial (above). Ezra OK'd it.

### The full run (Nov 29, after Ezra's OK)
- Drafting: 39 calls, one per seed. 36 new questions, 3 seeds gave none: ash-1 (only a statement of policy), ash-6 (who else can be liable, already asked by a round 1 question about helping cover up harassment) and ash-7 (the classes of offenses, already asked by a round 1 question about a forced kiss). So 64 questions: q01 to q28 from round 1, q29 to q64 new.
- Two asks: the script listed 6 new questions with "and" or "or" (q30, q38, q45, q57, q63, q64). I read them and all 36 new questions. In each listed one the "and" sets up the student's case ("i reported a guy for harassment and now his friends keep threatening me, can they be punished"), and the question asks one thing. No new question joins two asks. q38 ("can i just explain my side in person or do i have to write it") asks one thing, which form the answer takes.
- Section pass: 10,560 calls, which is 64 questions times 165 sections. Every call got an answer. 501 rows said yes, a median of 6 sections per question. The fewest is 1 (11 questions), the most 37 (q43, a commotion at a university event). The broad discipline questions draw many yeses from the conduct and fraternity rules. Two quotes are not word for word in their section (q36 in conduct-25, q62 in hazing-nota-bene). The section still went to the answer step, and the page says so next to the quote.
- Answers: 64 calls, every question answerable from its yes sections.
- Groups:

  | | Single-hop | Multi-hop | All |
  |---|---|---|---|
  | Kept from round 1 | 24 | 4 | 28 |
  | New, from a seed section | 23 | 13 | 36 |
  | All | 47 | 17 | 64 |

  - Needed sections per question: 1 for 47 questions, 2 for 14, 3 for 3. The largest need 3: q32 (academic-24, academic-5, academic-25), q43 (conduct-2, conduct-26, special-power) and q64 (hazing-8, hazing-12, hazing-nota-bene).
  - Four round 1 questions that were single-hop in round 1 came out multi-hop here: q15 (who is the school's lawyer in a frat case), q16 (days to appeal), q20 (how serious a forced kiss is) and q28 (helping cover up harassment). Round 1 gave each one section because it was drafted from one section. The pass over every section found a second part elsewhere.
  - No question has `none` as its group.
- Parts stated in more than one section: 15 of 189 parts, in 8 questions (q30, q38, q47, q48, q51, q54, q58, q59). They are marked yellow on the page, for Ezra to fix or drop (decision 49).
- Things Ezra may want to look at in his check:
  - Some new questions are close to the baseline questions, which were searched: q36 (a big knife for a fish lab class) and q42 (cheating and cum laude). Their wording is new and was never searched.
  - q58 (how far ahead to notify before an initiation) has 3 shared parts: the notice rule is in soa-policies, hazing-3 and hazing-nota-bene. Round 1 dropped hazing-10 to hazing-3 for the same reason.
  - The multi-hop group is 17 of 64. Most of the seed questions came out single-hop too.
- Tokens and cost (prices as in the trial):
  - Drafting: 72,724 input, 94,350 cache write, 3,585,300 cache read, 7,283 output. About $1.63.
  - Section pass (Sonnet 5.5): 283,140 input, 195,350 cache write, 11,916,350 cache read, 209,331 output. About $4.34. The cache was written once per section, as in the trial.
  - Answers (Opus 5.5): 503,169 input, 31,650 output. About $2.65.
  - Full run about $8.62. With the trial, about $10.37 for the task.
  - Time: about 25 minutes for the section pass and the answers together.

### The check page
- "Question Check", https://claude.ai/artifact/B2tWA5ABMrmT1MseBPoY4o, the same page as round 1, now with the 64 round 2 candidates. It saves to a new store collection, `answers2`, one document per question id, with `verdict` (keep, fix or drop), `note` and `updated`, and for a fix also `question`, `answer` and `needed` as Ezra edited them, the same fields as round 1.
- Each candidate shows: the question and the answer, the problem line if it has one, the answer part by part with the sections that state each part (a part stated in more than one section is yellow), each needed section with its quoted words and its full text, and, folded, each section that said yes but is not needed, with its quotes and text. One list, with buttons for all, single-hop, multi-hop and no needed section, each with how many are kept and marked.
- The page reads its data from a file published next to it, `round2.json`, built by a script in the session's scratch folder from `candidates.csv`, `answer_parts.csv`, `section_pass.csv` and `chunks.json`. The round 1 data file is still published next to it but is no longer shown.
- Checked: after publishing, the store collection `answers` has the same 74 documents, byte for byte, as before this task, and `answers2` is empty. Every section the page shows has its text in the data file. A headless Firefox at 420 pixels wide showed the header, the filter buttons and the first card with its parts and needed section, from a copy on my machine without the store. After that I moved the quotes so each section's quotes show once, under the section, and not under every part.
- Not checked: the live page in Claude, all 64 candidates showing there, and an answer surviving a reload. I cannot tap the live page. Please mark one candidate, reload, and see that it stays.
- The main session writes `data/questions.csv` from `answers2` after Ezra's check, as the plan says. This session does not.

### Done when
- Every question has a row in `section_pass.csv` for each section that said yes (501 rows), and the section pass made 10,560 calls, 64 times 165: yes, counted from the saved answers by a script.
- Every needed id is in `chunks.json`, and no question has a section number or a document name: yes, all 64, by a script with the check of `draft_questions.py`.
- No new question joins two asks: yes, by reading all 36, with the script's list of questions with "and" or "or" read first (above).
- The counts, the largest number of needed sections, the shared parts, and the tokens and cost: above.
- The check page shows every candidate, and the old answers are still in `answers`: what was and was not checked is above.
- Black passes on `draft_questions.py`, `find_needed_sections.py` and `gold_sweep.py`, and there are no comments. (Black also flags `src/evaluate.py`, which is not from this task.)

### Differs from the proposal
- Section 2.6 says a language model drafts the questions and the researcher checks them. Here the needed sections are also found by models: one model reads every section for every question, and a second writes the answer part by part. The rule that turns the parts into needed sections is in the script. This is decision 50, so it is likely already in `docs/PROPOSAL-CHANGES.md`. If not, suggested: change the paper, two or three sentences in 2.6.
- The proposal plans groups by kind of reference. Here the groups are single-hop and multi-hop, set by the needed sections (decision 50). Same row as above.

## T6. Evaluation script (2026-11-29)
- The rule of the task held: no test question was searched. I did not open `outputs/questions/` or the "Question Check" page, and `data/questions.csv` does not exist. Everything below ran on the 12 trial questions of `src/baseline.py` and on two made-up questions in a scratch file outside the repo. I did not touch the files of the T5b session.
- Built, all in `rag/`:
  - `src/retrieve.py`: no fill (decision 48). The reference search returns the top k plus the linked sections it finds, at most m. `baseline`, `quantity_control` and `reference_aware` take k and m as arguments, with 5 and 3 as defaults. `reference_aware` also takes the direction of the links: `both` (the default), `outgoing` or `incoming`. The `from_fill` column is gone. The checks it prints are now: reference-aware returns 5 to 8 sections, plain with 8 returns 8, reference-aware starts with the same 5 as the baseline, and no section comes twice.
  - `data/trial_questions.csv`: the 12 trial questions copied from `baseline.py`, ids `trial-1` to `trial-12`, answer empty, needed `conduct-2 conduct-25`, group multi-hop.
  - `src/evaluate.py`: takes the question file as its argument (`python src/evaluate.py data/trial_questions.csv`). It builds the index once and ranks each question once. Then it scores the three ways of searching from that ranking: `baseline` (plain with k), `reference_aware` (following references) and `quantity_control` (plain with k+m). The names are the function names of `retrieve.py`, which follow Section 2.5 of the proposal. It writes to `outputs/results/`:
    - `per_question.csv`: one row per question and way, with the needed and returned sections, Recall, full hit, sections, sections from links and tokens.
    - `summary.csv`: for each group and way, the number of questions, mean Recall, Full-Hit Rate, mean sections, mean tokens and mean sections from links. A group with no questions gets a row with 0 and empty means.
    - `tests.csv`: the Wilcoxon signed-rank test on the per-question Recall, for each group, plain with k against following references, and following references against plain with k+m.
    - `missed_sections.csv` and `missed_counts.csv`: every needed section that plain with k missed, and the counts by kind.
  - `src/graph_recall.py`: how many links of the answer key the graph has. It writes the missed ones to `outputs/references/missed_links.csv`.
  - `src/compare_settings.py`: the side table of decision 47 (`outputs/results/settings.csv`). Run on the trial questions only.
- How a question gets its group. The group column of the question file says single-hop or multi-hop. A multi-hop question "has a link" when at least one pair of its needed sections is joined, in either direction, by a checked row of `data/gold_references.csv` labelled explicit, or implicit with a chunk id as target. A row whose target is a document name, like `conduct`, does not count. The link "is in the graph" when such a pair is also joined in `outputs/references/edges.csv`, in either direction. Either direction, because the reference search follows both.
- How a missed section gets its kind. For each needed section not in the top k, the script looks at the answer key links between it and each of the k returned sections. Explicit wins over implicit, and with no such link the kind is none. "In the graph" says whether at least one link of that kind is also in `edges.csv`. A graph edge that is not in the answer key does not give a kind. Example: the Nota Bene edge to hazing-7 counts as none.
- The test. SciPy `wilcoxon`, two-sided, with its default handling of zeros: a question where both ways score the same is left out of the ranks, as in the usual form of the test. The `differences` column says how many questions were left, so the reader can see how small the test really is. When every difference is zero, the row says "no difference" and has no p-value. When the group has no questions, it says "no questions". The statistic SciPy reports is the smaller of the two rank sums.
- Rows of `outputs/retrieval.csv` that changed: none. All 12 rows have the same sections in every column as before, byte for byte except for the `from_fill` column, which is gone. Every trial question already got all 3 slots from links, so dropping the fill changed nothing. Compared with a copy taken before the change.
- Checked (the "Done when" list), from `rag/`:
  - The 12 trial questions with k 5 and m 3:

    | Way | Recall | Full hits | Mean sections | Mean tokens |
    |---|---|---|---|---|
    | plain with 5 | 0.667 | 5 of 12 (0.417) | 5 | 6200 |
    | following references | 0.917 | 11 of 12 (0.917) | 8 | 7397 |
    | plain with 8 | 0.833 | 9 of 12 (0.75) | 8 | 7606 |

    These are the numbers the main session counted. All 12 fall in all, multi-hop, multi-hop with a link and link in the graph, because conduct-25 to conduct-2 is an explicit link of the answer key and an edge of the graph. The other groups have no questions. The tests: plain with 5 against following references, 6 questions differ, p = 0.0312. Following references against plain with 8, 2 differ, p = 0.5. With all differences on one side, 6 questions is the smallest number that can give p under 0.05 (1 in 32, two-sided).
  - Two questions worked out by hand, from the full ranking and from `edges.csv`, not from the script:
    1. "is it okay to bring a knife to school?" (trial-8). The top 5: fraternity-I-1, conduct-2, privacy, support-8, academic-31. conduct-2 is there, conduct-25 is at rank 9. Plain with 5: 1 of 2, so Recall 0.5 and no full hit. Plain with 8 adds ranks 6 to 8 (academic-21, academic-14, org-guidelines), so conduct-25 is still out: 0.5, no full hit. Following references: of the five, only fraternity-I-1 and conduct-2 have links, all incoming. fraternity-I-1 is referred to by fraternity-I-2 (rank 64) and fraternity-VI-5 (rank 95). conduct-2 is referred to by conduct-25 (rank 9) and conduct-26 (rank 17). By rank the 3 slots go to conduct-25, conduct-26 and fraternity-I-2. Both needed sections are in: Recall 1.0, full hit. Tokens of the top 5: 1271 + 369 + 7424 + 1848 + 221 = 11133. The script gives the same for all three.
    2. "What will happen if i bring shabu in the university?" (trial-12). The top 5: privacy, ash-18, fraternity-I-1, academic-5, hazing-7. conduct-2 is at rank 23 and conduct-25 at rank 28, so plain with 5 and plain with 8 both have Recall 0 and no full hit. Following references: fraternity-I-1 is referred to by fraternity-I-2 (rank 29) and fraternity-VI-5 (rank 66), and hazing-7 by hazing-nota-bene (rank 43, one of the wrong Nota Bene edges). The other three have no links. So it adds fraternity-I-2, hazing-nota-bene and fraternity-VI-5, none of them needed: Recall 0. The script agrees. In `missed_sections.csv` both sections of this question have kind none, because nothing in its top 5 is linked to them.
  - A made-up question whose top 5 has no links. "what time does the library open?" has the top 5 support-7, conduct-10, support-1, support-8, academic-2, and none of them has a link. Following references returned those 5 sections and plain with 8 returned 8 (3264 against 11054 tokens). "where is the clinic?" did the same (5 against 8).
  - A group where every difference is zero. Both made-up questions were put in as single-hop, with their top section as the needed one. All three ways get Recall 1.0, so every difference is zero. `tests.csv` says "no difference" for all and single-hop, "no questions" for the empty groups, and the script ends normally. `missed_sections.csv` is written with only its header. Then I ran the trial questions again, so `outputs/results/` now holds the trial results.
  - The grouping rule, checked on made-up pairs of needed sections: conduct-2 and conduct-25 give "link in the graph". ash-5 and ash-6 give "link not in the graph" (an implicit link the program missed). support-7 and support-6 give "no link". conduct-23 and conduct-1 also give "no link", because the answer key row of conduct-23 points to the whole conduct rules.
  - `python src/graph_recall.py` prints: explicit 18 of 18, implicit 4 of 12, references to a whole document 14. The 8 missed links are support-4 to academic-27 and to academic-3, conduct-3 to conduct-28, conduct-9 to conduct-12, ash-6 to ash-5, soa-policies to org-guidelines, and fraternity-VII-3 to conduct-26 and to fraternity-I-1. The whole-document count is 14 distinct pairs from 15 rows, because hazing-9 points to the fraternity rules in two rows. A link counts as found when the same source and target are an edge, of any type. All 22 found ones also have the same type in the graph.
  - `compare_settings.py` on the trial questions: 11 settings times 3 ways, 33 rows. The row for k 5, m 3, both directions gives the same numbers as `evaluate.py`, a check that the two agree. Not to be read for results: these are the trial questions.
  - Black passes on the four changed or new scripts (from a throwaway venv in the scratch folder, as before). No comments or docstrings.
- Differs from the plan:
  - The "small table of counts by kind" is its own file, `outputs/results/missed_counts.csv`, with the number missed, how many have their link in the graph, and how many each of the two longer searches brought back. On the trial questions: 6 explicit (all in the graph, all brought back by following references, 4 by plain with 8), 0 implicit, 2 none.
  - `per_question.csv` has a few columns more than the plan names: the group, link and in-graph marks, and the needed and returned sections, so every number can be traced by hand.
  - `tests.csv` has a `differences` column (how many questions were not tied) and a "no questions" case.
  - `settings.csv` is for all questions only, not per group. It also keeps the number of questions and the mean sections from links. If Ezra wants the side table per group too, it is a one-word change in `compare_settings.py`.
  - `graph_recall.py` counts every checked explicit or implicit row whose target is not a chunk as "to a whole document". Today they are all implicit, so it is the same as the plan.
- Differs from the proposal:
  1. Section 2.7 says the conditions are compared with the Wilcoxon signed-rank test, but not what is done with ties. Questions where both ways get the same Recall are left out of the test (SciPy's default), and a group where all are tied is reported as "no difference". Many questions will be tied, so the number left is reported too. Suggested: change the paper, one sentence.
  2. Section 3 lists precision of the reference extraction, but not how many links of the answer key the graph has (18 of 18 explicit, 4 of 12 implicit). I did not find a row for it in `docs/PROPOSAL-CHANGES.md`. Suggested: change the paper, it is a number the error analysis needs.
  3. The rest is already logged: no fill and the token count (rows 43 and 45), the groups and the count per missed section (row 48), the side table (decision 47).

### More multi-hop questions, and 20 in each group (Ezra, Nov 29, after the full run)
- Ezra's decision: 17 multi-hop questions are too few, and 47 single-hop are too many, since the reference search cannot help a question that needs one section. The groups are made equal at 20 each, as in Laksono and Rijati. Both points were OK'd by Ezra:
  1. More questions are made with the same method until there are about 6 more multi-hop questions than the 17, so that some can be dropped in the check. The new topics are the sections that take part in a checked term reference of the answer key and were not a topic yet: 43 sections, in a fixed random order (seed 197). The model is still told nothing about links or how many sections an answer needs.
  2. After Ezra's check, a random draw with a fixed seed picks 20 of the kept single-hop questions, and 20 of the kept multi-hop ones if more than 20 are kept. Nothing is picked by hand.
- This changes decision 50 (topics only from explicit and implicit links, no target per group). The main session writes it into the plan.
- Code changes, so the extra rounds do not touch the 64 questions Ezra was already checking:
  - `draft_questions.py` goes on from `outputs/questions/questions.csv` and `dropped.csv` when they exist: it skips every topic already tried, takes the link sections first and then the term sections in the fixed order, and adds the new questions after the old ones. A number after the script name drafts only that many topics. The round 1 questions are read only when `questions.csv` does not exist yet.
  - `find_needed_sections.py` keeps the answer step's answers in `outputs/questions/answers.json`, keyed by the question, and asks only for questions with no saved answer. For the 64, the file was built once from `candidates.csv` and `answer_parts.csv`. Checked with a fake client on a copy: a rerun made no call and wrote `candidates.csv`, `answer_parts.csv` and `section_pass.csv` byte for byte the same.
- Two batches: 10 topics, then 5. All 15 gave a question, q65 to q79. The script listed q69 and q74 for "and" or "or". I read them and all 15: none joins two asks. 8 of the 15 came out multi-hop: q65, q68, q69, q70, q73, q76, q77, q78. After each batch, the rows of the earlier questions in `candidates.csv`, `answer_parts.csv` and `section_pass.csv` were checked to be the same as before.
- Now 79 questions: 54 single-hop and 25 multi-hop. Needed sections per question: 1 for 54, 2 for 19, 3 for 5, 4 for 1 (q77, a canteen worker who catcalls, with ash-5, ash-7, ash-16 and ash-29). 21 of 238 parts are stated in more than one section, in 13 questions. 7 of them are multi-hop: q38, q47, q54, q59, q69, q77, q78. The section pass made 13,035 calls, 79 times 165. 644 rows said yes.
- Tokens and cost of the two batches:
  - Drafting: 22,214 and 12,443 input, 94,350 cache write each time, 849,150 and 377,400 cache read, 2,376 and 1,465 output. About $0.78 and $0.63.
  - Section pass: 47,355 and 25,080 input, 195,350 and 57,696 cache write, 1,758,150 and 919,054 cache read, 32,259 and 19,181 output. About $1.08 and $0.48.
  - Answers: 85,375 and 45,630 input, 5,686 and 3,489 output. About $0.46 and $0.25.
  - The two batches about $3.68. The task in all about $14.05.
- The check page: the 79 questions are on it. The cards were made simpler at Ezra's request (Nov 29): a card shows the question, the answer, a yellow box only for parts stated in more than one section, the needed sections folded with their quotes and text, and the buttons. The list of all parts and the other sections the reader flagged is in one fold at the bottom. The page opens on the multi-hop questions. `answers2` was still empty after the last publish, so no answer was lost.

## T5c. Test questions, third round (2026-12-02, Ezra's check of the candidates still to come)
- What this session saw of the graph: I read this file first, so I know which links the program found. That played no part here. The reference questions come from the answer key only, and no search was run. I did not open `outputs/references/`, `outputs/retrieval.csv`, `outputs/baseline.csv` or `outputs/results/`.

### Done so far
- Round 2 kept: `candidates.csv`, `answer_parts.csv` and `section_pass.csv` copied to `round2_...`. Also moved, so this round starts clean: `questions.csv`, `dropped.csv` and `answers.json` to `round2_...`, and `section_answers/` to `section_answers_round2/`. The store collection `answers2` (79 documents: 33 keep, 2 fix, 44 drop) is copied to `data/round2_check.csv` with the columns of `round1_check.csv`. `answers` and `answers2` were saved before any change, to compare at the end.
- Prompts rewritten to the wording of the brief (decision 53), with only the answer form added at the end of each.
- `src/draft_questions.py` rewritten. `questions.csv` now has id, kind, origin, topic, question. Kinds: `kept` (34: the 33 round 2 questions marked keep or fix, minus q59, plus q77, text unchanged), `reference` and `everyday`. Ids are `q001` and up, so they cannot be mixed up with the round 2 ids.
- Round 1 link questions reused as they are (17): explicit-01, 05, 07, 08, 11, 12, 13, 14, 16 and implicit-01, 02, 03, 04, 05, 08, 09, 11. Not reused: explicit-02, 03, 06, 09 and implicit-12 hold two asks; explicit-15 asks the same as round 2 q61 (adviser at the initiation) and implicit-10 the same as round 2 q53 (alumni member beats someone up); explicit-04, explicit-10, implicit-06 and implicit-07 were dropped by Ezra. So 13 links get a new call.
- `src/find_needed_sections.py`: only carries `kind` and `topic` into `candidates.csv`.
- Fake client on a scratch copy: 13 link calls and 41 section calls, each topic once; a question with "section 4" and a "none fits" were dropped; the section pass made 14,850 answers for 90 questions (90 x 165), and a rerun made no call. Black passes, no comments.

### The trial (6 new questions)
- q052, link conduct-3 to conduct-28: "our dean just posted a new conduct rule for our college, can they punish me for breaking it right away or when does it actually take effect". Needed: rights, conduct-3, conduct-28.
- q053, link conduct-9 to conduct-12: "just got served discipline charges, how many days do i have to send my written side and how much heads up do i get before the hearing date". Needed: conduct-9, conduct-12.
- q054, link conduct-25 to conduct-20: "our college gave me a 1 year suspension for cheating, does it automatically get reviewed higher up and can they make it heavier?". Needed: conduct-25, conduct-20.
- q055, everyday academic-1: "im an undergrad, about how many weeks of the sem will actually be face to face classes". Needed: academic-1, academic-2 (the answer works out 8 to 12 weeks from 50 to 75% of 16 weeks).
- q056, everyday academic-2: "whats the last week i can still drop a subject this first sem". Needed: academic-15 (single-hop).
- q057, everyday academic-3: "im on probation next sem, can i still take the full 21 units since i have lab subjects". Needed: academic-3, academic-23.
- All 3 reference questions have both ends of their link needed. 990 of 990 pass calls answered, no quote missing.
- Tokens: drafting 12,357 input, 93,772 cache write, 468,860 cache read, 1,806 output (about $0.65). Section pass 59,904, 156,216, 781,080, 18,061 (about $0.77). Answers 20,628 input, 2,523 output (about $0.13). Trial about $1.55.
- Estimate for the rest: 48 drafting calls (about $2.20), about 96 questions through the pass, about 15,840 calls (about $6.50), about 96 answers (about $3.40). About $12, so about $13.60 with the trial, under the 20 dollar budget. About 1 hour 15 minutes.

### Ezra's answers at the stop (Dec 2)
- Go ahead with the full run. Keep the two trial questions that repeat ones he dropped in round 1 (q052 on when a dean's rule takes effect, q053 on days to answer and notice before the hearing), and judge them at the check. The five round 1 link questions with two asks are not reused. explicit-01 ("what happens if i get caught copying answers during a midterm") is reused as it is, though it is close to the trial question "what happens if i got caught cheating during an exam?", which was searched long ago; Ezra decides at the check.
- `section_answers_round2/` is in `.gitignore`, next to `section_answers/`.
- The section pass now runs 24 sections at a time, not 8 (`WORKERS` in `find_needed_sections.py`). Same calls and cost, shorter wait. The drafting stays one call after another, because each call is given every question written before it.

### The full run (Dec 2)
- Drafting: 48 calls (10 links, 38 sections), all gave a question, none dropped. With the trial: 13 new reference questions, 41 everyday questions. The two links that gave no question in round 1 (ash-2 to ash-1, hazing-10 to hazing-3) gave one this time.
- 105 questions in all: 34 kept, 30 reference (17 reused from round 1, 13 new), 41 everyday.
- Section pass: 17,325 answers, 105 times 165. Every call answered. 618 rows said yes. No quote missing from its section.
- Answers: 105, every question answerable.
- Groups:

  | | Single-hop | Multi-hop | None | All |
  |---|---|---|---|---|
  | Kept | 24 | 9 | 1 | 34 |
  | Reference | 5 | 25 | 0 | 30 |
  | Everyday | 9 | 32 | 0 | 41 |
  | All | 38 | 66 | 1 | 105 |

  - Needed sections per question: 0 for 1, 1 for 38, 2 for 50, 3 for 14, 4 for 2. The largest need 4: q036 (round 1 explicit-05, a commotion on campus: conduct-2, rights, conduct-26, special-power) and q099 (starting an org: org-guidelines, soa-policies, support-3, support-1).
  - Parts stated in more than one section: 44 of 367 parts, in 28 questions. They are yellow on the page.
- Reference questions: all 30 are a checked link of the answer key, one question per link (checked by a script against `data/gold_references.csv`). For 19 links the pass found both ends needed. For 11 it did not: q039, q040, q041, q042, q046 (reused from round 1) and q058, q060, q062, q064, q065, q066 (new). In most of them the missing end states a part that another section states too, so by decision 49 it is not needed on its own.
- Kept questions whose needed sections came out different from what Ezra checked (8, all on the page with the old and new list side by side):
  - Single-hop in round 2: q004 (was q05, probation) now academic-23 and academic-24; q028 (was q61, adviser at the initiation) now hazing-8 and hazing-nota-bene; q029 (was q66, credentials not released) now academic-6 and academic-11.
  - Multi-hop in round 2: q011 (was q20, forced kiss) now ash-7 only; q022 (was q40) adds conduct-26; q026 (was q53) adds fraternity-VI-4; q030 (was q70, appeal after expulsion) now none, every part is stated in two sections; q034 (was q77, Ezra's five sections) now ash-5 and ash-29.
  - The other 21 kept single-hop and 3 kept multi-hop (q16, q32, q76 of round 2) came out the same.
  - q004 is the case the T5b trial found: the answer adds what happens if the student fails again. The sentence added in T5b ("Answer the student's own case...") is not in the new answer prompt, since decision 53 gives its wording.
- Length: the new questions are much longer than before. Average words: kept 13.6, reused round 1 16.1, new reference 29.2 (longest 38), everyday 29.6 (longest 43). Real students in the look-up of T5 wrote about 7. Most new ones hold two asks, which decision 53 allows, and the shorter prompt has only "Short and loose" on length, where the round 1 prompt said "usually under 15 words".
- No new question names a section number or a document (the check of the script, run again on all 71 that are not kept).
- Tokens and cost (Opus 5.5 $4 in, $5 cache write, $0.20 cache read, $20 out; Sonnet 5.5 $2, $2.50, $0.10, $10, per million):
  - Drafting: 167,515 input, 93,772 cache write, 4,407,284 cache read, 18,141 output. About $2.38.
  - Section pass: 1,028,181 input, 156,216 cache write, 15,309,168 cache read, 322,864 output. About $7.21.
  - Answers: 692,311 input, 58,794 output. About $3.95.
  - Full run about $13.54. With the trial about $15.09 for the task, under the 20 dollar budget.
  - Time: 4 minutes of drafting, 18 minutes of section pass and answers.

### The check page
- "Question Check", https://claude.ai/artifact/B2tWA5ABMrmT1MseBPoY4o, the same page. It now shows round 3 and saves to a new store collection, `answers3`, with the same fields as before (verdict, note, updated, and for a fix question, answer, needed).
- Ezra found the first version hard to follow, so the page now explains itself: a note at the top on where the questions came from, filters named "Made from a link", "Made from a situation" and "Your old question, changed", and on each card one line with the section titles it was made from.
- 79 cards: 30 reference, 41 everyday, and the 8 kept questions whose needed sections changed. The 26 kept questions that came out the same are not shown. Two rows of filters, kind and group, each with how many are kept and marked. Reference first, then everyday, then the kept ones. A card is as in T5b, plus its kind, its link or situation section, where it came from, and for a kept one the needed sections Ezra checked next to the new ones.
- The page reads `round3.json`, published next to it, built by a script in the session's scratch folder from `candidates.csv`, `answer_parts.csv`, `section_pass.csv`, `round2_candidates.csv`, `data/round2_check.csv` and `chunks.json`. Every section a card names is in the file. `round2.json` and the round 1 file are still published next to it but not shown.
- Checked: the store collections `answers` (74) and `answers2` (79) were saved before any change and again after the publish, and are the same byte for byte. `answers3` is empty. The page script parses, and headless Firefox at 420 pixels wide showed the header, both filter rows and the first cards from a copy on my machine without the store.
- Not checked: the live page in Claude, every card showing there, and an answer surviving a reload. Please mark one candidate, reload, and see that it stays.

### Done when
- Every reference question's two sections are a checked link of the answer key: yes, all 30, by a script. Both ends needed: 19 links; not both: 11 (above).
- The section pass made one call for every new question and section: yes, 17,325 answers, 105 times 165, every kept and reused question included.
- No new question names a section number or a document: yes.
- Counts by kind and group, the largest number of needed sections, tokens and cost: above.
- The check page shows every new candidate, and `answers` and `answers2` are unchanged: what was and was not checked is above.
- Black passes on `draft_questions.py` and `find_needed_sections.py`, and there are no comments.

### Differs from the plan
- `questions.csv` and `candidates.csv` have a `topic` column too: the two ends of the link for a reference question, the section for an everyday one, empty for a kept one. `origin` says where the question came from (round 2 q16, round 1 explicit-01, new).
- Also moved to `round2_` names, besides the three files of the brief: `questions.csv`, `dropped.csv` and `answers.json`. Otherwise the kept questions would have kept their round 2 answers.
- The round 1 questions to reuse are a fixed list in `draft_questions.py` (`ROUND1_REUSED`), picked by reading them. Two kept ones were left out because they ask what a kept round 2 question asks (above).
- The section pass runs 24 sections at a time (Ezra asked why it was slow).
- Ids are `q001` to `q105`, so they cannot be mixed up with the round 2 ids.

### Differs from the proposal
- Section 2.6 says a language model drafts the questions and the researcher checks them. This round has three kinds: kept from round 2, written from a link of the answer key, and written from an everyday situation in Academic Information or Support Services, with the model asked for a question that needs more than one section. This is decision 52, so it is likely already in `docs/PROPOSAL-CHANGES.md`. If not, suggested: change the paper, say which questions came from which kind (decision 52 already asks for this).
- The questions of this round are about four times as long as the real student questions of the look-up (about 29 words against 7). Suggested: change the paper, one sentence in the limits, or shorten them at the check.

### Ezra's check, and a strict second look (Dec 2)
- Read from `answers3`: 33 keep, 1 fix (q079, a reworded question), 45 drop. Notes: only q082 ("this is interesting", with an idea for another question: "i got sick and i think ill miss most of the classes and exams this sem, will I get an INC if I file a LOA?"). No question was added for it yet.
- The roster: the 34 kept or fixed here, plus the 26 kept round 2 questions that came out the same and were not on the page. 60 questions.
- Ezra asked me to judge strictly, for every one of the 60, whether each needed section is really needed or whether another one already answers the question. I read each answer part by part, the quoted words of every section that said yes, and the section text where the quotes were not enough. 16 change, all by dropping a section, except q039, where the pass missed the section that gives the penalty (fraternity-I-1, item I: suspension of 6 to 12 months) and a section that does not answer the question (org-guidelines) was in its place. Each change and its reason is in `outputs/questions/roster.csv` (columns `needed_before` and `why_changed`). Four of them go back to what Ezra checked in round 2 (q022, q026, q028, q029).
- After the check: 36 single-hop and 24 multi-hop. Of the 24, 10 have a link of the answer key between two needed sections (4 explicit, 6 implicit) and 14 have none. Counted from the answer key only, not from the graph.
- `outputs/questions/roster.csv` is a proposal for Ezra. It is not `data/questions.csv`, which the main session writes.
- Ezra's answers in `answers3` are copied to `data/round3_check.csv` (79 rows, same columns as the round 1 and 2 copies).

### Ezra's own question, and the rewording page (Dec 2)
- Ezra asked to add the question from his note on q082. It is q106, kind `ezra`, appended to `questions.csv` as he wrote it: "i got sick and i think ill miss most of the classes and exams this sem, will I get an INC if I file a LOA?". It went through the same pass (165 calls) and answer step: multi-hop, academic-18 (when an INC is given) and academic-26 (a leave in the second half has the class standing noted but not entered as a grade). I checked it strictly too, and both are needed. No link of the answer key between them. Cost about $0.12.
- This differs from decision 52, which says Ezra does not write questions himself. The paper should say that one question came from him.
- The roster is now 61: 36 single-hop and 25 multi-hop (`outputs/questions/roster.csv`).
- The "Question Check" page now shows the roster for rewording, not the round 3 check. Each card has the question in an edit box, Save, and "Back to the old wording", with the needed sections, the reason if the strict check changed them, the answer, and the answer part by part (parts from sections that are no longer needed are struck through). It saves to a new store collection, `wording` (question, note, updated). `answers`, `answers2` and `answers3` were not changed; `answers3` was compared byte for byte after the publish. The page reads `roster.json`, built by a script in the scratch folder.
- Next: when Ezra is done, every reworded question goes through the pass and the answer step again, and I say which ones got different needed sections.

### Ezra's answers on the strict check and his rewording (Dec 2)
- Ezra accepted all 16 changes of the strict check. `outputs/questions/roster.csv` holds them in `needed`.
- Rewording: the `wording` store has 8 documents. Four change the question: q026 (in the question box) and q022, q071, q079 (the new wording typed in the note box; I used the note as the new question). The other four were saved with the old wording. Ezra said Save could not be pressed on some cards. The page redrew every card from the store after each save, which could wipe or block text typed on other cards. The page now keeps typed text on the device before Save, never redraws other cards on a save, shows an Unsaved tab and the error on a failed save, and has a tab for the 16 cards the strict check changed.
- The 4 new wordings are in `questions.csv`, and `roster.csv` has the old wording in a new column, `question_before`. All 4 went through the pass (660 calls) and the answer step again, about $0.92 (the cache of every section was written once more).
- Result, judged strictly as before: no rewording changes the needed sections. q071 and q079 come out the same from the pass. For q022 the pass again lists the summary action section, and for q026 the two sections on preventive suspension and appearing within 24 hours; the strict check had already dropped those for the old wording, for the same reasons (the student did not say the dean acted summarily; the question does not say the victim was from another fraternity, and appearing within 24 hours is not asked). `candidates.csv` keeps what the pass said; `roster.csv` keeps the strict result.
- Final roster: 61 questions, 36 single-hop and 25 multi-hop. Of the 25, 10 have a link of the answer key between two needed sections (4 explicit, 6 implicit) and 15 have none. `data/questions.csv` and the draw of 20 and 20 are for the main session (decision 51).

## T7. Results notebook, figures and demo answers (2026-12-03)
- The rerun. From `rag/`, `python src/evaluate.py data/questions.csv` and `python src/compare_settings.py data/questions.csv` gave every file in `outputs/results/` byte for byte the same as the locked commit `a97ea3e` (checked with `git diff` against HEAD).
- Built, all in `rag/`:
  - `src/plot_results.py`: reads `outputs/results/summary.csv` and writes `outputs/figures/recall` and `outputs/figures/full_hit_rate`, each as PDF and PNG. The three ways sit side by side for five groups: all, single-hop, multi-hop, multi-hop with a link, multi-hop with no link. The number of questions is under each group. The bars are white, grey with stripes, and dark grey, with a black edge, so they read in black and white. The value is printed on each bar. No title inside. The legend uses the paper's names: Baseline (top 5), Reference-aware (top 5 + linked), Quantity control (top 8). The PDFs are saved with no creation date, so a new run gives the same files byte for byte.
  - `src/answer.py` and `prompts/demo_answer_instructions.md`: `python src/answer.py <question id> <way>`, where the way is `reference_aware` or `quantity_control`. It gets the sections with the functions of `retrieve.py` and asks `claude-opus-5-5` (high effort, through `ask` of `gold_sweep.py`) to answer from those sections only, as short statements, each with the ids of the sections it comes from, and a note on what the sections do not say. The answer form only allows the ids of the sections that were returned. The script also looks for any section id in the text and prints any that was not returned. Answers are saved in `outputs/demo_answers.json`, and `outputs/demo_answers.md` is written from it.
  - `notebooks/results.ipynb`: runs `build_chunks.py`, `build_graph.py`, `graph_recall.py`, `evaluate.py`, `compare_settings.py` and `plot_results.py` in that order, with `sys.executable`, and shows the tables (part stats, edges, missed links, summary, tests, missed counts, settings), the two figures and `demo_answers.md`. One or two plain sentences above each step. Its only code of its own moves from `notebooks/` up to `rag/` and reads the files. It is saved with its outputs, so it can be read without running it.
  - `jupyter==1.1.1` added to `requirements.txt` (Ezra's OK) and installed in `rag/.venv`. It brings Notebook 7.6.5, JupyterLab 4.6.6, ipykernel 7.4.0 and nbconvert 7.17.2.
- The demo questions (Ezra's choice, changed from the plan at the stop). Four questions, two answers each: one from the sections of the reference-aware search and one from the plain top 8. No answer from the plain top 5 is shown, because the reference-aware list starts with the same five sections, marked in the file, and the sections added by a link are marked "added by a link". Each question is the first of its kind in `outputs/results/per_question.csv`, so nothing was picked by hand:
  1. The graph finds a needed section the top 8 misses (first multi-hop of that kind): q022, "the dean gave me a 2 week suspension, when does it actually take effect". Needed conduct-18 and conduct-23. conduct-18 comes in by a link. Only that answer says when the Dean's decision becomes final (15 days after the student receives it); the top 8 answer says the sections do not say.
  2. The top 8 finds a needed section the graph misses (first multi-hop of that kind): q068, "im starting my masters here, will my classes be in english or filipino, and can they be fully online?". Needed academic-4 and academic-1. Nothing in the top 5 has a link, so the graph adds nothing. Only the top 8 answer says graduate courses may be fully online.
  3. All three ways miss a needed section (first multi-hop of that kind): q079, "if i drop one subject ill only have 12 units left, can i still make dean's list this sem? and who do i reach out to so i can drop it". Needed academic-20 and academic-15. Both answers explain how to drop and say the sections do not give the dean's list rules. Ezra's own question q106 is of this kind too; it was not taken, because the rule picks the first.
  4. Single-hop (first single-hop question): q001, "im an undergrad, can my classes be fully online this sem". Needed academic-1. Both answers use only academic-1. The extra section the graph added (soa-requirements) is not used.
- Cost: 11 calls to `claude-opus-5-5`, 118,141 input and 8,035 output tokens, about $0.63. Three of them were top 5 answers for q022, q068 and q001 made before Ezra dropped the top 5 from the demo; they were removed from the saved file. A first try of the loop made no call (the shell passed each pair as one argument).
- Checked (the "Done when" list), from `rag/`:
  - The rerun gave the same files: yes, above.
  - The figures exist as PDF and PNG and show the numbers of `summary.csv`. Three bars checked by hand: Recall, all, reference-aware 0.873 (shown 0.87); Recall, multi-hop with a link, baseline 0.767 (shown 0.77); Full-Hit Rate, multi-hop with no link, quantity control 0.8 (shown 0.80). Two runs of `plot_results.py` give the same PDFs.
  - `outputs/demo_answers.md` has 4 questions with two answers each. Every section an answer names was among the sections returned: the script printed "none" for all 8. Before any paid call, a dry run checked that the script gets the same sections as `per_question.csv` for each question and way.
  - The notebook runs from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 2.5 minutes). Every file in `outputs/` and `data/` was hashed before and after: all the same, and the tracked ones are the same as HEAD. No path of the machine is in the saved notebook.
  - Black passes on `plot_results.py`, `answer.py` and the notebook (from a throwaway venv in the scratch folder, as before). No comments or docstrings.
- Differs from the plan:
  - Four demo questions with the reference-aware search and the top 8, not three with the top 5 and the reference-aware search (Ezra, at the stop). The kinds follow Ezra's wording above.
  - `answer.py` keeps its answers in `outputs/demo_answers.json`, so the Markdown file can be written again with no call.
  - The notebook shows more tables than the plan names (part stats, edges, missed links, missed counts), all read from files the scripts write.
  - `rag/README.md` does not mention the notebook, the figures or the evaluation yet. I left it for the tidy-up after the lock.
- Differs from the proposal:
  1. The end of Section 2.5 and the tools list (Section 4) say only that Claude generates the demo answers. The model is `claude-opus-5-5`, at high effort, told to answer from the returned sections only and name the section behind each statement. The four questions are the first of each kind in the results file (above). Suggested: change the paper, two sentences where the demo is described.
  2. Jupyter is not in the tools of the proposal (Section 4). It is there because the course wants one notebook in the zip, and it adds no logic. Suggested: change nothing in the paper, or one word in the tools list.
- Added by the main session on Dec 3, with Ezra's OK: the figures have a sixth group, "Link in the graph" (the 7 multi-hop questions whose link between two needed sections is in the graph), after "Multi-hop with a link". It is one more line in the group list of `src/plot_results.py`, and the figure is 8 inches wide in place of 7 so the labels do not touch. The numbers come from the same `summary.csv`: Recall 0.71, 1.00, 0.93 and Full-Hit Rate 0.43, 1.00, 0.86. The notebook was run again from top to bottom with no error. Every file in `outputs/` and `data/` other than the four figure files has the same checksum before and after. Two runs of the script give the same PDFs. Black passes.

## T8. One handbook file for the reference patterns (2026-12-03)
- Built: `rag/src/references/handbook.py`. Everything in the reference finding that is about this handbook now sits in this one file, as constants and small functions:
  - `THRESHOLD = 90`, moved from `build_graph.py`, since it was picked from this handbook's candidates.
  - The documents with numbered sections (`NUMBERED_DOCUMENTS`) and the names the handbook uses for them (`DOCUMENT_NAMES`).
  - The patterns for numbered references, "the preceding section or rule" and "page N", and the pattern that spots another document's name after a number. Moved from `explicit.py`.
  - The rule for where the topic ends (`TOPIC`) and the three pointing phrases ("the rules on", "subject to", "as provided in"). Moved from `implicit.py`.
  - Three functions that turn a match into chunk ids, each giving back the ids and, when there are none, the reason: `section_targets` (Section N of the same document, of the document named after it, or of a chapter of the fraternity rules), `preceding_targets` (the chunk before, if it is in the same document) and `page_targets` (the one chunk that starts on that printed page). The helpers they use moved with them unchanged.
  - `EXAMPLE_LINK`, the conduct-25 to conduct-2 link that `build_graph.py` prints as a check. It is about this handbook too.
- What stays the same for any corpus:
  - `explicit.py` runs each of the three patterns over each chunk, asks the handbook file which chunks a match points to, and builds one hit row per target. A target that is not a chunk id gives "no section ..." as before. It has no pattern, no document name and no `re` import any more.
  - `implicit.py` runs each pointing phrase over each chunk, matches the topic to every heading with `fuzz.ratio`, and keeps the hits at or above the threshold.
  - `build_graph.py` keeps its job: it runs both, merges the hits into links, writes the four files, prints the checks and the precision, and has `load_graph()`. It reads the threshold and the example link from the handbook file.
- What a reader with another corpus writes: one file of the same shape as `handbook.py`. In it: the threshold, the three patterns and the pointing phrases as their documents word them, and the three functions that say which chunk a match points to under their own id scheme. Then they change the one import line in `explicit.py`, `implicit.py` and `build_graph.py` to their file. The loops, the fuzzy matching, the graph, the search and the evaluation stay as they are. They still need their own chunkers.
- Checked (the "Done when" list), from `rag/`, against copies of the outputs saved before the change:
  - `python src/build_graph.py`: 29 links, 25 explicit and 4 implicit. The four files it writes in `outputs/references/` are the same byte for byte (`diff -r`). So is `missed_links.csv` after `python src/graph_recall.py`, which still prints 18 of 18, 4 of 12 and 14.
  - `python src/retrieve.py`: `outputs/retrieval.csv` is the same byte for byte.
  - `python src/evaluate.py data/questions.csv`: every file in `outputs/results/` is the same byte for byte. `settings.csv` was not written again, since `compare_settings.py` was not run.
  - The precision printout lists no link as not checked: explicit 18 of 25 (72.0%), implicit 4 of 4, all 22 of 29 (75.9%). `data/edges_checked.csv` was not touched.
  - A text search of `explicit.py`, `implicit.py` and `build_graph.py` finds none of "conduct", "ash", "hazing", "fraternity", the three pointing phrases, "the preceding section" or "rule", `re.compile` or a raw string. They are all in `handbook.py`.
  - Black passes on the four files (from a throwaway venv, as before). No comments or docstrings.
- Differs from the plan:
  - The plan does not name `EXAMPLE_LINK`. Without it, `build_graph.py` would still have "conduct" in it and the text search would fail.
  - `outputs/references/` has five files, not four. The fifth, `missed_links.csv`, comes from `graph_recall.py`. All five are the same.
  - A small change of shape, with no change in any file it writes: a "preceding" hit that finds no chunk before it now also carries the type implicit. Before, only the linked one did. Unlinked hits are written with no type column, and none exists in the handbook anyway.
- Differs from the proposal: nothing new. The part of the paper on how another reader can use the method is row 34 of `docs/PROPOSAL-CHANGES.md`. This entry gives the facts for it.

## Dataset figure (2026-12-03, by the main session with Ezra's OK)
- Why: the report rubric asks for a visualization of the dataset in the methodology, and the proposal promises the distribution of section lengths.
- Built: `rag/src/plot_section_lengths.py`. It reads `outputs/chunks.json` and writes `outputs/figures/section_lengths.pdf` and `.png`: one dot per chunk at its length in tokens, one row per part of the handbook, a log axis, and a dashed line at 512 tokens, the most the embedding model reads. Black and white, no title inside. The dots of a row are spread up and down by a fixed rule, so two runs give the same file.
- The notebook has three new cells after the table of part statistics: one sentence, the run of the script, and the picture. Its line on the demo answers said three questions and now says four, each answered from the reference-aware search and from the plain top 8.
- Checked: two runs give the same PDF. The notebook ran from top to bottom with no error, and every file in `outputs/` and `data/` other than the new figure has the same checksum before and after. Black passes, no comments.
- Differs from the proposal: nothing. Section 3 lists "the distribution of section lengths in tokens".

## T9. Split the repo into the system and the evaluation (2026-12-03)
- `rag/` now holds only the system: the chunkers, the reference finding and the graph, the search, and the reference-aware search. `evaluation/` holds the experiment. Paths below are from the repo root. Scripts of `rag/` run from inside `rag/`, scripts of `evaluation/` from inside `evaluation/`.

### Old path and new path
| Old path | New path |
|---|---|
| `rag/data/upv-student-handbook-for-ay-2024-2025.pdf`, `rag/data/chunk_corrections.csv` | same |
| `rag/src/chunkers/`, `rag/src/references/`, `build_chunks.py`, `build_graph.py`, `search.py`, `retrieve.py` | same (`build_graph.py` and `retrieve.py` changed, below) |
| `rag/outputs/chunks.json`, `part_stats.csv`, `long_sections.csv`, `footnotes.csv` | same |
| `rag/outputs/references/edges.csv`, `implicit_candidates.csv`, `unlinked_references.csv`, `section_degrees.csv` | same |
| `rag/outputs/references/missed_links.csv` | `evaluation/outputs/missed_links.csv` |
| `rag/data/questions.csv`, `gold_references.csv`, `edges_checked.csv` | `evaluation/data/` |
| `rag/src/evaluate.py`, `compare_settings.py`, `graph_recall.py`, `plot_results.py`, `plot_section_lengths.py` | `evaluation/src/` |
| (new) | `evaluation/src/ask_model.py` |
| `rag/outputs/results/` (six files) | `evaluation/outputs/results/` |
| `rag/outputs/figures/` (six files) | `evaluation/outputs/figures/` |
| `rag/notebooks/results.ipynb` | `evaluation/notebooks/results.ipynb` |
| `rag/src/answer.py`, `rag/prompts/demo_answer_instructions.md`, `rag/outputs/demo_answers.json`, `rag/outputs/demo_answers.md` | `evaluation/demo/` |
| `rag/src/gold_sweep.py`, `rag/src/gold_second_opinion.py` | `evaluation/dataset/answer_key/` |
| `rag/prompts/reference_definition.md`, `reference_definition_nov28.md`, `reader_instructions.md`, `evaluator_instructions.md` | `evaluation/dataset/answer_key/` |
| `rag/outputs/gold/gold_review.csv`, `gold_review.html`, `gold_sections_to_read.csv`, `second_opinion.csv` | `evaluation/dataset/answer_key/` |
| `rag/data/gold_sections_read.csv` | `evaluation/dataset/answer_key/` |
| `rag/src/draft_questions.py`, `rag/src/find_needed_sections.py` | `evaluation/dataset/questions/` |
| `rag/prompts/question_instructions.md`, `section_pass_instructions.md`, `answer_instructions.md` | `evaluation/dataset/questions/` |
| `rag/outputs/questions/candidates.csv`, `questions.csv`, `dropped.csv`, `section_pass.csv`, `answer_parts.csv`, `answers.json`, `roster.csv` | `evaluation/dataset/questions/` |
| `rag/data/round3_check.csv` | `evaluation/dataset/questions/check.csv` |
| `rag/outputs/questions/section_answers/` (not tracked) | `evaluation/dataset/questions/section_answers/` (not tracked) |
| `rag/outputs/second_opinion/chunks.csv`, `differences.csv`, `hard_pages.csv` | `evaluation/dataset/chunk_check/` |
| `rag/data/round1_check.csv`, `round2_check.csv`, `trial_questions.csv` | deleted |
| `rag/outputs/questions/round1_candidates.csv`, `round1_dropped.csv` | deleted |
| `rag/outputs/questions/round2_answer_parts.csv`, `round2_answers.json`, `round2_candidates.csv`, `round2_dropped.csv`, `round2_questions.csv`, `round2_section_pass.csv` | deleted |
| `rag/outputs/baseline.csv`, `rag/outputs/retrieval.csv`, `rag/src/baseline.py` | deleted |
| `rag/notebooks/.gitkeep`, `rag/outputs/.gitkeep` | deleted |
| `rag/README.md` | rewritten; `evaluation/README.md` is new |

- The folders `rag/prompts/`, `rag/notebooks/`, `rag/outputs/gold/`, `rag/outputs/second_opinion/`, `rag/outputs/results/` and `rag/outputs/figures/` are gone. Every moved file was moved with `git mv`, so its history follows it.

### Code changes
1. `rag/src/retrieve.py` keeps only `K`, `M`, `neighbours_of` and `reference_aware`. The trial run is gone: the import of the 12 trial questions, `retrieve`, `print_checks`, `main` and `outputs/retrieval.csv`. `baseline` and `quantity_control` moved to `evaluation/src/evaluate.py`, with their bodies as they were. `compare_settings.py` gets them through `evaluate()` as before, and `demo/answer.py` imports `quantity_control` from `evaluate`.
2. `build_graph.py` no longer prints the precision. `print_precision` moved, as it was, to `evaluation/src/graph_recall.py`, which reads the edges from `../rag/outputs/references/edges.csv` and prints precision first, then recall.
3. The scripts that import from the system add it to the import path with two lines at the top, `import sys` and `sys.path.append("../rag/src")`. Every path to the system's files is a constant (`CHUNKS = "../rag/outputs/chunks.json"`, `EDGES = "../rag/outputs/references/edges.csv"`), and `load_graph` is called with `EDGES`, because its default path only works from inside `rag/`.
4. `evaluation/src/ask_model.py` holds `ask`, `load_api_key`, `read_prompt`, `section_block`, `squash` and `title`, with the two constants `ask` needs (`EFFORT`, `MAX_TOKENS`). They were taken out of `gold_sweep.py`. The five scripts import them from there. The scripts in `dataset/` and `demo/` add `src` to the import path the same way, since they run from inside `evaluation/` but sit in another folder. `gold_second_opinion.py` still imports what belongs to the answer key sweep itself (`DOCUMENTS`, `EVALUATOR_MODEL`, `EVALUATOR_SCHEMA`, `evaluator_message`) from `gold_sweep.py`, which sits next to it. `load_api_key` reads `../rag/.env`. `read_prompt` now takes the path of the prompt from `evaluation/`, since the prompts sit in three folders, and each script names its prompt files with a constant.
5. `draft_questions.py`: `kept_from_round2`, `reused_from_round1`, `ROUND1_CHECK`, `ROUND1`, `ROUND2_CHECK`, `ROUND2`, `ROUND2_LEFT_OUT` and `ROUND1_REUSED` are gone, and so are the two lines that called them when no `questions.csv` existed. The script now drafts the reference and the everyday questions and goes on from the `questions.csv` that exists. The questions whose `origin` in `roster.csv` says `round 1` or `round 2` were drafted by an earlier version of the script that is only in the git history.
6. The notebook works from inside `evaluation/`. Its first cell moves up from `notebooks/` as before. The two steps of the system run with `!cd ../rag && {python} src/...`, and the tables of the system are read from `../rag/outputs/`. Same steps in the same order. Its text says where each step lives, and section 3 is now "Precision and recall of the graph", since `graph_recall.py` prints both.
7. `.gitignore`: `rag/outputs/questions/section_answers/` became `evaluation/dataset/questions/section_answers/`, and the line for `section_answers_round2/` is gone. The index lines (`rag/outputs/*.faiss` and the others) stay, because the index belongs to the system.

### How each line of "Done when" was checked
- Before anything moved, `rag/outputs/` and `rag/data/` were copied to the scratch folder with a checksum of all 58 files (the saved section answers left out).
- From `rag/`: `python src/build_chunks.py` and `python src/build_graph.py` gave `chunks.json`, `part_stats.csv`, `long_sections.csv`, `footnotes.csv` and the four files of `references/` with the same checksums as at the start. 29 links, 25 explicit and 4 implicit.
- From `evaluation/`: `python src/graph_recall.py` printed precision 18 of 25 explicit (72.0%), 4 of 4 implicit, 22 of 29 in all (75.9%), none not checked, then 18 of 18 explicit and 4 of 12 implicit links in the graph, 14 references to a whole document, and 8 missed links. `outputs/missed_links.csv` has the same checksum. `evaluate.py` and `compare_settings.py` on `data/questions.csv` gave all six result files with the same checksums. `plot_results.py` and `plot_section_lengths.py` gave the three PDFs, and the three PNGs too, with the same checksums.
- `demo_answers.md` was written again from `demo/demo_answers.json` with no call, by calling `write_markdown` of `demo/answer.py` from a one-line Python command. Same checksum.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 2 minutes). All 63 files in `rag/outputs/`, `rag/data/` and `evaluation/` other than the notebook had the same checksums before and after. The notebook has no error or stderr output and no path of the machine. Its diff against the old notebook is only the lines listed above.
- At the end, every one of the 58 files of the first checksum is at its new path with the same bytes (44), or is one of the 14 files the plan says to delete.
- The scripts that call the model: all five, `ask_model.py` and the five scripts of `evaluation/src/` import with no error. A fake client (a script in the scratch folder that records every call and never reaches the API, with a dummy `.env`) ran each one on a scratch copy, once before the move and once after: `gold_sweep.py` on conduct-2 and conduct-25 (3 calls), `find_needed_sections.py` on q001 and q022 (332 calls), `gold_second_opinion.py` on rows 1 and 2 (2 calls), `draft_questions.py` (no call, since every topic has been tried), and `demo/answer.py` for q022 with the reference-aware search and q068 with the top 8 (1 call each). The calls (model, system prompt, message, answer form) are the same before and after, and so is every file the runs wrote. No real call was made, and `rag/.env` was not opened.
- `git status`: no stray file of the task. Two things are left that are not mine to settle: `rag/outputs/questions/section_answers_round2/` (below) and `paper/report/figures/`, which appeared during the task and is the main session's.
- A search of the files that will be tracked finds `round1`, `round2`, `trial_questions` and `baseline.csv` nowhere outside `docs/`. "round 1" and "round 2", with a space, are in the `origin` column of `roster.csv`, and also in the same column of `dataset/questions/candidates.csv` and `questions.csv`. Four notes in the `why_changed` column of `roster.csv` end with "same as Ezra checked in round 2" (q022, q026, q028, q029). They are data, so they stay.
- Black passes on `rag/src/` and all of `evaluation/`, the notebook too. No comments or docstrings. The one triple quote is the HTML template in `gold_sweep.py`.

### Differs from the plan
- `rag/outputs/questions/section_answers_round2/` (the saved answers of round 2, not tracked, 165 files, 2.1 MB) is still on disk. It is not on the delete list, so I did not delete it. Since `.gitignore` no longer names it, `git status` shows it as untracked. It is waiting for Ezra.
- `ask_model.py` also holds `squash` and `title`, besides the helpers the plan names, because `find_needed_sections.py` imports `squash` and `answer.py` imports `title` from `gold_sweep.py`.
- `read_prompt` takes a path, not a file name inside `prompts/`, since there is no `prompts/` folder any more.
- `demo/answer.py` adds both `../rag/src` and `src` to the import path in one line, since it imports from the system and from the evaluation.
- The Python of `rag/.venv` prints a warning about `sys.prefix` when it is called as `../rag/.venv/bin/python`. It does not when the environment is activated first, so `evaluation/README.md` says to activate it.
- `.env.example` still says "Needed only from T5." I did not change it, since the plan does not list it.

### Differs from the proposal
- Nothing. The proposal does not describe the layout of the repo.

## T10. Take Full-Hit Rate out of the code (2026-12-11)
- Before anything changed, `evaluation/outputs/` (15 files) and the notebook were copied to the scratch folder, with a checksum of every file.

### What was removed and where
All paths are from `evaluation/`.
- `src/evaluate.py`: the `full_hit` field of `score` and the `full_hit_rate` field of `summarize`. The other fields keep their names and their order.
- `src/compare_settings.py`: `full hit` is gone from the line it prints, which now gives recall, sections and tokens.
- `src/plot_results.py`: the `full_hit_rate` entry of `METRICS`. Recall is the only figure it draws now. `outputs/figures/full_hit_rate.pdf` and `.png` were deleted with `git rm`.
- `README.md`, line 3: it now says what the scripts report today. `compare_limits.py` makes the main comparison, reference-aware retrieval against cosine similarity search alone of the top k+m, for every configuration with k and m from 1 to 5, and reports Recall, Precision and F1 with the Wilcoxon signed-rank test on each question's F1. `evaluate.py` makes the earlier three-way comparison and reports Recall and the test on Recall, and `compare_settings.py` gives the same Recall for other values of k and m.
- `notebooks/results.ipynb`: the sentence "and a full hit means all of them did" is gone from section 4. The cell that showed `full_hit_rate.png` is deleted, since the file no longer exists and the notebook would stop there. Section 6 had "Figures" and "The two figures of the paper". It now has "Figure" and "The figure of Recall", since one figure is left and the report does not use it (below).
- The three result files lost their full hit column: `per_question.csv` (`full_hit`), `summary.csv` and `settings.csv` (`full_hit_rate`).

### How each line of "Done when" was checked
- The search. `git ls-files`, leaving out `docs/` and `paper/`, then a case-blind `grep` for `full_hit`, `full hit` and `full-hit`: no file matched, and no tracked file name has it either.
- The three result files. Each was read as rows and compared with its start copy after taking the column out of the copy: `per_question.csv` 151 rows, `summary.csv` 22 rows and `settings.csv` 34 rows, header row included. All three are equal: same rows, same values, same order.
- The other files. A new checksum of `outputs/` against the start: the only changes are the three files above and the two deleted figures. `tests.csv`, `missed_sections.csv`, `missed_counts.csv`, `limits.csv`, `sections_allowed.csv`, `recall.pdf`, `recall.png`, both `section_lengths` figures and `missed_links.csv` are the same.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 3 minutes). It has no error or stderr output and no path of the machine. All 31 files in `rag/outputs/`, `rag/data/`, `evaluation/outputs/`, `evaluation/data/` and `evaluation/demo/` have the same checksums before and after the run, and `git status` shows nothing changed in `rag/`. Its saved outputs were compared cell by cell with the old notebook: they differ only where the full hit was (the printout of `evaluate.py` and `compare_settings.py`, the two tables, the printout of `plot_results.py`) and in the loading speed shown by the progress bar.
- Black passes on the three scripts and the notebook (Black 26.12.0, from a throwaway venv in the scratch folder, as before). No comments or docstrings.
- No paid call was made.

### Leftovers of the old design, not touched
- `README.md`, the Run list: it does not name `compare_limits.py`, and it says `evaluate.py` writes every file in `outputs/results/` except `settings.csv`. `limits.csv` and `sections_allowed.csv` come from `compare_limits.py`.
- `compare_limits.py` still runs k and m each from 1 to 5, so `sections_allowed.csv` goes up to 10 sections allowed. Decision 60 stops the paper at 5.
- `evaluate.py` still makes the top 5 + 3 against top 8 comparison, the test on Recall and the missed-section analysis (dropped from the paper by decision 59). `compare_settings.py` is the side table of decision 47, which `compare_limits.py` replaced.
- `plot_results.py` draws only Recall from `summary.csv`, and the report does not include `recall.pdf`. With one entry left, the loop over `METRICS` could go.
- The notebook: the section on `compare_limits.py` has no number and sits between 5 and 6. It says "from 2 to 10", and it and section 5 use the older words "setting", "the system" and "plain search".

### Cleanup after the commit (Ezra's OK, Dec 11)
Done after `950740f`, from the list above:
- `README.md`, the Run list: step 2 now names the five files `evaluate.py` writes, and a new step 4 runs `compare_limits.py`, which writes the main comparison to `limits.csv` and `sections_allowed.csv`. The figure step is now step 5.
- The notebook: the section on `compare_limits.py` is now "6. Reference-aware retrieval against cosine similarity search alone". Figure and Demo answers are now 7 and 8. Its text and section 5 say "configuration" for "setting", "reference-aware retrieval" for "the system", and "cosine similarity search alone" for "plain search". So does the demo line, which said "the plain top 8". "The system in `rag/`" in the first two cells stays, since there it names the folder. Only text cells changed, so the saved outputs are as they were. The notebook is valid and Black passes.
- Still left, until Ezra decides whether the zip keeps them: the runs up to 10 sections allowed, the older comparison and the missed-section analysis in `evaluate.py`, `compare_settings.py`, and the Recall figure that the report does not use.

### Differs from the plan
- The plan names only the text sentence for the notebook. The cell that showed `full_hit_rate.png` and the heading and line of section 6 changed too, because the figure is deleted and the notebook has to run.

### Differs from the proposal
- Nothing new. The proposal's Full-Hit Rate is already dropped from the paper (decision 58, `docs/PROPOSAL-CHANGES.md`). This task brings the code in line.

## T11. New demo answers for q022 (2026-12-11)
- Before anything changed, every file in `evaluation/outputs/` and `rag/outputs/` (21 files, the index files left out) got a checksum, and the old demo files and the notebook were copied to the scratch folder.

### What changed in `answer.py`
All paths are from `evaluation/`.
- `demo/answer.py` sets its own `K = 4` and `M = 1` and no longer imports `K` from `retrieve.py` or `quantity_control` from `evaluate.py`.
- The two ways are `reference_aware`, labelled "Reference-aware retrieval (top 4 + 1 link)", which calls `reference_aware(ranking, outgoing, incoming, k=K, m=M)` with both directions, and `cosine`, labelled "Cosine similarity search alone (top 5)", which takes `ranking[: K + M]`, the same slice `compare_limits.py` uses. The command is `python demo/answer.py q022 reference_aware` or `python demo/answer.py q022 cosine`.
- The "added by a link" mark is placed from position K on, so it now uses K = 4.
- The header of `demo_answers.md` names the configuration from `K` and `M`. The rest of the script is unchanged.
- The old `demo_answers.json` and `demo_answers.md` were deleted with `git rm` (git keeps them), and the two new files hold only q022.
- `README.md`, line 36, and the demo text cell of the notebook (section 8) now describe the new demo in the paper's words.

### The sections each way returned
Before the paid calls, the retrieval alone was run for q022 ("the dean gave me a 2 week suspension, when does it actually take effect", needed conduct-18 and conduct-23). It matches the paper:
- Reference-aware retrieval, top 4 + 1 link: conduct-20, ash-18, conduct-23, conduct-25, then conduct-18 (Finality of Decision), added by a link.
- Cosine similarity search alone, top 5: the same four, then fraternity-I-3.

### The two answers
- Two calls to `claude-opus-5-5`, as `answer.py` printed them. Reference-aware retrieval: 4,214 input and 869 output tokens. Cosine similarity search alone: 4,547 input and 1,463 output tokens. No cache use. About $0.08 for both at the prices in the T2c entry.
- The answer from reference-aware retrieval says when the decision becomes final: a Dean's suspension of 30 days or less is final 15 days after the student receives it, or 15 days after the answer to a motion for reconsideration filed within 5 days (conduct-18). It then gives the rule on final exams: a suspension decided within 30 days before final exams takes effect the next semester, except for a graduating student, who is suspended at once (conduct-23). Its note says the sections give no exact start date once the decision is final.
- The answer from the top 5 gives the same rule on final exams, but it cannot say when the decision becomes final, and its note says so. It fills the gap with the fraternity rules (fraternity-I-3), which say a suspension takes effect at once when the decision is final, and adds that this holds only if the student's case falls under those rules.
- Each answer names only sections that were returned for its way: `answer.py` printed "none" for both.

### How each line of "Done when" was checked
- `demo/demo_answers.md` has q022 with two answers, and the sections listed are the ones above.
- Neither answer names a section that was not returned (above).
- Writing the Markdown again with no call: `python demo/answer.py` with no arguments stops with an error, because the script always makes a call. I did not add a way around it, as the brief says. The file was written again from `demo_answers.json` by calling `write_markdown` from a one-line Python command, as in T9, and it came out byte for byte the same.
- The 21 checksums of `evaluation/outputs/` and `rag/outputs/` are the same after the calls and after the notebook run.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 3 minutes). It has no error or stderr output and no path of the machine. Compared cell by cell with the copy from the start, it differs only in the demo text cell and in the cell that shows `demo_answers.md` (progress bars left out).
- Black passes on `answer.py` and the notebook (from a throwaway venv in the scratch folder, as before). No comments or docstrings.
- Two paid calls, no more.

### Differs from the plan
- The way of the top 5 is called `cosine` on the command line, which is short and plain.
- `git status` shows the two demo files as deleted in the index and new on disk, because `git rm` was followed by writing them again. A commit records them as changed.

### Differs from the proposal
- Nothing new. That the demo answers come from `claude-opus-5-5` is item 1 of the T7 entry, and the configurations of two to five sections come from decisions 58 to 60.

## T12. Demo answers for the beer in the dorm question (2026-12-11)
- Before anything changed, every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/` got a checksum (24 files, the index files included), and the old demo files, the notebook and `README.md` were copied to the scratch folder.

### What changed
All paths are from `evaluation/`.
- New file `demo/demo_questions.csv`, with the columns of `data/questions.csv` and one row: id `beer`, the question "me and my friends were drinking beer in the university dorm, is that okay?", no answer, needed conduct-2 and conduct-25, group multi-hop. The question has a comma, so it is in quotes, as in `questions.csv`. It is not in `data/questions.csv`.
- `demo/answer.py` sets `K = 3`, `M = 2` and reads its question from `demo/demo_questions.csv`.
- One more change in `answer.py`, outside the brief: the two labels had "top 4 + 1 link" and "top 5" typed in, and the header of `demo_answers.md` said "plus {M} link". At K = 3 and M = 2 these would have printed the wrong numbers, so the labels are now built from K and M ("Reference-aware retrieval (top 3 + 2 links)", "Cosine similarity search alone (top 5)") and the header says "links". The script did not break without it, but the file it writes would have been wrong.
- The old `demo_answers.json` and `demo_answers.md` were deleted with `git rm`. The new files hold only the beer question.
- `README.md` (the `demo/` line and the line of `answer.py` under the calls to the Claude API) and the demo text cell of the notebook (section 8) now describe the beer question, say it is not one of the 50 test questions, and name the two configurations in the paper's words: reference-aware retrieval at the top 3 plus two links, and the baseline, the top 5 sections by cosine similarity with no links.

### The sections each way returned
Before the paid calls, the retrieval alone was run for the beer question. It matches the brief:
- Reference-aware retrieval, top 3 + 2 links: fraternity-preamble, conduct-2 (Specific Misconduct), fraternity-I-1, then conduct-26 (Summary Actions) and conduct-25 (Sanctions), both added by a link.
- The baseline, top 5: the same first three, then academic-3 (Academic Load) and fraternity-I-3.

### The two answers
- Two calls to `claude-opus-5-5`, as `answer.py` printed them. Reference-aware retrieval: 6,715 input and 519 output tokens. The baseline: 4,688 input and 521 output tokens. No cache use. About $0.07 for both at the prices in the T2c entry.
- Both answers say no: drinking in the dorms and the space around them is misconduct under conduct-2, unless it is in a place the University has allowed, and being drunk anywhere on campus is misconduct too.
- Only the answer from reference-aware retrieval gives the penalty: suspension of 7 to 30 calendar days, expulsion the fourth time, and the parents are told of any disciplinary action (conduct-25). I checked this against the handbook: drinking is item (c) of Section 2, and item (c) of Section 25 gives these numbers.
- The answer from the baseline cannot give the penalty, and its note says so: "These sections do not say what penalty applies to drinking in the dorm." Both notes add that the sections do not say which places, if any, are allowed for drinking.
- Each answer names only sections that were returned for its way: `answer.py` printed "none" for both.

### How each line of "Done when" was checked
- `demo/demo_answers.md` has the beer question with two answers, and the sections listed are the ones above.
- Neither answer names a section that was not returned (above).
- The 24 checksums are the same after the calls and after the notebook run.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 3 minutes). It has no error or stderr output and no path of the machine. Compared cell by cell with the copy from the start, the text cell and the output of section 8 changed. Three cells that run the scripts differ only in how the progress bars and the Hugging Face warning were split; their printed results are the same.
- Black passes on `answer.py` and the notebook (from a throwaway venv in the scratch folder). No comments or docstrings.
- Not asked, but checked: `write_markdown` writes `demo_answers.md` again from `demo_answers.json` with no call, byte for byte the same.
- Two paid calls, no more.

### Differs from the plan
- The labels and the header of `answer.py`, above.
- `demo_answers.md` still says "cosine similarity search alone" in its header and in the label of the top 5, and the command name is `cosine`. The paper now says "the baseline". The brief kept the rest of the script as it was, so I did not change these. The file can be written again from the saved answers with no paid call if the wording should change.
- The main session's commit 7af1d10 ("Close settled proposal changes") also took in the deletion of the old q022 demo files, because `git rm` stages it. Nothing is lost, and the new files are not committed yet.

### Differs from the proposal
- Nothing new. The demo question is not one of the test questions, but the demo is not graded and the answers come from `claude-opus-5-5`, as in the T7 entry.

## T13. Demo answers for the reworded drinking question (2026-12-11)
- Before anything changed, every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/` got a checksum (24 files), and the demo files, the notebook and `README.md` were copied to the scratch folder.

### What changed
All paths are from `evaluation/`.
- `demo/demo_questions.csv` has one row: id `drinking`, the question "me and my friends were drinking in the university dorm, what happens if we get caught?", no answer, needed conduct-2 and conduct-25, group multi-hop.
- `demo/answer.py` sets `K = 2` and `M = 3`. The way `cosine` is now `baseline`, with the label "Baseline (top 5)". The header of `demo_answers.md` now says "once from the baseline, the top 5 sections by cosine similarity with no links". Its second sentence also said "cosine similarity search alone", so it now reads "The first 2 sections of reference-aware retrieval are also the first 2 of the baseline."
- The T12 `demo_answers.json` and `demo_answers.md` were deleted with `git rm`. The new files hold only the drinking question.
- `README.md` (the `demo/` line and the `answer.py` command) and the demo text cell of the notebook (section 8) now name the drinking question, the top 2 plus three links, and the command `python demo/answer.py drinking <reference_aware or baseline>`.

### The sections each way returned
Before the paid calls, the retrieval alone was run. It matches the brief:
- Reference-aware retrieval, top 2 + 3 links: conduct-2 (Specific Misconduct), fraternity-I-1, then fraternity-I-2, conduct-26 (Summary Actions) and conduct-25 (Sanctions), all three added by a link.
- The baseline, top 5: conduct-2, fraternity-I-1, fraternity-I-3, fraternity-III-2 (Formal Charge) and hazing-9.
- By similarity, conduct-2 is 1st, fraternity-I-2 8th, conduct-26 9th and conduct-25 10th, as in the plan.

### The two answers
- Two calls to `claude-opus-5-5`, as `answer.py` printed them. Reference-aware retrieval: 6,441 input and 635 output tokens. The baseline: 4,909 input and 468 output tokens. No cache use. About $0.07 for both at the prices in the T2c entry.
- Both answers say that drinking in the dorms and the space around them is misconduct under conduct-2, unless it is in a place the University allows, and that being drunk anywhere on campus is misconduct too.
- Only the answer from reference-aware retrieval gives the penalty: suspension of 7 to 30 calendar days, expulsion the fourth time, and the parents are told of any disciplinary action (conduct-25). It also adds that if the drinking turns into a disturbance on campus, that is a separate misconduct with 15 to 45 days of suspension and expulsion the third time. I checked all of these against the handbook: drinking is item (c) of Section 2 and its penalty is item (c) of Section 25; the disturbance is item (g) of both; the report to the parents is item (o) of Section 25.
- The answer from the baseline cannot give the penalty, and its note says so: "These sections do not say what penalty applies to drinking in a dorm, such as a warning, suspension, or expulsion." The three fraternity and hazing sections it got add nothing to the answer.
- Each answer names only sections that were returned for its way: `answer.py` printed "none" for both.

### How each line of "Done when" was checked
- `demo/demo_answers.md` has the drinking question with two answers, and the sections listed are the ones above.
- Neither answer names a section that was not returned (above).
- The 24 checksums are the same after the calls and after the notebook run.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 3 minutes). It has no error or stderr output and no path of the machine, and section 8 shows the new `demo_answers.md`. Compared cell by cell with the copy from the start, only the demo text cell changed, plus three cells that run the scripts, which differ only in how the progress bars were split; their printed results are the same.
- Black passes on `answer.py` and the notebook. No comments or docstrings.
- `write_markdown` writes `demo_answers.md` again from `demo_answers.json` with no call, byte for byte the same.
- Two paid calls, no more.

### Differs from the plan
- The second sentence of the header, above. The brief named only the first "cosine similarity search alone", but decision 64 says the phrase becomes "the baseline" in the demo files.
- Not changed, outside the demo: line 3 of `README.md` still says "against cosine similarity search alone of the top k+m sections" for the main comparison. The main session may want "the baseline" there too.
- For Section 3.5: the extra penalty for a disturbance is the model reading a little past the question ("if drinking leads to ..."). It is right by the handbook and marked as a condition, but the paper may want to mention only the 7 to 30 days.

### Differs from the proposal
- Nothing new. The demo question is not a test question, as in the T12 entry.

## Demo script for the live presentation (Dec 11)

`rag/src/ask.py` answers the demo question of the paper, the one about drinking in the dorm, twice with `claude-opus-5-5`: once from the baseline (top k+m) and once from reference-aware retrieval (top k plus up to m links), at the top 2 + 3 links against the top 5, as in Section 3.5 of the paper. It prints the sections each way returned, the ones added by a link on their own line, and the answer. The prompt is two sentences: answer using only these sections, and say so if the answer is not in them. It saves nothing and is only for the live demo, not for any result. Run from inside `rag/`: `.venv/bin/python src/ask.py`.

Checked on the dorm drinking question. The baseline answer finds the rule in conduct-2 but says the penalty is not in its sections. The reference-aware answer gets conduct-25 and conduct-26 from links and gives the penalty, 7 to 30 days of suspension and expulsion the fourth time. Two calls per question.

## T14. Take out the code the paper does not use (2026-12-11)
- Before anything changed, `evaluation/outputs/` was copied to the scratch folder, and every file in `evaluation/outputs/`, `evaluation/data/` and `rag/outputs/` got a checksum (24 files).

### The number map
Every number in Sections 2 and 3 and the Discussion of `paper/report/main.tex` that comes from `evaluation/outputs/` or `evaluation/src/`, and where it comes from now. "Recomputed" means I worked it out again from the kept code after the change and got the paper's number.
- Tables 3 to 9: `outputs/results/limits.csv` from `compare_limits.py`. The baseline rows are its `plain_` columns, the other rows its `system_` columns. Group `all` with direction both, outgoing and incoming gives Tables 3, 8 and 9. Groups `single-hop`, `link in the graph`, `link not in the graph` and `multi-hop with no link` give Tables 4 to 7. A script in the scratch folder read all seven tables out of `main.tex` and compared them with the new `limits.csv`: 490 cells, none differ.
- "10 configurations" (2.6): `compare_limits.py`, every k and m with k+m from 2 to 5.
- The 7 questions linked in the graph, the 3 not in the graph and the 15 with no link (2.7, and the Discussion): `prepare`, `describe_link` and `groups_of` in `compare_limits.py`, from `data/gold_references.csv` and the graph. They are the `questions` column of `limits.csv`. The split of the 10 into 4 explicit and 6 implicit is from the T5 work in `dataset/questions/`, not from `evaluation/src/`.
- Table 2, the 7 wrong links, and the 18 of 18 and 4 of 12: the printout of `graph_recall.py`, which this task did not touch. The 8 missed links are in `outputs/missed_links.csv`, which is the same as at the start. The split into 4, 2 and 2 was done by hand by the main session from that file.
- "28 of the 50 questions" had no link for the top 1 (3.2): `limits.csv`, top 1 + 1 link returns 1.44 sections on average, so 22 got a link and 28 did not. Recomputed: 28.
- "higher on 21 questions, lower on 2 and the same on 27", "Recall was higher on only 3 questions and lower on 2" (3.2, the top 3 + 1 link against the top 4): no file has them. `limits.csv` has 23 questions whose F1 differed (21 + 2). Recomputed with `measures` and `reference_aware`: 21, 2, 27 and 3, 2.
- "rose on 15 questions and fell on 2" (3.3, single-hop, the top 3 + 2 links against the top 5): `limits.csv` has 17 differing. Recomputed: 15 and 2.
- "the F1 changed on only 4 or 5 of them" (4.2, the 7 linked questions): the `questions_differing` column of `limits.csv`. It is 4 or 5 at the top 2 + 1 (5), top 3 + 1 (4), top 4 + 1 (4) and top 3 + 2 links (5), but 6 at the top 1 + 1, top 2 + 2 and top 2 + 3 links, and 7 at the top 1 + 2, 1 + 3 and 1 + 4 links. The files did not change, so this was already true before the task. A rewording is proposed below.
- "2 of the 30 comparisons" between the directions (3.4), and the test between directions named in 2.8: the main session ran them by hand on Dec 11, and no script made them. Since Ezra's answers below, `compare_limits.py` runs this test and writes `outputs/results/directions.csv`. Recomputed with `signed_rank_test` of `compare_limits.py`: 30 comparisons, two below 0.05, the top 3 + 1 link outgoing against incoming (p 0.0319) and the top 3 + 2 links outgoing against both (p 0.0085). Both favour the outgoing links, as the paper says.
- "at most 0.06 in Recall and 0.03 in F1" between the directions (3.4): `limits.csv`, group `all`. The largest gaps are 0.06 and 0.033.
- 3.44, 3.58 and 3.88 sections (4.2): `limits.csv`, `system_sections` of the top 3 + 2 links, outgoing, incoming and both.
- The UP Privacy Notice in the top 5 for 10 of the 50 questions and needed by none (4.5): until this task it was in `per_question.csv` (the `returned` column of the top 5), which is now deleted. The number still comes from kept code: the top 5 is `rankings[q][:5]` from `prepare`, the same list as the baseline at five sections allowed. Recomputed: 10, and needed by 0. No kept file writes it.
- Numbers outside this task's files, left as they were: Table 1, the 165 chunks and the 21 long sections (`rag/outputs/`); 37 of 165 sections with a link (`rag/outputs/references/section_degrees.csv`, counted again: 37); 30 of 165 sections that make a reference and 21 to a specific section (`data/gold_references.csv`, counted again: 30 and 21); the questions and the drafting counts (`dataset/questions/`); Section 2 1st and Section 25 10th in the demo (the main session's check, NOTES.md).

### What was removed, and why the paper does not use it
All paths are from `evaluation/`. Every file was removed with `git rm`.
- `src/evaluate.py`. It made the older three-way comparison (top 5, top 5 plus up to 3 links, top 8), the test on Recall and the missed-section analysis, which decision 59 dropped from the paper. The functions that `compare_limits.py` and `demo/answer.py` use (`write_csv`, `load_questions`, `load_answer_key_links`, `graph_pairs`, `describe_link`, `groups_of`, `prepare`, `signed_rank_test`) moved into `compare_limits.py` with their bodies as they were, except for three changes. `prepare` returns only the questions, the rankings and the graph, since the token counts and the answer key links it also returned were used only by the old comparison. `write_csv` loses its `fields` argument, which only the missed-section file used. `yes_no` is written out in its one remaining use in `describe_link`. Moving them leaves less code than keeping a trimmed `evaluate.py`, whose name would no longer say what it does. `demo/answer.py` now imports `load_questions` from `compare_limits`.
- `src/compare_settings.py`: the side table of other k and m (decision 47), which `compare_limits.py` replaced.
- `src/plot_results.py`, `outputs/figures/recall.pdf` and `.png`: the Recall figure of the three-way comparison. The report does not include it.
- `outputs/results/per_question.csv`, `summary.csv`, `tests.csv`, `missed_sections.csv`, `missed_counts.csv` (from `evaluate.py`) and `settings.csv` (from `compare_settings.py`): no kept script writes them.
- `src/compare_limits.py` now runs only the configurations with k+m from 2 to 5 (decision 60). `STARTS` and `LIMITS` became one constant, `MOST_SECTIONS = 5`. The loops keep their order (direction, then m, then k), so the rows that stay keep their order.
- The notebook lost its sections 4 (three ways of searching), 5 (other k and m) and 7 (Recall figure). Section 6 is now "4. Reference-aware retrieval against the baseline", and the demo is section 5. The text of the new section 4 was rewritten in the paper's words, says that every configuration from 2 to 5 sections allowed is run, and says the baseline is the row marked "(plain)" in the table.
- `README.md`: the first paragraph says only what `compare_limits.py` does, in the paper's words, and the Run list has three steps: `graph_recall.py`, `compare_limits.py`, `plot_section_lengths.py`.

### How each line of "Done when" was checked
- The rows. `limits.csv` had 450 rows and has 180, and `sections_allowed.csv` had 204 rows and has 84. A script in the scratch folder took the old rows with k+m from 2 to 5 and compared them with the new files: both equal, with the same header, the same values and the same order. The ten lines `compare_limits.py` prints are the ten rows of Table 3.
- The number map: above, each with the kept script or file it comes from.
- `evaluation/data/` and `rag/outputs/` have the same checksums as at the start. In `evaluation/outputs/` the only changes are the eight deleted files and the two rewritten files of `compare_limits.py`. `missed_links.csv` and both `section_lengths` figures are the same.
- No kept file names a removed script or output. A case-blind search of the tracked files outside `docs/` and `paper/` for `evaluate.py`, `from evaluate`, `compare_settings`, `plot_results`, the eight output names and `quantity_control` or "quantity control" finds only `CLAUDE.md`, which names "quantity control" as the third condition of the proposal. No kept code calls `baseline`, `quantity_control`, `summarize`, `run_tests`, `missed_sections`, `count_missed`, `print_table` or `link_kind`.
- The notebook ran from top to bottom on a fresh kernel with no error (`jupyter nbconvert --to notebook --execute --inplace`, about 3 minutes). It has no error or stderr output and no path of the machine. The run changed no file in `evaluation/outputs/`, `evaluation/data/` or `rag/outputs/`.
- `demo/answer.py` imports with no error, and `write_markdown` writes `demo_answers.md` again from `demo_answers.json`, byte for byte the same.
- Black 26.12.0 passes on `compare_limits.py`, `answer.py` and the notebook (from a throwaway venv in the scratch folder). No comments or docstrings.
- No paid call was made.

### After Ezra's answers (Dec 11)
Ezra took the three recommendations of the first report.
- The test between the three directions is now in the code. `compare_limits.py` has a new function, `direction_rows`, which compares the F1 of each question for every pair of directions (both and outgoing, both and incoming, outgoing and incoming) at each of the 10 configurations, over the 50 questions, with the same `signed_rank_test`. It writes `outputs/results/directions.csv` with one row per comparison: the configuration, the two directions, the average F1 of each, the number of questions whose F1 differed, and the p-value. Two of the 30 are below 0.05, the ones above. To feed it, `main` keeps the scores of every direction and configuration in one dict, `scored`, keyed by direction, k and m, and `plain_row` reads the baseline from it. The baseline does not depend on the direction, so it gives the same rows: `limits.csv` and `sections_allowed.csv` are byte for byte the same as before this change.
- The notebook's section 4 has one more sentence and a cell that shows `directions.csv`, and step 2 of `README.md` names the file. The notebook ran again from top to bottom on a fresh kernel with no error or stderr output and no path of the machine. `evaluation/data/` and `rag/outputs/` still have the checksums of the start. Black passes.
- "the F1 changed on only 4 or 5 of them" in 4.2 is to be reworded so it names the configurations. I did not edit `main.tex`, because the main session had uncommitted changes in it while this task ran, and a task session does not write the report. The sentence I propose, which fits the paragraph around it: "On these 7 questions the gain was large at most configurations but not significant, because the F1 changed on only a few of them: with one link added to the top 3 or the top 4, it changed on 4 of the 7." The next sentence, on Laksono and Rijati, stays as it is.
- `system` and `plain` stay in the column names and rows of the result files. The notebook is the only place that shows them, and it says which row is the baseline.

### Noticed, not touched
- The counts per question in 3.2 and 3.3 (21, 2, 27; 3, 2; 15, 2) and the Privacy Notice count in 4.5 come out of the kept code, but no file holds them.
- `README.md` and the notebook's section 3 still say "answer key" for `data/gold_references.csv`, which the paper calls the full reference list. The folder `dataset/answer_key/` has the same name.
- Another session moved `evaluation/demo/ask.py` to `rag/src/ask.py` while this task ran (commit `060d57c`, which also took in the first version of this entry) and changed its note above. I did not touch either.

### Differs from the plan
- `evaluate.py` is deleted and its kept functions are in `compare_limits.py`. The plan allows either way.
- The notebook's new section 4 has one more sentence than the plan names, saying that the baseline is the row marked "(plain)", since the table it shows uses that word.
- `compare_limits.py` writes a third file, `directions.csv`, which the plan does not name (Ezra's answer above).

### Differs from the proposal
- Nothing new. The three-way comparison and the side table of other k and m were already dropped from the paper by decisions 58 to 60.
