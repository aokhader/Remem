# Frame review of the Dec 13 test-set run

Written after looking at every returned frame, not generated. `eval/run_testset.py` never touches this file;
its own output is `eval/results/summary.md`.

Run: 2026-12-13T17:07:42-08:00
Dataset: `eval/test_set.csv` (40 queries); recording date: 2026-12-13; TZ: America/Los_Angeles.
Mode: HTTP localhost (excludes tunnel). Backend: gemma, bf16, RTX 2000 Ada Laptop.
Day: wallet.mov, daily.mp4, whiteboard.mp4, all-props.mp4, props-2.mp4, props-2-end.mp4 replayed in that
order into a fresh `data/replay-day1`: 672 frames, 571 embedded, 101 duplicates, 0 failed, 0 dropped.

| README metric | Measured value |
|---|---|
| Latest-sighting accuracy (28 present queries) | 82.1% (23/28) by returned frame; the script's visit-window overlap gives 100% |
| False-found count (8 never-seen queries) | 1 |
| Median seconds per answer (localhost, excludes tunnel) | 0.0587 s (first query after a restart: 0.55 s) |

Thresholds: Z_MIN=4.5, Z_ACT=5 (starting value, not tuned). With all 40 queries the sweep finds no valid
pair, because passport fails at every cutoff; without T25 it picks Z_MIN=4.5 and Z_ACT=4.5. Request/answer errors: 0.
Recall: 0 correct / 4 scored, separately: `recall()` still returns nothing (R13 isn't built).

## Review of the 28 returned frames

| Queries | Returned frame | Verdict |
|---|---|---|
| T01-T03 keys | 586, second table | right (T01, T03 as MAYBE, z 4.68) |
| T04-T06, T34 glasses | 651 | right |
| T07-T09, T33, T36 water bottle | 626, **old spot** on the table | **wrong**: it was on the yellow chair 2 s later, and the two spots merged into one visit |
| T10-T12 wallet | 669, newest spot | right |
| T13-T15 earbuds case | 569, at the frame's left edge | right (T13, T15 as MAYBE, z 4.90) |
| T16-T18 charger | 565, newest spot | right |
| T19-T21 notebook | 617, newest spot | right |
| T22-T24, T35 cup | 572 | right |

False find: T25 passport returns frame 672 at z 9.72, the wallet with PASSPORT embossed on its cover.
No cutoff can reject it. The other 7 never-seen queries return none (highest: hair dryer, z 4.38).

Z_MIN was chosen on these same queries, and the margin is thin (4.38 wrong vs 4.68 right),
so these numbers are optimistic for a new recording.

Commands and input descriptions: `remem/index/README.md` and `context/data.md`.
