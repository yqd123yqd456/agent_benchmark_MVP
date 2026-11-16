# No-API reproduction checks run by the submission audit

Host: Windows 11, Git Bash, Docker Desktop 29.9.3 (16 CPUs, 16 GB), Python 3.11.9. Date 2026-11-16.
Logs: `logs/submission_smoke/`. No model API was called.

| Step | Command | Result |
|---|---|---|
| Rebuild the tables from raw results | the five commands in [README.md](README.md) | Ran; outputs are the committed files |
| Static checks | `python submission/scripts/check_submission.py` | 0 failed (warnings: pending tasks, missing records, `pr8026` flag) |
| Base image, current dependencies | `scripts/build_base.sh` | Built from the digest-pinned Python image; Python 3.12.16; `pip freeze` has the same packages and versions as `environment/expected-freeze.txt` (line order differs) |
| Base image, legacy dependencies | `scripts/build_base.sh legacy` | Built; same packages and versions as `environment/expected-freeze-legacy.txt` |
| Task image, validation and grader self-check for one task | `scripts/reproduce_one.sh 9088 submission_smoke` | **Failed** at `tasks/build_task.py`: extracting the source snapshot with `tar -C <Windows path>` does not work under native Windows Python. Not a defect of the task; the project requires Linux or WSL2 for this step |
| Same step on Linux (added later; GitHub Codespace, isolated empty Docker daemon, logs in `logs/submission_verify/`) | `scripts/reproduce_one.sh <PR> submission_verify` for PRs 8762, 8284, 7649, 7990, 8972, 8026; `tasks/build_task.py --window 9020 9024` plus `eval/selfcheck.py` for one composite | **Passed for 6 of 7 tasks** (`REPRODUCED`; self-check 21/21 or 22/22 cases OK). `reproduce_one.sh 8026` exited 2: the builder marks `pr8026` as not valid (collection error at base); its test lists and checksums still match and its self-check, run separately, is 22/22. Details in [VERIFY.md](VERIFY.md) |

Two things to know when repeating this:

- The first attempt built the base image but did not load it into Docker, because the host's
  default buildx builder used the `docker-container` driver. `BUILDX_BUILDER=desktop-linux` (or
  `default`) fixed it. `scripts/build_base.sh` does not pass `--load`.
- This audit therefore did **not** rebuild any task image, rerun any task validation or grade any
  patch in a container. The evidence for those steps is the recorded validation under
  `hidden/<task>/validation/`, the grader self-check records under `validation/cloud/selfcheck/`
  and the GitHub Actions runs, where every shard rebuilds its images and grades the reference patch
  before the model runs.

A smoke test of this size is not a re-validation of the whole set.
