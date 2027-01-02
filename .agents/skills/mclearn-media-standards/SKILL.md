---
name: mclearn-media-standards
description: Applies McLearn Media's engineering, brand, accessibility, IP and release standards. Use when building, changing, reviewing, grading or releasing any McLearn Media app, website, course, song page or film page.
---

# McLearn Media standards

Paths below start at the repository root.

1. **Inspect.** Read `AGENTS.md`, then `standards/MASTER_STANDARDS.md`, then the project's own README and standards.
2. **Classify.** Is this McLearn-owned or a client project? Client work does not get McLearn colors, strategy or ownership language.
3. **Design.** Choose the smallest reliable change. List what it touches and how to undo it.
4. **Build** on a branch. Take new colors from `standards/BRAND_TOKENS.json`.
5. **Test.** Run the project's tests and `python3 -I standards/check_standards.py`. Record real output.
6. **Grade** with `standards/QA_CHECKLIST.md`. Fix and retest until it scores 95 or more with no critical failure, or report it as incomplete.
7. **Before any release,** follow `standards/DEPLOYMENT_POLICY.md` and stop for Michael's approval.
8. **Hand off** in the format at the end of `AGENTS.md`.

For music, film, images, voices or likeness, read `standards/IP_POLICY.md` first.
