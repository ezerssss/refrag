import pymupdf

# PDF index = printed page + 4. Index 84 is printed page 80, where the conduct rules start.
print(pymupdf.open("data/upv-student-handbook-for-ay-2024-2025.pdf")[84].get_text())
