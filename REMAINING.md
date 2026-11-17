# Known gaps and next steps

State on 2026-11-16. The benchmark is complete as described in the README: 100 tasks, 300 of 300
task × model records, grader 1.4, no infrastructure error.

## Benchmark quality

1. **Saturation at the top.** Claude Haiku 5.5 resolves 94 of 100 tasks. Harder tasks, and a
   stronger model for calibration, are the main next step.
2. **One run per task and model.** 6 of 75 repeated pairs changed outcome, so single-task
   differences are within run-to-run noise.
3. **No held-out split.** Every task was run during development; the harder groups were added
   after the first tasks turned out close to the ceiling.
4. **Overlap.** Eight single-PR tasks are also parts of composite tasks (listed in the manifest).
5. **Prompts.** 75 of 100 prompts were drafted by AI; human review is not recorded.
6. **Alternative correct solutions** were audited on a few clean tasks only.
7. **Contamination.** Tasks are public pull requests from 2026; model training cut-offs were not
   checked and there is no canary string.

## Validation depth

8. From-scratch rebuild on Linux and the grader self-check were run on a sample of 7 tasks
   (`submission/VERIFY.md`), not on all 100.
9. 33 tasks were validated with one start-state run instead of two.
10. `sqlglot__pr8026`: the hidden test file does not import on the start state, so its 85 target
    tests move together and its partial score carries no information.

## Evidence and housekeeping

11. A composite replicate run on GitHub Actions (workflow run 43803133386, 14 composites × 3
    models) finished but its artifacts were never committed. It would document run-to-run variance.
12. The manifest and protocol files still carry the status `proposed_not_frozen`.
13. (closed)
14. `scripts/build_base.sh` does not pass `--load`; on hosts whose default buildx builder uses the
    `docker-container` driver, set `BUILDX_BUILDER=default` first.
15. Task builds need Linux or WSL2; they fail under native Windows Python.

## Task pool not in the 100

16. 12 clean batch-B tasks (positions 9–20 of `tasks/rounds/clean50_b.txt`) are complete and were
    run, but are outside the selected set.
17. `sqlglot__pr7638` has no prompt; six round-5 candidates were removed before their validation
    finished (`tasks/rounds/r5_stop_snapshot.json`).
