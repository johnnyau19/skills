"""Check a quiz JSON file and build a standalone HTML quiz from the template.

Usage: python -I build_quiz.py <quiz.json> <output.html>
Exits with code 1 and prints every problem if the JSON is invalid.
"""
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "quiz-template.html"
MARKER = "/*QUIZ_DATA*/"


def validate(quiz):
    errors = []
    if not isinstance(quiz.get("title"), str) or not quiz["title"].strip():
        errors.append("missing 'title'")
    qs = quiz.get("questions")
    if not isinstance(qs, list) or not qs:
        return errors + ["'questions' must be a non-empty list"]
    for n, q in enumerate(qs, 1):
        where = f"question {n}"
        if not isinstance(q, dict):
            errors.append(f"{where}: must be an object")
            continue
        if q.get("type", "mcq") != "mcq":
            errors.append(f"{where}: only multiple-choice questions are allowed (got type {q['type']!r})")
        for key in ("question", "explanation"):
            if not isinstance(q.get(key), str) or not q[key].strip():
                errors.append(f"{where}: missing '{key}'")
        ch = q.get("choices")
        if not isinstance(ch, list) or len(ch) < 2 or not all(isinstance(c, str) and c.strip() for c in ch):
            errors.append(f"{where}: 'choices' must be a list of at least 2 non-empty strings")
        elif len(set(c.strip() for c in ch)) != len(ch):
            errors.append(f"{where}: duplicate choices")
        a = q.get("answer")
        if isinstance(a, int) and not isinstance(a, bool):
            a = q["answer"] = [a]  # a single index is fine too
        n_choices = len(ch) if isinstance(ch, list) else 0
        if (not isinstance(a, list) or not a
                or not all(isinstance(i, int) and not isinstance(i, bool) and 0 <= i < n_choices for i in a)):
            errors.append(f"{where}: 'answer' must be a list of 0-based indexes into 'choices', e.g. [2] or [0, 3]")
        elif len(set(a)) != len(a):
            errors.append(f"{where}: 'answer' lists the same index twice")
        elif n_choices and len(a) == n_choices:
            errors.append(f"{where}: every choice is marked correct")
        else:
            q["answer"] = sorted(a)
    return errors


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    try:
        quiz = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in {src}: {e}")
        sys.exit(1)
    errors = validate(quiz)
    if errors:
        print(f"{src}: {len(errors)} problem(s)")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        sys.exit(f"Template must contain {MARKER} exactly once")
    # "</" would end the <script> tag early; "<\/" is the same string in JSON.
    data = json.dumps(quiz, ensure_ascii=False).replace("</", "<\\/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(template.replace(MARKER, data), encoding="utf-8")
    print(f"Built {out} ({len(quiz['questions'])} questions)")


if __name__ == "__main__":
    main()
