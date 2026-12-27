# Data Interview Prep V2 — concept expansion checkpoint

## Result
All eight complete concept courses were expanded, using the same local Kokoro narration and the existing one-player-per-course animation architecture. The 208 questions, datasets, reference code, tests, 73 MCQs, 286 existing solution recordings, and progress storage are carried forward unchanged. No new questions were added. No GitHub deployment.

| Course | Before | Now | Added narrated scenes | Chapters |
|---|---:|---:|---:|---:|
| Python Essentials | 21:50 | 30:03 | 20 | 18 |
| Essential DSA | 15:33 | 29:38 | 32 | 15 |
| SQL | 39:58 | 50:01 | 21 | 27 |
| Pandas & NumPy | 34:02 | 47:31 | 28 | 30 |
| Statistics & Probability | 8:26 | 19:15 | 22 | 5 |
| Hypothesis Testing | 12:35 | 19:17 | 13 | 10 |
| EDA & Visualization | 6:14 | 15:08 | 21 | 8 |
| Data Science & ML | 13:49 | 28:21 | 27 | 14 |

Total concept duration: 152:27 → 239:15 minutes. Added 184 non-silent, narrated scenes. These timings are measured from assembled audio, not target estimates. Total concept chapters remain 127; deeper subtopics are available using timestamps within the continuous courses.

## Content focus
- DSA: Python list/NumPy array distinction, list costs, hash containers, Counter/defaultdict, invariant-driven two pointers, bisect boundaries, windows/prefix sums, state, deque, heaps, intervals, recursion and graph components. Each existing DSA chapter now contains additional Python implementation/selection guidance.
- Python: type conversion, business rules, nested loops, dictionary states, collection selection, mutation, functions, data validation, file/nested records.
- SQL: intermediate query tables, joins with duplicates/NULLs/blanks, filters in ON vs WHERE, count variants, fanout, CTEs, window frames, ranking ties, calendar gaps, cutoff rules, sessionisation, funnel/retention and effective dates.
- Pandas: label alignment, axes/broadcasting, masks, groupby/transform, duplicate business keys, missing-data policy, join null/grain/validation, reshape, stateful loops and vectorized alternatives.
- EDA: grain, profiling, variable selection, Matplotlib/Seaborn idioms, distributions, grouped proportions, time trends, correlation, missingness and report workflow.
- Statistics: descriptive measures, weighted metrics, covariance, conditional probability and simulations, distributions, tails, sampling, confidence and prediction intervals, bootstrap.
- Hypothesis: test selection, independent vs paired, Welch, Mann Whitney, proportions, chi-square, ANOVA, power, practical effects, A/B testing and multiple comparisons.
- ML: model choice, coefficients, tree splits and ensembles, preprocessing pipelines, leakage-safe splits, validation metrics and thresholds, feature engineering, clustering/PCA, baselines, text/embeddings and neural foundations. Advanced ML coding is not added.

## Validation
- 796/796 course scenes have real non-silent narration; compiled teaching snippets were executed by the course lesson engine (schematics and manual illustrations are not runtime exercises).
- 294/294 media records validated for readable MP3s, matching durations and ordered scenes/chapter timestamps.
- Browser playback, seeking to first/middle/last chapter, fullscreen and chronological chapter navigation passed on all 8 courses. Prerequisite links exist in the question UI for all 208 questions; seven formerly unlinked written cases and several case/project references corrected.
- Coding regression on the unchanged question bank passed 78/78 SQL, 91/91 Pandas and 95/95 Python reference modes, including hidden checks where supplied. Alternate correct/incorrect solutions and independent editor behavior were retested.
- 286 prior solution audio/animation pairs are byte-equivalent to the previously validated build.
- Human listening and learner comprehension review remain pending. Numerical and programmatic checks cannot establish that every explanation is pedagogically complete. Seven additional case/project coding modes still have a shared case recording, rather than newly dedicated solution narration.

## Question bank recommendation
Retain 208; focus practice on SQL, Pandas, Python, EDA, practical statistics and hypothesis testing. The 28 essential DSA questions are optional support, not a software-engineering syllabus. Additional questions are lower ROI until the learner has tried the existing ones. Revisit gaps only if practice exposes an uncovered technique.

## Preview
Extract the full deployment ZIP, open index.html in Chrome or Brave and keep assets beside it. Local media does not require a Drive connection. Existing browser SQL and Python code runtimes require internet. Matplotlib/Seaborn concepts were executed in the authoring environment; visualization code in browser practice retains the previous grading design.
