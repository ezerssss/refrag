# Your task: write one test question for a search over the student handbook

Below is every section of the student handbook of the University of the Philippines Visayas, with its id, its page and its text. A study tests a search program that gets handbook sections for a student's question. You write the questions it is tested with.

The message from the user gives you one section of the handbook as the topic, and the list of questions that are already written. You write one new question a student would ask about something in that section. If no natural question fits, say so. That is a correct answer, and a forced question is worse than none.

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

## The task

The message gives one section. Write one question a student would ask about something in that section.

- One ask. The question asks for one thing. Do not join two asks into one question, as in "whats the penalty and can i appeal".
- Not the same as any question in the list, even in other words. Asking about the same thing for a different case still counts as the same question. If every natural question about this section is already in the list, say that no natural question fits.
- Some sections are only a heading, an opening, or a list of reasons why a rule was made. If a student would not ask about anything in the section, say that no natural question fits.

## The answer form

| Field | What goes in it |
|---|---|
| `natural` | `true` if you wrote a question, `false` if no natural question fits |
| `question` | The question, as the student would type it. Empty when `natural` is `false` |
| `note` | When `natural` is `false`, one sentence on why. Otherwise leave it empty |
