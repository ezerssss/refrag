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
