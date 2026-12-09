---
name: make-mcq-quiz
description: Make multiple-choice quizzes from lecture notes or slides so the user can practice. Use it when the user asks for a quiz or a multiple-choice mock test. It makes interactive HTML quizzes from downloaded lecture slides, one subagent per lecture.
---

# How it works
- **Multiple-choice questions only.** Every question has a set of choices and one or more correct answers. No open or free-response questions.
- Each subagent (one per lecture) writes its questions as JSON, then runs `scripts/build_quiz.py` on that JSON file.
- `build_quiz.py` checks the JSON file and injects it into `assets/quiz-template.html`.
- The result is **one self-contained HTML file per lecture**. The user double-clicks it, picks their answers, hits Submit, and sees their score, the correct answers and the explanations.
- Never write or edit quiz HTML by hand. If the UI needs to change, change the template.

# Phase 1: Ask the user
**Don't do anything else until every question below has a clear answer.** No searching, no guessing, no defaults.

Questions you must ask:
1. **Where are the lecture notes?** Which course folder(s) and which lecture files? (e.g. `D:\study\COMP3105\SVM`)
2. **What should the quiz files be called, and where should I save them?**
3. **Does the user have any preferences for the quiz?**

### Rules
- Check what the user has already told you. Only ask the questions that are still unanswered or unclear, all in **one message**.
- If the user doesn't know where the lecture notes are located, start by searching the folder.
- For quiz preferences, just go with the defaults if the user doesn't give an answer.
- Keep asking until every question has a clear answer. Only then move on to Phase 2.

# Phase 2: Collect the lectures
- List the lecture files the user picked (`.pdf`, `.pptx`, ...). **One lecture = one folder** (or one file, if a folder holds several lectures).
- If a lecture folder is empty or missing, **stop** and ask the user. Offer to run `install-slides` to download the slides.
- Show the list: lecture → slide files → output `.html` path. Ask the user to confirm it **once**.
- If an output `.html` already exists, ask whether to overwrite it or save the new one as `<existing quiz file name>-v2.html`.

# Phase 3: One subagent per lecture
- Start **one subagent per lecture, all in the same message**, so they run in parallel.
- Each subagent only gets its own lecture. It never reads another lecture's slides.
- Each subagent writes `<lecture folder>\<name the user chose>.json`, then builds the `.html` from it with `build_quiz.py`. It never writes HTML by hand.
- Keep the `.json` next to the `.html`, so the quiz can be rebuilt after a template change.
- If a subagent reports that it couldn't finish, send it a follow-up message saying what to fix. Don't restart the others.
- Give every subagent this prompt, filled in for its lecture:

````
You're writing multiple-choice quiz questions for ONE lecture.

Lecture: <course code> – <lecture topic>
Slide files: <absolute paths>
HTML file: <absolute path to the .html>
JSON file: <absolute path to the .json>

1. Read every slide file in full. Use the pdf skill for .pdf files and the pptx skill for .pptx files.
2. The quiz must thoroughly cover every important concept, definition, formula and worked example on every single slide of this lecture: everything the student needs to memorize for the final exam.
3. Write <N> multiple-choice questions that aren't obvious: they should take real understanding, not just keyword recognition. Some questions can have several correct answers, and some only one.
4. Only use what the slides teach. No outside topics.
5. Save the questions as UTF-8 JSON in exactly this format:

{
  "title": "<course code> – <lecture topic>",
  "subtitle": "<lecture name / number>",
  "questions": [
    { "question": "…",
      "choices": ["…", "…", "…", "…"],
      "answer": [2],
      "explanation": "Why the answer is right and the others are wrong.",
      "source": "slide 14" },
    { "question": "…",
      "choices": ["…", "…", "…", "…"],
      "answer": [0, 3],
      "explanation": "Why each correct choice is right and each other choice is wrong.",
      "source": "slides 15–16" }
  ]
}

Rules for the JSON:
- "answer" is always a list of the 0-based indexes of the correct choices: [2] for one answer, [0, 3] for several.
- A question can have one correct choice or several (but never all of them). Mix both kinds in the quiz.
- Only use "All of the above" / "None of the above" choices rarely.
- Wrong choices must be plausible enough to trick a student who only half understands the material. Nothing silly.
- Randomize where the correct answers go (don't always use the same letter).
- Write math as LaTeX: $...$ inline, $$...$$ on its own line. In JSON, backslashes must be doubled: "$\\mathbf{w}^T x + b$".
- Anything that would need a written answer (e.g. a full proof) must be turned into a multiple-choice question.

6. Before building, check your own questions against the slides:
   - every choice listed in "answer" is correct, and every choice not listed is wrong;
   - each explanation says why the correct choices are right and the others are wrong;
   - no question uses anything the slides don't teach;
   - no important concept from the slides is missing.
   Fix anything that doesn't pass.
7. Build the quiz by running:
   python -I "<skill dir>\scripts\build_quiz.py" "<JSON file>" "<HTML file>"
   If it prints any problems, fix the JSON and run it again until it says "Built".
8. Reply with the HTML path.
   If anything went wrong, explain what caused it.
````


# Phase 4: Report
Once every subagent has finished, give the user a short summary:
- The quizzes you created: one line per lecture, with the HTML path and the number of questions.
- For any lecture that failed or was skipped, what caused it.
