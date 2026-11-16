# dev20_gha_20261116: 20 development tasks x Luna / Haiku / Sonnet on GitHub Actions

Unified-protocol retest of the development set. These 20 tasks are development tasks and are
excluded from the final benchmark set. Earlier rounds are kept unchanged elsewhere in `runs/` and
`results/`; nothing from them is counted here.

- Summary: `summary.md` / `summary.json`; assignment of tasks to shards: `assignment.json`
  (`plan_d1.json`, `plan_d2.json` are the plans the two dispatches actually used).
- Manifest: `tasks/rounds/dev20_actions.json`. Grader 1.3, runtime protocol v2, mini-swe-agent 2.4.6.
- Dispatch d1: workflow run 43787401954, code f0bf121e8fc4a2055956ede2546d057ab945c770 (58 runs recorded).
- Dispatch d2: workflow run 43790532814, code 554d6694fd81879bef1e699c8a5e3b2d7ce3c3af (2 runs).
  The only code difference is the evidence scan in `scripts/actions_shard.py finalize`.

## The two runs of d1 that left no evidence

`sqlglot__pr8389__luna` and `sqlglot__pr8905__luna` finished in d1 and were graded `resolved`
on their runners (visible only in the job log of run 43787401954), but a generic credential
pattern matched inside their trajectories and the upload of their evidence was blocked. The
exact-value check for the job's API keys had not matched. The runners are gone, so these two
runs have no trajectory, patch or score file and are not counted. Their API cost is not in the
cost estimate (each run was capped at USD 0.10).

Both were run again in d2 and those are the recorded results: pr8389/luna `resolved`,
pr8905/luna `functional_fail`. For pr8905/luna the lost run and the recorded run disagree.
