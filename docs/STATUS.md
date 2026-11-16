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
