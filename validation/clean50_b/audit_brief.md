# Brief: coverage audit of a clean50 batch-B task (does the grader reject an incomplete fix and accept a different correct fix?)

Work in `/home/user/agent_benchmark_MVP/.claude/worktrees/clean50-b` (git worktree; absolute paths).
Do NOT run git commit/push/checkout, do NOT run `tasks/build_task.py`, do NOT edit `eval/`,
`bench/`, `hidden/`, `tasks/`. No model API calls. Write only under `validation/clean50_b/audit/`.

For each task id T (`sqlglot__pr<N>`) on your list:

1. Wait until `logs/clean50_b/build/done.txt` contains `<N> rc=0` and
   `tasks/prompts/T.md` exists (wait with `python3 -c "import time; time.sleep(60)"`; give up after
   40 minutes and report it).
2. Read the prompt `tasks/prompts/T.md` (what an agent sees), the reference patch
   `hidden/T/reference.patch`, and the hidden test changes
   (`python3 /tmp/claude-0/-home-user-agent-benchmark-MVP/b8c22da5-8169-5fa9-9492-f328502a7e61/scratchpad/prtests.py <N> 0 20000`).
3. Construct patches against the task's start state. The task image `sqlglot-bench:pr<N>` holds
   the start state in `/testbed` (a one-commit git repo). A convenient way to produce a patch:
   ```bash
   docker run --rm -i --network none sqlglot-bench:pr<N> bash -c 'cd /testbed && python - <<"PY"
   # edit files with Python here (read, replace, write)
   PY
   git diff' > validation/clean50_b/audit/T/<name>.patch
   ```
   Patches may only change files under `sqlglot/`.
   a. `incomplete.patch` — a WRONG patch of the kind a model could plausibly submit: it makes the
      examples shown in the prompt work (special-casing the shown inputs, or fixing only the main
      case) but misses at least one boundary that the prompt states as a rule and the hidden tests
      check. It must not simply be an empty or broken patch.
   b. `alternative.patch` — a CORRECT patch that implements the prompt's requirements in a way
      that is genuinely different from the reference patch (different location or mechanism, not a
      reformatting). Write it from the prompt, not by transforming the reference.
4. Grade each patch with the real grader (fresh container, hidden tests, full suite):
   ```bash
   python3 eval/evaluate.py --instance-id T --patch-file validation/clean50_b/audit/T/<name>.patch --out-dir validation/clean50_b/audit/T/<name> --workers 2
   ```
   Also check with `tasks/verify_prompt_examples.py`-style reasoning whether `incomplete.patch`
   really makes the prompt's bug examples pass: run the examples from
   `tasks/prompts/T.examples.json` against the patched tree in the task image and record how many
   pass (write the small script you use to `validation/clean50_b/audit/T/run_examples.sh` or `.py`).
5. Expected: `incomplete` -> not resolved (category `functional_fail` or similar), with the failing
   hidden test(s) named; `alternative` -> `resolved`. Record what actually happened. If the
   alternative patch is rejected, find out whether your patch is wrong (fix it once) or whether a
   hidden assertion pins something the prompt does not require (then this is a finding about the
   task: describe the assertion precisely). If you cannot construct one of the patches, say so
   and why; do not record it as passed.
6. Write `validation/clean50_b/audit/T/result.json`:
   ```json
   {"instance_id": "T",
    "incomplete": {"description": "...what it fixes and what it misses", "prompt_bug_examples_passing": "k/n",
                   "category": "...", "resolved": false, "f2p_passed": "a/b", "p2p_not_passed": 0,
                   "failing_hidden_tests": ["..."], "rejected_as_expected": true},
    "alternative": {"description": "...how it differs from the reference", "category": "...", "resolved": true,
                    "f2p_passed": "a/b", "p2p_not_passed": 0, "accepted_as_expected": true, "attempts": 1}
                   or {"not_constructed": true, "reason": "..."},
    "findings": ["anything about the task or prompt that a human should know"]}
   ```
Report back per task: the two outcomes with the grader's category, the failing tests for the
incomplete patch, and any finding. Be factual; say what you did not check.
