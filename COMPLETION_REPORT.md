# Data Interview Prep V2: update 3 (27 December 2026)

Preview only. Nothing was pushed to GitHub and no branch was changed.

## Counts
| | Received V2 | Now |
|---|---:|---:|
| Questions shown by default | 208 | 127 core |
| Extra practice, behind a switch | 0 | 84 |
| Concept courses / chapters | 8 / 127 | 9 / 141 |
| Course narration, minutes | 239 | 326 |
| Solution recordings | 286 | 301 |
| Solution narration, minutes | 201 | 438 |
| Median solution length, seconds | 45 | 89 (core questions: 94) |
| Multiple-choice questions | 73 | 137 |
| Explain-aloud questions | 0 | 14 |

All 208 earlier question IDs and saved progress are kept. Three coding questions are new: Q-PAIRS, Q-ABRAW, Q-PEAK. A7-30 and A7-31 can now also be solved in SQL.

## 1. Fewer, more useful questions (done)
- 127 core questions, one per pattern. The other 84 appear only when "Show extra practice" is on.
- The mock interview also uses only core questions unless you allow extra ones.

## 2. Tutor style in every video (done)
- Every course starts with a welcome chapter. Every chapter opens with what it is and why it matters, and ends with a recap and what comes next.
- Every solution video has "Before we start" (the skill, where it is used) and "What to remember". This covers all 211 questions.
- 168 core solution recordings have a full new script compared with the received build. Most of them read the question, plan, build the code in steps, trace the values, test edge cases, compare another approach. All code in them was run while building.
- The other 22 core recordings (12 written cases and projects, and 10 short SQL and Pandas versions of the output-prediction questions) keep their earlier script, with the new introduction and recap.

## 3. Highlighting that follows the voice (done, all videos)
- The current sentence is marked in the caption. The matching code lines, keywords, table columns, cells, rows or steps light up and the rest dims.
- 8,959 sentences in total, 6,469 of them (72%) light up something on screen. The others are mostly general remarks with nothing on screen to point at.
- Sentence starts were read from the pauses in each recording. In a check on 3,442 sentence breaks, the method was within 0.25 seconds on all but 15, and those recordings now use the exact pause.
- The matching is automatic. A few sentences may point at a related line instead of the best one.

## 4. New topics (done)
- Course "Power BI & Tableau Essentials": star schema, measures and calculated columns, CALCULATE, time comparison, level of detail, filter order, slow dashboards. Then 20 multiple-choice questions.
- 20 SQL concept questions, 24 "What does this print?" questions for Python and Pandas (answers produced by running the code), 14 explain-aloud questions with key points and a model answer. All can be used in the mock interview.

## 5. Corrected from the previous delivery
- Chapters of the SQL, Pandas, Hypothesis Testing and Data Science courses were in an old order in both ZIPs of update 2. The order from your original build is back.

## Checks run
- Answer checker: 272 of 272 reference solutions pass on every dataset. 31 of 31 chosen wrong answers rejected. 29 of 29 different correct approaches accepted.
- Mock interview from set-up to results, resume after refresh, automatic submit at zero, phone width: pass.
- 9 course and 301 solution audio files match their timing data. Sampled playback, seek and fullscreen: 7 of 7 pass. All 30 case and project recordings play.
- Every highlight points at something that exists on screen. Code-output answers were produced by running the code.
- All 9 chart labs draw. PR-4 and PR-5 project code runs.
- Chapter order matches your original build in all 8 earlier courses. Every question links to an existing chapter.

## Not verified
- Nobody has listened to the new narration. Please spot-check a few videos.
- Tested in Chrome only, at laptop and phone size. No real phone, no Safari.
- Multiple-choice, explain-aloud and BI content has had no independent expert review. DAX and Tableau code cannot run in the browser, so it was checked by reading only.
- Chart labs opened directly from disk (file://) download plotting packages from the internet. That path could not be tested here.

## Before publishing
Upload index.html and the whole assets folder, including assets/pyplot (about 24 MB).
