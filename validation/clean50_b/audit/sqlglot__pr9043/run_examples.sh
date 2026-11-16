#!/bin/bash
# usage (from the worktree root): bash validation/clean50_b/audit/sqlglot__pr9043/run_examples.sh [incomplete|alternative]
python3 validation/clean50_b/audit/run_examples.py sqlglot__pr9043 validation/clean50_b/audit/sqlglot__pr9043/${1:-incomplete}.patch
