"""Feasibility probe: for recent sqlglot commits touching both src and tests,
check hidden-test FAIL at parent (base) and PASS at the fix commit."""
import subprocess, sys, json, re, os
REPO, PY = sys.argv[1], sys.argv[2]; N = int(sys.argv[3])
def git(*a, check=True):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=check).stdout
def run_tests(files):
    p = subprocess.run([PY, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", *files], cwd=REPO,
                       capture_output=True, text=True, timeout=300)
    return p.returncode, p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
commits = git("log", "--first-parent", "--format=%H\t%s", "-n", "400", "origin/main").splitlines()
out, seen = [], 0
for line in commits:
    sha, subj = line.split("\t", 1)
    files = git("diff", "--name-only", f"{sha}^", sha).split()
    src = [f for f in files if f.startswith("sqlglot/") and f.endswith(".py")]
    tests = [f for f in files if re.match(r"tests/(dialects/)?test_\w+\.py$", f) and f != "tests/test_sqlglotc.py"]
    other = [f for f in files if f not in src and f not in tests]
    seen += 1
    if not src or not tests or other: continue
    git("checkout", "-q", "-f", f"{sha}^"); git("clean", "-fdq", "tests", "sqlglot")
    git("checkout", "-q", sha, "--", *tests)             # base + hidden tests
    rc_base, s_base = run_tests(tests)
    git("checkout", "-q", "-f", sha)                      # reference solution
    rc_fix, s_fix = run_tests(tests)
    stat = git("diff", "--shortstat", f"{sha}^", sha, "--", *src).strip()
    out.append(dict(sha=sha[:10], subject=subj, src=src, tests=tests, base_rc=rc_base, fix_rc=rc_fix,
                    valid=(rc_base == 1 and rc_fix == 0), src_stat=stat))
    print(json.dumps(out[-1]), flush=True)
    if len(out) >= N: break
v = sum(o["valid"] for o in out)
print(f"SUMMARY scanned_commits={seen} candidates={len(out)} valid={v}")
