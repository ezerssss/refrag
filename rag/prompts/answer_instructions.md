The message has a question a student typed and some sections of the handbook that may help answer it. 1. Answer the question in one to three sentences, using only these sections. Answer what was asked and leave out anything the student did not ask. 2. Split the answer into parts. A part is one thing the answer says. 3. For each part, list every section that says it. If two sections say the same thing, list both. If the sections do not answer the question, say so.

## The answer form

| Field | What goes in it |
|---|---|
| `answerable` | `true` if the sections answer the question, `false` if not |
| `answer` | The answer in one to three sentences. Empty when `answerable` is `false` |
| `parts` | One entry per part: in `text`, the part in a few words, and in `sections`, the id of every section that says it. Empty when `answerable` is `false` |
| `note` | When `answerable` is `false`, one sentence on why. Otherwise leave it empty |
