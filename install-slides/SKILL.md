---
name: install-slides
description: Download lecture slides and course files from Brightspace. Use when the user asks to download, install, get, grab or save lecture slides, lecture notes or course notes from a specified course on Brightspace.
---

# Phase 1: Ask the user (do this FIRST)
**Do nothing else until every question below has a clear answer.** No browser, no searching, no guessing, no defaults.

Must-ask questions:
1. **Which course?** Course code or name (e.g. `comp3004`, "Linear Algebra II").
2. **Which lectures?**
3. **How to organize?** What should I name the downloaded files, and where should I save them?

Rules:
- Check what the user already said. Ask only the questions that are still unanswered, all in **one message**.
- If an answer is vague or only partly answers a question, ask again about that question only.
- Repeat until all 3 have clear answers. Only then go to Phase 2.
- If user doesn't recall the course name/code, then start searching.

# Phase 2: Find the slides
- Use **Claude in Chrome** (the user's real browser, already logged in). Brightspace: `https://brightspace.carleton.ca`.
- Check that Brightspace is logged in. If you see a login or MFA page, **stop** and ask the user to log in themselves. Never type a password.
- Open the course (search by course code or name). If more than one course matches, ask the user which one.
- Lecture modules can be named by topic (e.g. "Linear Models", see `references/lecture-modules.png`) or by number (e.g. "Class 6: Tuesday September 29th", "Week 3"). Each lecture's slides are inside its module.
- Skip modules that are not lectures: Assignments, quizzes, exams, announcements. Skip "Course Introduction" unless it has slides.
- If there are no lecture modules, look for a module like `Course Material`, `Lecture Material`, `Lecture Notes` or `Course Notes` (see `references/lecture-notes2-course-notes.png`).
- If you still can't find slides, **stop** and ask the user where they are. Don't guess.
- If the user wants all lectures, go through **every** lecture module from top to bottom. Don't skip any.

# Phase 3: Download
- A module can have one or more sections. Examples:
  - `references/typical-lecture-module.png` → a module page.
  - `references/lecture-notes0.png` → slides in a "PPT Slides" section.
  - `references/lecture-notes1.png` → slides named "Class 6 (filled) Part 1".
  - `references/lecture-notes2-course-notes.png` → each `[PDF]` link is one slide file.
  - In other courses, slides may be named "Lecture 7" or sit next to a lecture video.
- **Only download lecture slides.** Skip practice problems, assignments, quizzes, labs, essays and solutions unless the user asks for them.
- **Prefer filled / updated versions.** If a lecture has both "to be filled" and "(filled)" or "updated", download only the filled/updated one. Download the plain version only when no filled/updated version exists.
  - Example (`references/lecture-notes1.png`): "Class 6 (to be filled)", "Class 6 (filled) Part 1", "Class 6 (filled) Part 2" → download **only the two filled parts**.
- **Don't use the module's "Download" button.** It downloads the whole module as a zip, including files you don't need. Download each PDF on its own.
- **Before downloading,** list every file and its target folder, then ask the user to confirm **once**.
- Download in lecture order: lowest to highest, top to bottom.
- Keep the original file names. If a name is unclear (e.g. `Part 1.pdf`), add the lecture name in front (e.g. `Class 06 - Part 1.pdf`) so the files sort correctly.
- If a file already exists in the target folder, **skip it**.

# Phase 4: Report
When done, tell the user briefly:
- How many files were downloaded, and to which folder.
- The files, grouped by lecture.
- Lectures with no slides found, or skipped (and why).
- Files skipped because they already existed.
