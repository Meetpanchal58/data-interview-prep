# Data Interview Prep V2 — visual teaching upgrade checkpoint
Apply to the Motion Updated Deployment with the Timeline Fix installed. No GitHub deployment.

## Changes
- 17 original narrated mini-lessons added across seven courses; the Data Science course contains 11 of them. Course media-clock duration is now approximately 342 minutes (5h42m) vs 326 minutes previously. Existing recordings retain their original default pace; new insertions use the same voice and generation pace.
- Concept-first playback: the new scenes show diagrams first, reveal the implementation and executed output when the narration reaches the library/code step, and progress through sentence-timed frames. Existing scenes have cue-linked or explicitly timed storyboards.
- ML: DecisionTreeClassifier, RandomForestClassifier, GradientBoostingClassifier, Ridge/Lasso, regression/classification metrics, class weights and permutation importance, IsolationForest, TimeSeriesSplit, ARIMA, MLPClassifier, KNeighborsClassifier, MultinomialNB. Each new example was executed in the available Python environment during production. The ARIMA example uses the available statsmodels QA installation; browser package support was not separately proven for every new library example.
- Python loops and dictionary aggregation with invalid records; DSA heapq top-k; Pandas group transform and alignment; EDA segment comparison with grouped charts; sampling distribution simulation using NumPy; hypothesis testing with SciPy proportion test and confidence interval. SQL is already well covered; add explicit visual query execution, join fanout, aggregation before joining and ranking.
- 55 new concept scene storyboards (including the 17 newly narrated scenes); 13 new problem solution storyboards across nine solution recordings. Additionally, the solution renderer links identical displayed rows between changed compatible SQL/Pandas table snapshots when possible. These links do not imply inferred lineage or joins; they compare literal snapshots. Existing semantic motion remains.
- Corrected ten identified stale topic-code mismatches (nine ML scenes and the statistics shape scene) and hid 49 inactive intro/recap code panes. The affected old audio was preserved. Example diagrams are either based on supplied lesson data or labelled illustrative.
- No question IDs, grading rules, solution narration files or reference solutions changed. 211 questions, 145 core, 301 solution recordings, nine concept courses.
- Existing timeline fix remains installed.

## Verification
- Independent local execution of the new example code. 310 lesson assets checked; no cue or code index violations; course MP3 timing drift at most 0.070 seconds.
- 272/272 existing reference grading modes passed again in Chromium with local copies of website runtime files; six selected alternate/wrong cases passed. Live network runtime not proven.
- See browser and seek regression logs for actual playback tests. The snapshot-flow renderer does not replace task-specific hand-authored solution explanations.
- No independent full human listening review, exhaustive pedagogical audit, browser execution of all the new examples, live deployment test, or real device acceptance test. No 95+ claim. The main remaining gap is consistent individually authored motion and conceptual teaching across every existing chapter and 301 solution recordings.

## Apply on Windows
Stop the server with Ctrl+C. In PowerShell:
```powershell
cd "$env:USERPROFILE\Downloads\DataPrepV2-Final"
Expand-Archive -Path "$env:USERPROFILE\Downloads\Data_Interview_Prep_V2_Teaching_Upgrade_Patch.zip" -DestinationPath "." -Force
python -m http.server 8080
```
Open http://localhost:8080 and refresh using Ctrl+F5. This patch is not standalone. It replaces the changed files only and preserves the other assets.
