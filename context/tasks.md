# Open tasks

Checked against the code on `main` at `ca8074e` (PR #9) on 2026-12-03. Every branch is merged, so all open work is on `main`. Sorted by priority: Must items first, then bug fixes, checks, tracker cleanup, and optional (Could) items last. Owners follow the slice split in [progress.md](progress.md).

## Must items, not finished

1. [x] **Record the test-set props.** 25 of the 28 find queries in [test_set.csv](../eval/test_set.csv) ask about objects that appear in no recording: water bottle, sunglasses, mug, notebook, keys, earbuds case and charger. [ground_truth.csv](../eval/ground_truth.csv) only covers the wallet, backpack, doors, whiteboard and campus landmarks. Items 2–5 can't happen until this is done. · Aziz · Done Dec 13: `all-props.mp4` (earbuds case, wallet, charger), `props-2.mp4` (cup, keys, water bottle, notebook, glasses), `props-2-end.mp4` (wallet), start clocks 16:40/16:41/16:42. Glasses and a cup stand in for sunglasses and the mug
2. [x] **Fill `expected_window`** for all 40 rows of `test_set.csv` from `ground_truth.csv`. · Varick · Done Dec 13 on `props-test-set`: 40 of 40, exact visible times; wording changes are in [data.md](data.md)
3. [ ] **Tune `Z_MIN` / `Z_ACT`.** Dec 13: `Z_MIN` = 4.5 (sweep: keeps all 28 present queries, rejects every never-seen one except passport; thin margin, best wrong 4.38 vs keys 4.68). `Z_ACT` stays 5 for now: the sweep picks 4.5, but the water bottle's old spot scores 5.82. Left: record a separate clip with ≥ 15 s between a prop's two spots, then settle `Z_ACT`. · Daniel
4. [x] **Fill in the 3 test-set numbers in the README.** · Daniel · Done Dec 13: 23/28, 1 false find (passport → the PASSPORT wallet), 0.06 s median; review in [review-dec13.md](../eval/review-dec13.md)
5. [x] **Pass gate 2 (demo row 2):** "where are my keys" answered correctly end to end on a replayed day. · All · Done Dec 13: right frame on the `/ask` page twice in a row (MAYBE, "27 min ago · 4:41 PM", 0.9 s then 0.2 s), laptop browser, not the iPhone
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

14. [ ] **Demo rows 1–6:** only row 2 has passed twice, on replay. Row 3 needs sunglasses on camera. Row 4 (passport) fails while the wallet with PASSPORT on its cover is in view, so keep that wallet off camera. · All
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
