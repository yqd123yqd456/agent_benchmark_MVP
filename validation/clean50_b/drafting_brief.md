# Brief: review candidates and write prompts for clean50 batch B (easy/mid single-PR SQLGlot tasks)

Work in `/home/user/agent_benchmark_MVP/.claude/worktrees/clean50-b` (a git worktree; absolute
paths). Do NOT run git commit/push/checkout, do NOT run `tasks/build_task.py`, do NOT edit
`eval/`, `bench/`, `hidden/`, `tasks/build_task.py`, or files of PRs that are not on your list.
Do not call any model API and do not start benchmark runs.

Each task is one merged PR of tobymao/sqlglot. An agent gets the repository at the PR's parent
commit plus YOUR prompt, may change files under `sqlglot/` only, and is graded by the PR's hidden
tests (post-fix test files) plus the regression suite. This batch must be CLEAN: a correct
solution written from the prompt alone must pass, and a reasonable alternative implementation
must not be rejected by tests that pin internals.

Batch categories (by the main user-observable behaviour, not by which file changes):
- B1: scope resolution, type inference, local optimizer rules.
- B2: expression API, error handling, boundary input.
- A (NOT ours, another thread owns it): normal parse/generate output and cross-dialect transpilation.

## Read first (5 minutes)
- `tasks/rounds/r3_selection.md`, section "Prompt rules (version 2)"
- One finished example of style: `tasks/prompts/sqlglot__pr8395.md` + `.examples.json`
- Docstring of `tasks/verify_prompt_examples.py` (example format)

## Material per PR (N = PR number)
1. Upstream texts. Fetch with your web fetch tool:
   `https://github.com/tobymao/sqlglot/pull/N` (title, author's description, linked issue number),
   then the linked issue `https://github.com/tobymao/sqlglot/issues/M` if there is one.
   (`api.github.com` is refused; use the html pages. If a page cannot be fetched, record that.)
2. Local diff and tests:
   ```bash
   python3 /tmp/claude-0/-home-user-agent-benchmark-MVP/b8c22da5-8169-5fa9-9492-f328502a7e61/scratchpad/prdiff.py N 12000
   python3 /tmp/claude-0/-home-user-agent-benchmark-MVP/b8c22da5-8169-5fa9-9492-f328502a7e61/scratchpad/prtests.py N 0 20000
   ```
   (the second prints all added test lines; add `sqlglot/` as a 4th argument for the full source diff).
   `.cache/sqlglot` is the upstream clone (its HEAD is much newer than the task's base commit).

## Step 1: decide whether the candidate is clean (write the verdict even if you exclude it)
Exclude (verdict "exclude", concrete reason) when any of these holds:
- main behaviour is category A (plain parse/generate/transpile output);
- a hidden assertion pins an internal class name, private attribute, argument name or exact
  internal tree shape that is not a necessary public interface and that a correct alternative
  implementation could reasonably do differently;
- the expected outputs encode a policy that can only be stated by copying a large table or the
  reference implementation;
- an exact output string is one arbitrary choice among several correct ones and the issue/PR text
  does not define it;
- the fix is a revert, depends on a known-broken reference, or is an intentional breaking change;
- neither the issue nor the PR description is enough to state the requirement;
- the added tests only repeat the public example, with no meaningful extra boundary (say what the
  hidden tests cover beyond what the prompt would show);
- the hidden test file gains a top-level import that does not exist on the base state (the whole
  file then fails to import, inflating FAIL_TO_PASS) while only one real requirement is tested.
Public API names (e.g. `sqlglot.optimizer.annotate_types.annotate_types`, `exp.Literal.is_int`,
`sqlglot.executor.execute`, documented exception classes such as `ParseError`) are fine and may be
named in the prompt.

## Step 2 (only for "keep"): write the prompt
- Draft from the issue / PR description: the problem as a user sees it and the expected
  behaviour. Use the hidden tests only to check that the prompt determines every assertion.
- English. Title line first. Behaviour, necessary public interfaces, compatibility and edge
  requirements. No file names or function names of the fix, no implementation steps, no reference
  patch content.
- Every hidden assertion must map to a sentence or rule in the prompt. Show at most 2 examples
  per distinct output pattern and state the rule for the rest; do not list every hidden input.
  Do not make it vague to add difficulty.
- If the expected value is an exact string, make sure the prompt (or existing documented
  behaviour of sqlglot) determines it.

## Files to write per PR
- `validation/clean50_b/sources/prN.md`: URLs fetched, issue number, and a SHORT paraphrase of
  the issue and PR description (a few short quotes at most; do not paste pages).
- `validation/clean50_b/notes/prN.json`:
  ```json
  {"pr": N, "verdict": "keep" | "exclude", "reason": "...", "category": "B1" | "B2" | "A",
   "behaviour_class": "short label, e.g. alias shadowing / type propagation / exception type / empty input",
   "sources": {"pr_url": "...", "issue": M or null, "issue_url": "..." or null,
               "pr_description_sufficient": true|false, "fetch_problems": "..." or null},
   "assertion_map": [{"hidden_assertion": "short description", "prompt_basis": "which sentence/rule/example"}],
   "internal_names_asserted": [], "undisclosed_boundaries": ["hidden cases not shown as examples but covered by a stated rule"],
   "collection_induced_f2p": false, "risks": [],
   "examples_verified": true | false | "build not finished", "examples_ok": "k/n"}
  ```
- For "keep" only: `tasks/prompts/sqlglot__prN.md` and `tasks/prompts/sqlglot__prN.examples.json`
  (list of `{"code": "...python; value of the LAST expression is printed with str()...",
  "expected": "...", "holds_on_base": false}`; 3 to 6 examples; an exception counts as
  `<ExceptionTypeName>`; bug examples must NOT hold on base and MUST hold with the reference;
  include at least one `"holds_on_base": true` example of behaviour that must be preserved when
  the prompt states one).

## Verifying examples (only "keep")
Builds run in the background. A task is built when `logs/clean50_b/build/done.txt` contains the
line `N rc=0` (another rc = build failed or not admitted: record it in the notes under `risks`,
keep your verdict, move on). Then run
```bash
python3 tasks/verify_prompt_examples.py --instance-id sqlglot__prN
```
Every line must start with `OK`. On `FAIL` fix the example or `holds_on_base`, or the prompt if
the prompt statement was wrong; never bend an expectation so that the prompt becomes untrue.
If the build is not finished, continue with your next PR and come back; wait with
`python3 -c "import time; time.sleep(60)"` (shell `sleep` is blocked). Give up waiting for one
build after about 30 minutes in total and record "build not finished".
Also read the last line of `logs/clean50_b/build/build_task_prN.log` (`n_f2p`, `flaky`,
`reference_not_passing`) and record anomalies (n_f2p far above the number of added tests =
import-induced inflation).

## Report back
One line per PR: PR, verdict (+ reason if exclude), category, examples k/n OK or not verified,
issue number used, and anything you could not check. Be factual.
