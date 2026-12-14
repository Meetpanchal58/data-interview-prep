# Data Interview Prep Workspace

A browser-only practice app for data analyst and data scientist technical interviews (under 5 years of experience): SQL, pandas, Python DSA, data-science code and written product / ML cases. 336 questions.

SQL runs on sql.js (SQLite); the 12 dialect questions (A13) can also run on real PostgreSQL (PGlite). Everything else uses SQLite. SQL runs on sql.js (SQLite) and Python/pandas on Pyodide, both bundled in this repo, so nothing leaves your browser.

## Use it
Open the GitHub Pages site (Settings > Pages > Deploy from branch `main`, folder `/ (root)`). Progress is saved in your browser. Use **Progress > Export** to back it up or move it to another device.

## Features
- Real PostgreSQL (PGlite, in-browser) mode on the dialect questions (A13), alongside SQLite
- scikit-learn exercises (C8) run in the browser; scikit-learn is bundled only in this GitHub Pages copy (about 122 MB of Pyodide files)
- Check solutions for SQL, pandas and Python, with query-plan and run-time checks on large tables
- Class-style prerequisite notes for every question: idea from zero, SQL steps, pandas steps (each with real output), a solved class example, common mistakes; the question itself is the take-home
- Timed mock rounds and spaced review
- Written cases with a rubric and stricter keyword check (60% coverage, lists missing terms)
- **Report issue** on any question: flags are saved in your progress export

## Rebuild from source
```
cd src
python3 build.py        # needs pandas and numpy; writes data.json
python3 - <<'PY'
d=open('data.json').read().replace('</','<\\/'); s=open('template.html').read()
open('../index.html','w').write(s.replace('/*__DATA__*/null',d))
PY
```
`src/content*.py` hold the questions, `src/lessons_*.py` the class notes (run through `src/lesson_engine.py`, which executes every SQL and pandas example so the outputs shown are real), `src/plans.txt` the step plans. `tests/` has the Pyodide and browser checks.


## Checker rules (Step 0-2 hardening)
- Column names must match the prompt (case-insensitive) unless the question is marked alias-free.
- Rows are compared as a multiset (duplicates count). Numbers match within a per-question tolerance: 1e-6, or half a unit of the rounding the reference uses.
- 59 SQL/pandas questions also run your code on a hidden dataset (same tables, extra seeded rows with NULLs, ties, duplicates). A hardcoded answer passes the sample rows but fails the hidden ones.
- Float comparisons against decimal literals are linted out of the references (`python3 tools/lint_float.py`).
- Regression harness: `python3 tools/verify.py` drives the real app in headless Chromium, checks every reference, then runs adversarial tests.
