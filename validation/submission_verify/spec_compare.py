import json, sys, hashlib
iid, out = sys.argv[1], sys.argv[2]
a = json.load(open(f"hidden/{iid}/spec.json")); b = json.load(open(f"{out}/hidden/{iid}/spec.json"))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
rows = {k + " identical": a.get(k) == b.get(k) for k in ("FAIL_TO_PASS", "PASS_TO_PASS", "reference_not_passing", "flaky_excluded", "hidden_test_files", "deleted_test_files")}
for f in ("reference.patch", "tests.tar", "deleted.txt"):
    rows[f + " identical"] = sha(f"hidden/{iid}/{f}") == sha(f"{out}/hidden/{iid}/{f}")
rows["validation.valid identical"] = a["validation"]["valid"] == b["validation"]["valid"]
for k, v in rows.items(): print(f"{'OK  ' if v else 'DIFF'} {k}")
print("committed: f2p=%d p2p=%d flaky=%d ref_not_passing=%s valid=%s eval_version=%s" % (len(a["FAIL_TO_PASS"]), len(a["PASS_TO_PASS"]), len(a["flaky_excluded"]), a["reference_not_passing"], a["validation"]["valid"], a["validation"]["eval_version"]))
print("here:      f2p=%d p2p=%d flaky=%d ref_not_passing=%s valid=%s eval_version=%s" % (len(b["FAIL_TO_PASS"]), len(b["PASS_TO_PASS"]), len(b["flaky_excluded"]), b["reference_not_passing"], b["validation"]["valid"], b["validation"]["eval_version"]))
print("committed admission_notes:", a.get("admission_notes")); print("here admission_notes:     ", b.get("admission_notes"))
print("counts here:", [(r["state"], r["run"], r["pytest_exit_code"], r["counts"]) for r in b["validation"]["summary"]])
print("REPRODUCED" if all(rows.values()) else "MISMATCH")
