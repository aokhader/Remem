# Evaluation results

Run: 2026-12-13T18:38:31-08:00
Dataset: `eval/test_set.csv` (40 queries); recording date: 2026-12-13; TZ: America/Los_Angeles.
Mode: HTTP localhost (excludes tunnel). Backend: gemma.

| README metric | Measured value |
|---|---|
| Latest-sighting accuracy (28 present queries) | 100.0% |
| False-found count (8 never-seen queries) | 1 |
| Median seconds per answer (localhost, excludes tunnel) | 0.0619 s |

This script's thresholds: Z_MIN=4.5, Z_ACT=5.0. An HTTP run uses the server's own, which /status doesn't report: start both from the same checkout and environment.
Present scored: 28; request/answer errors: 0.
Recall: 0 correct / 4 scored, separately.
Accuracy uses visit-window overlap. Visually review all 28 returned frames: an in-window frame
that does not show the object is still wrong. Timing includes transport failures/timeouts;
those are counted as errors and never-seen errors count as false-found.
Details (local, ignored): `eval/results/answers.json`.
