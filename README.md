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

## Later additions (Steps 3-8)
- **Large-input checks:** 38 of 58 Part B questions also run your function on a seeded large input with a time limit measured in a calibration unit, so a brute-force solution fails even on a fast machine. About 20 B questions (linked list, tree and class based) have none.
- **Role track** selector reorders the parts for analyst, data scientist, growth or consulting practice.
- **Written cases:** a 60-second skeleton step, a timer, optional AI grading (your own key, kept in sessionStorage only, GitHub Pages copy only) and optional speech input. A case is "solved" only with an adequate answer, a valid skeleton, and rubric ticks backed by evidence in your text.
- **Mocks** end with a scorecard and "next 5 to practise"; spaced review is weighted by weak areas.
- **Progress safety:** schema version with migration (no progress is dropped), export/import, and a backup reminder.
- **Content added:** India e-commerce and fintech cases (D13), STAR questions (D12), LLM/RAG evaluation (D14), BI and modelling (D15), ML and forecasting from scratch (C9), experiment statistics (C10), 24 dirty-data 60,000-row SQL/pandas questions (A14), and 60 questions answerable in PostgreSQL via PGlite.

## Known limits
- Hidden-dataset checks cover 59 SQL/pandas questions; 6 references are skipped because they break on NULLs or duplicates, and the A14 and PostgreSQL questions use visible data only.
- The written-case evidence check is a keyword proxy; the model answers are authored by the maintainer and not independently reviewed.
- AI grading and speech need your own key and only work on the GitHub Pages copy.
- statsmodels is not bundled; scikit-learn works only on the GitHub Pages copy.
