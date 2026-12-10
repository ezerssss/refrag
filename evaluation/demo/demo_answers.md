# Demo answers

Written by claude-opus-5-5, once from the sections that reference-aware retrieval returned at the top 2 plus 3 links, both directions, and once from the baseline, the top 5 sections by cosine similarity with no links. The first 2 sections of reference-aware retrieval are also the first 2 of the baseline. The answers are not graded.

## drinking: me and my friends were drinking in the university dorm, what happens if we get caught?

Group: multi-hop. Needed sections: conduct-2, conduct-25.

### Reference-aware retrieval (top 2 + 3 links)

Sections returned:

- conduct-2 (Specific Misconduct), needed
- fraternity-I-1 (Rule I - Actionable Misconduct and Penalties)
- fraternity-I-2 (Rule I - Actionable Misconduct and Penalties), added by a link
- conduct-26 (Summary Actions), added by a link
- conduct-25 (Sanctions), needed, added by a link

Answer:

- Drinking alcoholic beverages inside dormitories and their immediate premises is a specific misconduct that can lead to disciplinary action, unless it happens in a place the University expressly allows. Drunken behavior anywhere on University premises is also covered. [conduct-2]
- A student found guilty of this misconduct is suspended for at least 7 calendar days and at most 30 calendar days. [conduct-25]
- A student found guilty of this misconduct for the fourth time is expelled. [conduct-25]
- Any disciplinary action taken against a student is reported to the student's parents or guardians. [conduct-25]
- If drinking leads to disorder, tumult, breach of peace, or serious disturbance on University premises, that is a separate misconduct. Its penalty is suspension of 15 to 45 calendar days, and a third offense means expulsion. [conduct-2, conduct-25]

Not in these sections: These sections do not say whether the dormitory itself has its own penalties, such as losing your dorm slot or being removed from housing. They also do not say whether being caught as a group changes the penalty for each person.

### Baseline (top 5)

Sections returned:

- conduct-2 (Specific Misconduct), needed
- fraternity-I-1 (Rule I - Actionable Misconduct and Penalties)
- fraternity-I-3 (Rule I - Actionable Misconduct and Penalties)
- fraternity-III-2 (Rule III - Formal Charge)
- hazing-9 (Rule II - Actionable Misconduct and Penalties / Hazing resulting in injuries, penalized)

Answer:

- Drinking alcoholic beverages inside dormitories and their immediate premises is listed as a specific misconduct for which a student can face disciplinary action. [conduct-2]
- The only exception is drinking in places the University has expressly allowed. [conduct-2]
- Drunken behavior anywhere within University premises is also listed as misconduct subject to disciplinary action. [conduct-2]

Not in these sections: These sections do not say what penalty applies to drinking in a dorm, such as a warning, suspension, or expulsion. They also do not describe what happens after a student is caught, such as how a case is filed or investigated. They do not say whether the University allows drinking anywhere in your particular dorm.
