# Your task: read one section

Below is every section of the handbook, with its id, its page and its text. The message from the user names one of these sections. Find every reference in that one section. Do not list references that you see in other sections.

Read the section sentence by sentence. Many sections have no references at all. An empty list is then the correct answer.

Give your answer in this form:

```json
{"records": [{"quote": "...", "target_id": "...", "label": "...", "note": ""}]}
```

| Field | What goes in it |
|---|---|
| `quote` | The words of the section that show the reference, copied exactly |
| `target_id` | The id of the section pointed to, or a whole document (`conduct`, `ash`, `fraternity` or `hazing`), or `unknown` |
| `label` | `explicit`, `implicit` or `term` |
| `note` | Leave it empty. Write one short sentence only when the target is `unknown` or when you are not sure the item is a reference |

Rules for the quote:
- Copy it letter for letter from the section. Do not fix spelling, do not leave words out, and do not put "..." inside it.
- Take the smallest piece of the sentence that still shows the pointing words and what they point to. For a term, take the clause that uses the term.
- Never more than one sentence, and never more than 300 characters.

Rules for the target:
- Use only an id that is in the list of sections. Never write an id that is not there.
- Open the section you picked and check that it is the right one before you answer.
- If you cannot find the section, write `unknown`. Do not guess.
- Give one record for each target. A sentence that points to two sections gives two records with the same quote.

When you are not sure whether something is a reference, list it and say what your doubt is in the note.

Do not explain your records. The note is only for a doubt.
