# Study skills for your agent

[Agent Skills](https://docs.claude.com/en/docs/claude-code/skills) that turn your course's lecture slides into practice quizzes:

| Skill | What it does |
| --- | --- |
| [`install-slides`](install-slides/SKILL.md) | Downloads lecture slides from courses on Brightspace. |
| [`make-mcq-quiz`](make-mcq-quiz/SKILL.md) | Turns the downloaded lecture slides/notes into interactive multiple-choice quizzes, one HTML file per lecture. |

They work on their own, and also together: `install-slides` gets the slides, then `make-mcq-quiz` makes the quizzes. If `make-mcq-quiz` can't find a lecture's slides, it offers to run `install-slides`.

## Requirements

- **An agent that supports Agent Skills**, such as Claude Code, Codex, Cursor or an open-source harness.
- **Python 3** for `make-mcq-quiz`. Its build script only uses the standard library, so there's nothing else to install.
- **A browser your agent can control** for `install-slides`, through a browser extension or browser tool. It should be a browser where you're already signed in to Brightspace. The agent never types your password: if it hits a sign-in or MFA page, it stops and asks you to sign in.
- **Internet access when you open a quiz.** Math is rendered with KaTeX from a CDN.

## Install

With the [skills CLI](https://skills.sh), install the skill you want:

**`install-slides`**

```sh
npx skills add johnnyau19/skills --skill install-slides
```

**`make-mcq-quiz`**

```sh
npx skills add johnnyau19/skills --skill make-mcq-quiz
```

## Usage

Both skills start by asking what they still need to know: which course and lectures, where to store the files, and how to name them. Then they list what they're going to do and ask you to confirm once before downloading or writing anything.

### `install-slides`
> Prompt: Download the lecture slides for COMP 3105 from Brightspace

- Finds the lecture modules in the course, whether they're named by topic ("Linear Models") or by number ("Week 3", "Class 6").
- Downloads lecture slides only: no assignments, quizzes, labs or solutions unless you ask for them.
- If a lecture has both a "to be filled" and a "filled" or "updated" version, it downloads only the filled or updated one.

### `make-mcq-quiz`
> Prompt: Make a quiz from my MATH 2001 notes

- Starts one subagent per lecture, all running at the same time. Each one reads only its own lecture's slides, from your computer.
- Each subagent writes its questions as JSON (format: [`references/quiz-format.json`](make-mcq-quiz/references/quiz-format.json)). Then [`scripts/build_quiz.py`](make-mcq-quiz/scripts/build_quiz.py) checks the JSON and builds the quiz from [`assets/quiz-template.html`](make-mcq-quiz/assets/quiz-template.html).
- Every quiz is **one self-contained HTML file**. Double-click it, pick your answers and hit Submit to see your score, the correct answers, an explanation for each question and the slide it comes from.

## Known limitations

- `install-slides` **only works with Brightspace.** It doesn't support other learning platforms.
- `make-mcq-quiz` only writes multiple-choice questions, and only uses what's in the lecture notes.
