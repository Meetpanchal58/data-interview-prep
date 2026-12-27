# Data Interview Prep V2 — Motion & Teaching Update (local preview)

Based on the latest Claude deployment supplied by Meet Panchal. Nothing has been pushed to GitHub.

## Open locally on Windows
1. Extract the entire full deployment ZIP to a new folder. Do not open index.html inside the ZIP viewer.
2. Open index.html in Chrome, Edge or Brave. Keep assets/ beside it.
3. Courses and recorded solution videos work from the extracted folder. SQL and Python coding still use the original GitHub Pages runtime URLs (sql/ and py/), so keep the internet connected when testing code.
4. Select a course and chapter, or a question, Solution, Reveal if needed, and the SQL/Pandas tab. Click Play.
5. Old narration defaults to 1.25×. The 13 freshly rerecorded solutions use natural 1×. Expanded cases preserve older voice cadence and default to 1.25×. Speed remains adjustable.

## If the full ZIP is too large
Use the separate Motion Update Patch ZIP with the Claude Updated Deployment package you already have:
- Extract the original deployment first.
- Extract the patch ZIP into that same folder, replacing same-named files.
- Open the patched index.html. Do not use the patch as a standalone site.

## What to test first
- Python Essentials: introduction and for loops (running accumulator).
- SQL: introduction and INNER JOIN (matching rows and duplicate keys).
- Pandas: introduction and Broadcasting (row-wise totals and normalized shares).
- DSA: Develop a sliding window from repeated work.
- Data Science: Linear regression, k-means, Tokenisation, One neuron.
- Statistics: Conditional probability from a contingency table.
- A1-1, Pandas: Build the two conditions (nullable mask, corrected narration).
- Output prediction: O1-1 (joins), O1-4 (ON vs WHERE), O1-7 (set operations), O2-9 (counts), O3-15 (ranking), O3-16 (window frames), both languages.
- Hypothesis testing, written cases and projects: added case-specific decision, validation or quantitative walkthrough before recap.

## Contents
- 211 questions: 145 core (all 28 DSA visible), 66 extra practice.
- 9 concept courses, 141 chapters, 301 solution recordings.
- MOTION_UPDATE_REPORT.md: changes, tests and limitations.
- PROGRESS.json: updated durations and counts.
- maintenance/: original motion source, production and QA scripts; not required for playback.

## Publish only after approval
No change to the live site. After approval, use the updated index and assets, preserving existing GitHub Pages runtime folders. Do not delete the runtime folders.
