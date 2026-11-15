# Runtime v2: bounded commands, phase timing, asynchronous grading

The first real pilot's Haiku runs spent approximately 643/674 and 427/489 seconds
executing shell commands and waiting. Repeated full-suite commands, 180-second
timeouts and explicit sleeps account for most of this time. These are trajectory
interval estimates, not evidence that Anthropic API responses took 8–11 minutes.

This change targets that overhead without reducing hidden-test or regression
coverage. It applies identically to every model. It incorporates upstream branch
commit `20ae52f`, including grader 1.1's patch path guards, and records the integrated
grader as version 1.2. Historical pilot artifacts are not rewritten.

## Changes

- The shared prompt recommends focused foreground tests and explains that full
  hidden/P2P evaluation occurs after submission. It discourages repeated full
  suites, background tests and fixed sleep delays; optional compiled-extension
  tests remain excluded by the existing supported test policy.
- Each tool command runs through a Python supervisor inside its existing Docker
  container. A separate process group is killed at the 180-second deadline and
  on normal shell exit, preventing ordinary background test children from leaking
  into later commands. Output and exit codes are preserved; a deadline returns
  124 with an explicit message. A failed/timed-out command cannot submit a patch.
- The host allows 15 additional seconds for supervisor output/cleanup. An in-flight
  command can still exceed the agent's total wall budget, as with the old harness.
  The process-group mechanism is resource cleanup, not a new security boundary
  against deliberately detached sessions. Docker remains the isolation boundary.
- Each instance writes `timing.jsonl`; final/live trajectories and round summaries
  include `runtime_protocol: sqlglot-runtime-v2`, model-query seconds, tool seconds
  and timeout counts. Model-query duration includes client/network/retry and small
  harness overhead; it is not server-only inference time. Commands are represented
  by a hash in the timing file and remain available in the original trajectory.
- Grading uses a bounded asynchronous thread pool (`--eval-jobs`). The coordinator
  continues refreshing status and observing other completions. A job is never
  scheduled twice while in flight; a grader exception is an infrastructure error.
- `--eval-cpus` and `--eval-memory` cap each scoring container and are recorded in
  `score.json`. They are separate from `--eval-workers` (pytest processes).
  The Codespaces launch script defaults to one scoring job, one CPU and 3 GiB,
  and uses matching resources for its pre-run reference check. More CPU can improve
  a test's latency; a cap primarily controls contention, not guaranteed speed.

The scorer retains fresh-container replay, full F2P/P2P requirements and the path
protection from Claude's parallel changes. No hidden tests or reference patches are
added to agent containers. The new asynchronous coordinator supersedes the separate
status-refresh thread introduced by commit `2d210cb`.

## Verification and next real run

Zero-API checks are in `bench/test_runtime.py`:

```bash
RUN_DOCKER_TESTS=1 .venv/bin/python -m unittest discover -s bench -p test_runtime.py -v
```

They cover descendant cleanup on timeout and success, preservation of exit/output
and upstream submission detection, nonblocking bounded scheduling, no duplicate
grades, trajectory/prediction write ordering, infrastructure-error classification,
and propagation of Docker resource limits.

Scripted runs use the actual mini-swe-agent batch runner, task containers and
fresh-container grader. Their outputs are separate from the real-model pilot:

- `runtime_v2_scripted_fix`: two concurrent scoring jobs on known PR 9088 fixes;
  initial runtime implementation before integrating upstream grader 1.1.
- `runtime_v2_scripted_empty`: four scripted empty submissions across both pilot tasks.
- `runtime_v2_merged_fix`: final integrated runtime and grader 1.2, known PR 9088 fix.
- Raw validation logs: `logs/runtime_v2/`.

Observed results on Codespaces (4 CPU), all with zero API spending:

- All 11 behavior tests passed, including three real Docker checks.
- Both initial known-fix jobs resolved: 2/2 F2P and no P2P failures each;
  their concurrent, 1-CPU scoring runs took 238.4 and 241.8 seconds.
- All four paired empty submissions were classified as `empty_patch`.
- The integrated grader 1.2 run resolved, with 2/2 F2P and no P2P failures;
  scoring at 2 CPU / 3 GiB took 173.4 seconds. This is not a controlled CPU scaling
  experiment: the runs had different overlap and grader versions.
- A final empty-submission smoke run passed after the environment-wrapper lifecycle
  adjustment. All run summaries and timing files were preserved; the archive passed
  a scan for the configured API credential values before download.

One CPU therefore limits contention but is not the fastest single-task grading
configuration. Recalibrate cloud throughput with the chosen CPU cap before committing
to a one-hour iteration. Neither the scripted agent timings nor these scoring timings
measure real Haiku speedup under the new prompt.

The next paid paired comparison can be launched from a Codespace login shell:

```bash
bash scripts/round2_start.sh "r3_runtime_v2_$(date -u +%Y%m%d_%H%M%S)"
```

This runs the same two tasks on Luna and Haiku using a new run directory. It keeps
the existing soft budget of $1.50 per provider, including access checks. It was
not launched as part of this script-editing task. Only after that run should we
claim a measured Haiku speedup or revise fleet capacity estimates. The new protocol
must be used for all compared models; do not pool old and new timings as identical
experimental conditions. Long sleeps are discouraged by the prompt, not silently
rewritten, and model compliance is not guaranteed.
