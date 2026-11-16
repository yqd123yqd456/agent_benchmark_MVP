#!/usr/bin/env bash
# Runner for the remaining sampled tasks (kept outside the repo; commands are recorded in VERIFY.md).
cd "$(dirname "$0")/../.."  # DOCKER_HOST pointed at the isolated daemon (see submission/VERIFY.md)
OUT=validation/submission_verify; LOG=logs/submission_verify
for pr in 8284 7649 7990 8972 8026; do
  scripts/reproduce_one.sh $pr submission_verify > logs/submission_verify/reproduce_one_pr$pr.out 2>&1; echo "reproduce_one $pr exit=$?" | tee -a $LOG/exit_codes.txt
  validation/submission_verify/extra_checks.sh task sqlglot__pr$pr > $LOG/leak_pr$pr.txt 2>&1; echo "extra_checks pr$pr exit=$?" | tee -a $LOG/exit_codes.txt
done
# Composite task: same steps as reproduce_one.sh, with the --window entry point used by scripts/build_windows.sh
( time python3 tasks/build_task.py --repo-dir .cache/sqlglot --window 9020 9024 --base-runs 2 --runs 2 \
    --hidden-root $OUT/hidden --tasks-dir $OUT/instances ) > $LOG/build_task_w9020_9024.log 2>&1; echo "build_task w9020_9024 exit=$?" | tee -a $LOG/exit_codes.txt
( time python3 eval/selfcheck.py --instance-id sqlglot__w9020_9024 --hidden-root $OUT/hidden \
    --out-dir $OUT/selfcheck ) > $LOG/selfcheck_w9020_9024.log 2>&1; echo "selfcheck w9020_9024 exit=$?" | tee -a $LOG/exit_codes.txt
validation/submission_verify/extra_checks.sh task sqlglot__w9020_9024 > $LOG/leak_w9020_9024.txt 2>&1; echo "extra_checks w9020_9024 exit=$?" | tee -a $LOG/exit_codes.txt
