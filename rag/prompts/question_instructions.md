# Your task: write one test question for a search over the student handbook

Below is every section of the student handbook of the University of the Philippines Visayas, with its id, its page and its text. A study tests a search program that gets handbook sections for a student's question. You write the questions it is tested with.

The message from the user says which task to do and gives you one or two sections. You write one question a student would ask, the answer to it, and what each needed section adds to the answer. If no natural question fits the task, say so. That is a correct answer, and a forced question is worse than none.

## What a natural question is

- Written in the first person, the way a student would type it in a chat.
- Everyday words, not the wording of the handbook.
- No section numbers and no document names.
- Written before any search is run on it. No question is dropped or reworded because of how a search did on it.

## How students type their questions

Studies of real student questions found them short and loose, and found that questions written by a model from the documents come out about twice as long and more complete. Write like the students, not like the model.

- Keep it short. One sentence, and usually under 15 words. In one study, the questions students wrote for a faculty chatbot were about 7 words on average.
- Ask about your own case. Say what happened to you or what you want to do, and ask what it means for you. Do not ask for the rule itself.
- Say only what a student would know. A student does not know how the handbook is split up, which office or body decides a matter, or the words the handbook uses for things. Use the words a student would use for the same thing.
- It may be loose: all lowercase, no apostrophe, no question mark, short forms like "im", "whats", "sem" or "u". Do not add spelling mistakes on purpose.
- Write in English.

These are real questions from students, from those studies. They are about other things, and they show only the style: "how do i run main.py", "whats in part g?", "im not sure can you just tell me", "Session end date?".

## Which sections are needed

Every question has one written answer of one to three sentences that says what the question asks for and nothing more.

A section is needed when a part of that answer is stated in that section and in no other. The test: cover the section. If the answer can no longer be written from the handbook, the section is needed.

A section that only repeats, gives background, or is about the same topic is not needed.

Check the whole handbook, not only the sections you are given. If a part of the answer is also stated in a section you were not given, the question does not work. Write another question, or say that no natural question fits.

## The three tasks

### Two linked sections

The message gives two sections and the words in the first section that refer to the second. Write a question whose answer needs both sections, where each section adds a different part of the answer. If the answer would also need a third section, write another question.

A good question here usually starts from the first section and needs the second to be fully answered. The student does not know that the two are linked, so the question must not hint at it.

### One section and a partner to find

The message gives one section. Find one other section of the handbook so that the two together answer one question a student would ask, and each adds a different part of the answer.

The two sections must not refer to each other in any way. Neither one may name the other, point to it, or use a term that the other section is about. Pick a pair that a student could really need together, not two sections that only share a topic.

### One section

The message gives one section. Write a question whose whole answer is in that section and in no other section of the handbook.

Some sections are only a heading, an opening, or a list of reasons why a rule was made. If a student would not ask about anything in the section, say that no natural question fits.

## The answer form

| Field | What goes in it |
|---|---|
| `natural` | `true` if you wrote a question, `false` if no natural question fits the task |
| `question` | The question, as the student would type it. Empty when `natural` is `false` |
| `answer` | The answer in one to three sentences, from the handbook only. Empty when `natural` is `false` |
| `sections` | One entry for each needed section: its `id` and, in `adds`, one sentence on the part of the answer it gives. Empty when `natural` is `false` |
| `note` | When `natural` is `false`, one sentence on why. Otherwise leave it empty |

The needed sections are exactly the ones the task names: the two linked sections, the given section and its partner, or the one section. List no other section.
