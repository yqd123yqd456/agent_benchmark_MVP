#!/bin/bash
# usage (from the worktree root): bash validation/clean50_b/audit/sqlglot__pr8879/run_examples.sh [incomplete|alternative]
python3 validation/clean50_b/audit/run_examples.py sqlglot__pr8879 validation/clean50_b/audit/sqlglot__pr8879/${1:-incomplete}.patch
