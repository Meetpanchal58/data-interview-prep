# Data Interview Prep V2 — motion/teaching checkpoint

## Scope
This update preserves the existing layout, coding engines, grading contracts, user-progress keys, question IDs, courses and 211-question bank. All 28 essential DSA questions are now in the default list (145 core, 66 extra). No GitHub changes.

### Motion production
- Shared audio-clock visual engine applies to all 9 concept courses and 301 solution recordings: deterministic progressive entrances, matching item/row movement where previous snapshots share identities, chart line and bar transitions, and existing cue-linked highlighting. Animations use media time rather than an independent clock, so pause, seek, and different playback rates synchronize.
- Handcrafted semantic motion includes all nine course openings plus Python for-loop accumulation, NumPy broadcasting, SQL inner joins, sliding window updates, conditional probability, regression and residuals, k-means centroid movement (illustrative), tokenization, neuron computation, deduplication, missing-value mask, duplicate-join matching, ON filters, set operations, counts, ranks and window frames; output-prediction modes and selected case examples also reuse the diagrams.
- Original tables/code/output remain available alongside diagrams. No external graphics or new large embedded video media. Reduced-motion preference disables shared transitions.
- Most non-curated scenes use automated transitions rather than separately storyboarded instructional animation; they are not equivalent to individually produced motion-graphics sequences. Intros after the first scene retain existing narration/content and general motion, not wholesale new scripts.

### Narration and content
- Existing recordings were produced at Kokoro speed 0.77; default playback now 1.25×. Fresh fully recorded clips use the same af_heart voice at 0.96 generation speed, 1× playback, short pauses and sentence-exact offsets.
- 13 fully rerecorded solution clips: A1-1 Pandas, plus six prediction families with SQL and Pandas versions (O1-1, O1-4, O1-7, O2-9, O3-15, O3-16). Added worked traces, pitfalls, alternatives, specific language explanations. Includes SQL-equivalent Pandas join reference output, nullable dtype mask, safe sentinel alternative, tied ranking and frame behavior.
- 12 case/project recordings augmented with a substantive, original narrated worked example or decision-check: D1-1, D1-3, D13-7, D3-1, D6-1, H4-1, H4-10, H4-4, H4-7, PR-1, PR-4, PR-5. Short portions of five case recordings were corrected (loss units, causality, sample ratio mismatch, threshold validation, suspicious delivery outlier). Remaining case audio was retained, so these use 1.25× default.
- Fixed unrelated code shown during statistics contingency table / sampling explanations. Preserved prerequisite chapter offsets (course narration unchanged).
- 25 solution audio files changed. 301 solution videos and 9 course tracks retained. Solution narration is now approximately 448 minutes; concept narration is unchanged at 326 minutes (media-clock time, before playback speed).

## Validation
- Real Chromium, using previous deployment's local copies of the website runtime files to simulate loading GitHub Pages engines: 272/272 reference grading modes passed. Six selected correct-alternative and wrong-answer checks behaved as expected. No page errors.
- Real Chromium: exercised course navigation, selected curated scenes across all nine courses, default speeds, start/pause, deterministic seek, fullscreen, phone-width viewport, and four newly recorded solution players.
- Verified 310 lesson scripts have audio files and scene/cue boundaries are valid. All 25 changed audio tracks match declared timing within 0.072 seconds.
- No question IDs or existing expected outputs removed; no deployment made.
- Human listening quality, semantic alignment of every narration line, every automatic animation/scene, and actual real-handset playback have not been independently reviewed. Existing 272-check suite does not prove correctness of every possible input. Coding runtime test used local copies of remote engines, not a live network test.
- Further work if desired: curate additional concept-specific storyboards for scenes currently receiving generic animation; review all voice tracks at normal pace rather than replacing every existing recording indiscriminately. These are pending, not claimed complete.

## Test local package
Extract and open index.html in Chrome/Brave. Internet is needed for coding engines as in Claude's previous package; video assets are local. A smaller overlay patch is provided for people who already have the Claude deployment ZIP.
