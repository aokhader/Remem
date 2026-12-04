# Open tasks

Checked against the code on `main` at `ca8074e` (PR #9) on 2026-12-03. Every branch is merged, so all open work is on `main`. Sorted by priority: Must items first, then bug fixes, checks, tracker cleanup, and optional (Could) items last. Owners follow the slice split in [progress.md](progress.md).

## Must items, not finished

1. [ ] **Record the test-set props.** 25 of the 28 find queries in [test_set.csv](../eval/test_set.csv) ask about objects that appear in no recording: water bottle, sunglasses, mug, notebook, keys, earbuds case and charger. [ground_truth.csv](../eval/ground_truth.csv) only covers the wallet, backpack, doors, whiteboard and campus landmarks. Items 2–5 can't happen until this is done. · Aziz
2. [ ] **Fill `expected_window`** for all 40 rows of `test_set.csv` from `ground_truth.csv`. · Varick · Dec 4 on `item-completion`: 14 of 40 filled (wallet T10–T12 `16:29:50-end`, whiteboard T37–T38, door T39 at its later stretch, 8 never-seen `NONE`); the 25 prop rows and T40 (window) wait for item 1
3. [ ] **Tune `Z_MIN` / `Z_ACT`.** They're still the placeholders 3 / 5. Dec 4 GPU dry run (WSL, 3 videos → 479 frames, 397 embedded, 82 dup, 0 dropped): "where is my passport" came back `ask` (z 3.2, a hallway), so `Z_MIN=3` false-finds. Steps: replay the recordings, run `run_testset.py --sweep`, set the values, do the HTTP run, then look at the 28 returned frames. · Daniel
4. [ ] **Fill in the 3 test-set numbers in the README.** All three are "—", and [summary.md](../eval/results/summary.md) says "Pending". · Daniel
5. [ ] **Pass gate 2 (demo row 2):** "where are my keys" answered correctly end to end on a replayed day. This has never passed, because keys aren't in any recording. · All
6. [x] **Add the LICENSE file (R16).** It isn't on `main`, so the README's License link is broken. Add it with GitHub's Apache-2.0 template. · Aziz · Done Dec 4 on `item-completion`: body of `api.github.com/licenses/apache-2.0`, unchanged
7. [x] **Fix the Gemma 4 license in the README model table.** It says "TBD", but [spec.md](spec.md) records it as checked on Oct 25: Apache-2.0. · All · Done Dec 4 on `item-completion`
8. [x] **Write the README section "Ask page and answer card (Varick)".** It's still `TODO`. · Varick · Done Dec 4 on `item-completion`, written from `remem/answer/` + `static/ask.html`/`card.js`

## Bug fixes

9. [x] **Old photos show "8771 h ago (6:46 AM)".** The "ago" text never switches to days, and the clock shows no date. Fix both [card.py:19](../remem/answer/card.py#L19) and [card.js:21](../static/card.js#L21). · Varick · Done Dec 3 on `bug-fixes`: "365 days ago (Dec 3, 2025, 6:46 AM)", tests in `tests/test_card.py`
10. [x] **`_verdicts()` turns a finished but empty verifier result into `None`** ([pipeline.py:50](../remem/answer/pipeline.py#L50)), so it looks the same as a timeout. Fix this before R8. · Varick (Daniel flagged it) · Done Dec 3 on `bug-fixes`: `{}` is kept, tests in `tests/test_verdicts.py`
11. [x] **Replay and the index CLI crash on native Windows.** The `tzdata` package is missing, so `ZoneInfo("America/Los_Angeles")` fails, and 2 of Daniel's tests fail for that reason. It works in WSL. Add `tzdata` to [pyproject.toml](../pyproject.toml) if native Windows should work. · Aziz · Done Dec 4 on `bug-fixes`: `tzdata` in pyproject.toml and the stub-mode install lines; `spikes/daniel` 45/45 on native Windows
12. [x] **Ruff fails with 9 errors:** 6 in `eval/run_testset.py`, 1 in `remem/index/gemma.py`, 2 in `spikes/daniel`. This is with the ruff version in `.venv`. · Daniel · Done Dec 4 on `bug-fixes`: none were bugs; ruff 0.17 widened its default rules, so `pyproject.toml` now pins the old default (`E4, E7, E9, F`) and `ruff check .` is clean
13. [x] **Daniel's 45 tests in `spikes/daniel` never run with a plain `pytest`,** because `testpaths = ["tests"]`. · Aziz · Done Dec 4 on `bug-fixes`: `testpaths = ["tests", "spikes/daniel"]`; plain `pytest` runs 139 passed, 2 skipped

## Checks not made yet

14. [ ] **Demo rows 1–6:** none is recorded as passing twice. Rows 2 and 3 also need keys and sunglasses on camera. · All
15. [ ] **R1 at the 5 fps trial:** the real rate over the tunnel was never measured, and the spec says 3 fps. Measure it, then keep 5 fps or revert [camera.html:27](../static/camera.html#L27). Screen-lock behaviour is also unchecked. · Aziz
16. [ ] **R10 push-to-talk:** only tested on a Mac with whisper-tiny. Not tried on an iPhone, or with whisper-small on the GPU. · Varick
17. [ ] **R11 sighting timeline:** never checked against real hits from several visits. · Varick
18. [ ] **R12 dashboard:** never checked on the projector at 1080p. · Aziz

## Tracker cleanup

19. [ ] **[progress.md](progress.md) is behind the code.** Varick's section was last updated at 15:58 and Daniel's at 16:44. R3, R5, R6, R9, the gates and the kickoff checklist still say `wip` or `todo`, though the README (6:30 PM) says these parts work end to end. Each owner updates their own rows. · All
20. [ ] **[decisions.md](decisions.md):** P1–P27 were never signed off and moved to "Already decided". · All

## Optional (Could), not built

21. [ ] **R8 Gemma 4 double-check:** only the `none` backend exists; any other `VERIFY_BACKEND` logs a warning and falls back ([verify.py:42](../remem/answer/verify.py#L42)). It needs item 10 fixed first. · Varick
22. [ ] **R13 moment recall:** the card side is built, but `recall()` in the index still returns `[]` ([gemma.py:290](../remem/index/gemma.py#L290)). · Daniel
23. [ ] **R14 read the answer aloud:** there's no code for it. · Varick
24. [ ] **R15 blur faces before saving:** only a `blurred` column exists in the database schema ([store.py:19](../remem/capture/store.py#L19)); there's no blur code. · Aziz

## Not covered here

- The hackathon-day steps in [demo.md](demo.md) (pre-show checklist, judge cue cards, backup video, submission, `v1-demo` tag) are left out, since that day has passed.
- The GPU path wasn't run (no torch in `.venv`), and GitHub wasn't checked for repo visibility or open issues.
