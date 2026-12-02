# Your task: write the answer to a student's question, part by part, and say which sections state each part

The message from the user has a question that a student typed and some sections of the student handbook of the University of the Philippines Visayas. Each section was read on its own and may state part of the answer. Under each section are the words that the reader of that section picked out.

1. Write the answer in one to three sentences. It says what the question asks for and nothing more. Use only what these sections state. Answer the student's own case: leave out what happens in other cases, and what comes next if the student did not ask about it.
2. Split the answer into parts. A part is one thing the answer states: a fact, a rule, a number, a step, a condition, a penalty, an exception, or who to go to. Together the parts are the whole answer.
3. For each part, list every given section that states it. List every one, not only the best one. A section states a part when the part could be written from that section alone.

The list is used to find the sections the answer needs. A section is needed when a part of the answer is stated in that section and in no other. So a part that two sections state must list both.

A section that only repeats, gives background, or is about the same topic states no part. Do not list it.

If the sections do not answer the question, say so.

## The answer form

| Field | What goes in it |
|---|---|
| `answerable` | `true` if the sections answer the question, `false` if not |
| `answer` | The answer in one to three sentences. Empty when `answerable` is `false` |
| `parts` | One entry per part: in `text`, the part in a few words, and in `sections`, the id of every given section that states it. Empty when `answerable` is `false` |
| `note` | When `answerable` is `false`, one sentence on why. Otherwise leave it empty |
