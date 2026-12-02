# Your task: judge one record

The message from the user gives you one quote, the section it was taken from, and one target. The target is a section with its text, or the name of a whole document. Decide whether the quote is a reference to that target. Judge only from the texts you are given.

Give your answer in this form:

```json
{"is_reference": true, "target": "right", "label": "explicit", "reason": "..."}
```

| Field | What goes in it |
|---|---|
| `is_reference` | `true` if the quote, read inside its section, is a reference as defined above. `false` if it is not |
| `target` | `right` if the quote points to the target you were given. `wrong` if it points to another section. `unsure` if you cannot tell. `none` when `is_reference` is `false` |
| `label` | `explicit`, `implicit` or `term`, as defined above. `none` when `is_reference` is `false` |
| `reason` | One or two sentences that say why |

How to judge the target:
- Explicit: the target is right when the number or the position in the quote leads to that section. Do not change your answer because the section seems to be about something else. Say so in the reason.
- Implicit and term: the target is right only when the target section really is about the rule, topic or term that the quote names. Read the target section and check.
- A whole document as target: it is right when the quote names that document and no single section of it.
