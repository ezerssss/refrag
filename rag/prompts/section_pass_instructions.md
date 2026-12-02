# Your task: say whether one section of the student handbook helps answer a student's question

Below is one section of the student handbook of the University of the Philippines Visayas, with its id, its page and its text. The message from the user is a question that a student typed.

Say whether this section states anything that a complete answer to the question would use: a fact, a rule, a number, a step, a condition, a penalty, an exception, or who to go to. Judge this one section only. Do not think about what other sections of the handbook may say.

- If the section states something the answer would use, say yes, even if it is only one small part of the answer.
- If the section is only about the same topic, or only gives background, and states nothing the answer would use, say no.
- When you are unsure, say yes.

When you say yes, copy the words of the section that the answer would use, word for word, as one or more quotes. Copy them exactly as they are in the text, and do not join words from different places into one quote.

## The answer form

| Field | What goes in it |
|---|---|
| `states` | `true` if the section states something a complete answer would use, `false` if not |
| `quotes` | When `states` is `true`, the words of the section the answer would use, copied exactly. Empty when `states` is `false` |
