# What counts as a reference

Draft by the main session, Nov 19. Ezra checks and edits this before it is used.

This file is the instruction text for the gold list sweep. A reader model gets it with one section of the handbook and lists the references in that section. An evaluator model gets it with one listed reference and judges it. The same text can later be used in the paper to say what a reference is in this study.

All examples are real sentences from the handbook. Section ids like `conduct-25` exist only for the conduct rules so far. Where an id does not exist yet, the example names the section by its heading. The ids are filled in after chunking is done.

## 1. The definition

A reference is a place in one section of the handbook that sends the reader to another section of the handbook. The reader needs that other section to fully understand the rule.

Each reference has:
- a source: the section where the text appears,
- a quote: the exact words that point,
- a target: the section being pointed to,
- a label: explicit, implicit or term.

Both the source and the target must be sections in the three parts used in this study: Academic Information, Support Services and Facilities, and University Policies and Guidelines for Students.

## 2. The three labels

### Explicit

The text gives a section number, a rule number or a page number, or it points by position ("the preceding rule").

Clean example:
- Source: `conduct-25` (Sanctions)
- Quote: "Any student found guilty of the misconduct defined in Section 2 (a) shall be penalized with suspension for not less than one (1) year."
- Target: `conduct-2` (Specific Misconduct)
- Why: it gives a section number. A number with no rule set named means the same rule set as the source.

Clean example, by position:
- Source: the rule on Dismissal in Academic Information
- Quote: "Any student on probation in accordance with the preceding rule who again fails in 50% or more of the total number of units..."
- Target: the rule right before it, on Probation
- Why: "the preceding rule" has no number, but its position tells exactly which rule is meant.

Clean example, another rule set:
- Source: the UPV Guidelines on student organizations
- Quote: "Additional requirements for recognition, such as the submission of recent pictures, are pursuant to Rule VI, Section 5 of the Revised Rules and Regulations Governing Fraternities, Sororities and Other Student Organizations"
- Target: Rule VI, Section 5 of the fraternity rules
- Why: it names the rule set, so the target is in that rule set, not in the source's own.

Unclear example:
- Source: `conduct-25` (Sanctions)
- Quote: "withdrawal of registration privileges (Sec. 20), permanent disqualification from enrollment, (Sec. 18)"
- Target: `conduct-20` and `conduct-18`, one record for each
- Why it is unclear: the numbers are clear, but Section 18 is headed "Finality of Decision" and Section 20 "Action by the President or the Chancellor". The reader lists both. The evaluator checks if the target section really is about the thing named.

Unclear example:
- Source: `conduct-26` (Summary Actions)
- Quote: "Notwithstanding the provisions of the fore-going sections, a Dean may proceed summarily against a student"
- Why it is unclear: it points by position, but to all the sections before it and not to one. The reader lists it with the target "unknown" and a note.

Wrong example:
- Quote: "in accordance with the conditions stipulated in Section 188 of the Republic Act No. 8293"
- Why it is not a reference: Section 188 belongs to a law outside the handbook. See part 3.

### Implicit

The text has a pointing phrase and names a rule or a topic, with no number. Pointing phrases are words like "in accordance with", "under", "as provided in", "allowed by", "pursuant to" and "the rules on".

Clean example:
- Source: the rule on permanent disqualification in Academic Information
- Quote: "Any student who was dropped in accordance with the rules on Dismissal and again fails..."
- Target: the rule headed "Dismissal"
- Why: "in accordance with the rules on" points, and "Dismissal" names the rule.

Clean example:
- Source: the rule on cross-registration in Academic Information
- Quote: "shall not exceed the maximum allowed by the rules on academic load"
- Target: the rule on academic load
- Why: "allowed by the rules on" points, and "academic load" names the topic.

Unclear example:
- Source: `conduct-3`
- Quote: "subject to the written approval of the President or Chancellor and to the rules on circularization and date of effectivity, as herein provided"
- Target: `conduct-28`
- Why it is unclear: Section 28 is the one about circularization and the date the rules take effect, but it has no heading. The target can only be found by reading it.

Unclear example:
- Source: Section 9 of the rules on RA 8049 (hazing)
- Quote: "shall be penalized under the Revised Rules and Regulations Governing Fraternities, Sororities and other Student Organizations"
- Why it is unclear: it points to a whole rule set and not to one section. The reader lists it with the rule set as the target and a note that says "whole rule set".

Wrong example:
- Quote: "Admission is subject to availability of slots and must have the approval of the Dean of the unit concerned."
- Why it is not a reference: "subject to" looks like a pointing phrase, but "availability of slots" is a condition, not a rule or a section.

### Term

The text only uses a term that another section explains. Nothing points to that section. Term mentions are not counted as references in this study (decision 15 in the plan). They are listed so they can be counted.

Clean example:
- Source: the rule on studying abroad in Academic Information
- Quote: "then they may apply for leave of absence (LOA) from the University"
- Target: the rule on leave of absence
- Why: leave of absence has its own rule, but this sentence has no pointing phrase.

Unclear example:
- Quote: "Any student on probation ... shall be dropped from the rolls"
- Why it is unclear: "on probation" uses a term that has its own rule. But in this sentence it comes with "in accordance with the preceding rule", which already makes it an explicit reference. Do not list the same words twice. The stronger label wins: explicit, then implicit, then term.

Wrong example:
- Quote: "The program is subject to availability of funds."
- Why it is not a term mention: "funds" is an ordinary word. No section explains it.

## 3. What is not a reference

Do not list these:
- A section number of a law or document outside the handbook. Examples: "Section 188 of the Republic Act No. 8293", "Sec. 9 of RA 9500", "As recorded on page 6 of the minutes of the 946th BOR meeting".
- A notice that a rule was approved or amended at a meeting. Example: "[As amended at the 1051st BOR Meeting on 25 June 1992]".
- A pointer to another part of the same section. Example: a sentence in Section 25 that says "as provided in paragraph (a) above" and means Section 25 (a).
- A condition that only looks like a pointing phrase. Example: "subject to availability of slots".

## 4. Instructions for the reader

You get this file, the list of all section ids with their headings, and the text of one section.

- List everything that might be a reference. When you are not sure, list it and say why in the note. A second model checks every item, so a wrong item costs little. A missed item is never seen by anyone.
- Give one record per target. "Sections 3 and 4" gives two records.
- Copy the quote exactly from the section. Do not fix or shorten words inside it.
- Pick the target from the list of section ids. If you cannot find it in the list, write "unknown" and say in the note what you think it is.
- If the section has no references, return an empty list.

Each record has these fields:

| Field | What goes in it |
|---|---|
| `source_id` | The id of the section you were given |
| `quote` | The exact words that point, with enough of the sentence to make sense |
| `target_id` | The id of the section pointed to, a rule set name, or "unknown" |
| `label` | `explicit`, `implicit` or `term` |
| `note` | Empty, or one short sentence when something is unclear |

## 5. Instructions for the evaluator

You get this file, one record from the reader, the full text of the source section, and the full text of the target section.

Give one verdict:

| Verdict | When |
|---|---|
| `correct` | The quote is in the source, it points to the target, and the label is right |
| `wrong_target` | It is a reference, but to a different section. Name the right one if you can |
| `wrong_label` | The source and target are right but the label is not. Give the right label |
| `not_a_reference` | It falls under part 3, or the quote does not point anywhere |
| `unsure` | You cannot tell from the two sections |

Always give one or two sentences of reason. Check that the quote really appears in the source section. If it does not, the verdict is `not_a_reference` and the reason says so.

## 6. Choices in this draft that Ezra should check

These were picked by the main session to make the draft complete. Change any of them.

1. A pointer inside the same section is not listed (part 3). The reference graph links sections, so it has no use for these.
2. A reference to a whole rule set is listed, with the rule set as the target. What to do with these later is still open decision 9 in the plan.
3. A page reference inside the handbook, like "Please see the Updated List of Requirements on page 126", is listed as explicit. The target is the section on that page.
4. When the same words fit two labels, only the stronger one is listed: explicit, then implicit, then term.
5. Notices of approval or amendment are not listed.
6. The reader lists term mentions too, even though they are not counted as references. This gives the count for the paper. The evaluator judges them too (Ezra's decision, Nov 19).
