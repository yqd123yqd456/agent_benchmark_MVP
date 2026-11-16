# Haiku 复测对照：r2（旧运行器）与 r3（runtime v2）

日期：2026-11-15（UTC）。模型：`anthropic/claude-haiku-5-5`。题目：`sqlglot__pr9088`、`sqlglot__pr8007`
（都是开发题）。每个条件每题只跑了一次。

## 结论

- 两题在新旧两次运行里都是 `resolved`，F2P 全过，P2P 无回归。评分结果没有变化。
- agent 用时大幅下降：9088 从 673.8 秒降到 63.1 秒，8007 从 489.0 秒降到 130.2 秒。
- 下降几乎全部来自工具命令时间：旧运行里两题各有一次 180 秒超时和一次 170 秒的命令，新运行里
  最长的命令是 40–45 秒，没有超时。
- 每题只有一次运行，而且并发负载不同（旧 4 个 agent，新 2 个），所以这组数字不能当作
  runtime v2 加速幅度的估计。

## 对照表

| 指标 | 9088 旧 | 9088 新 | 8007 旧 | 8007 新 |
|---|---:|---:|---:|---:|
| 类别 | resolved | resolved | resolved | resolved |
| F2P | 2/2 | 2/2 | 1/1 | 1/1 |
| P2P 未通过 | 0 / 1559 | 0 / 1559 | 0 / 1155 | 0 / 1155 |
| score | 1.0 | 1.0 | 1.0 | 1.0 |
| grader 版本 | 1.0 | 1.2 | 1.0 | 1.2 |
| agent 用时（秒） | 673.8 | 63.1 | 489.0 | 130.2 |
| 其中模型请求（秒） | 27.1 | 18.8 | 59.8 | 68.2 |
| 其中工具命令（秒） | 643.4 | 44.3 | 427.0 | 61.8 |
| 最长单条命令（秒） | 180.1 | 40.3 | 180.1 | 45.4 |
| 命令超时次数 | 1 | 0 | 1 | 0 |
| API 调用 | 15 | 8 | 16 | 26 |
| API 费用（USD） | 0.005581 | 0.003487 | 0.011758 | 0.017282 |
| 评分用时（秒） | 140.1 | 213.1 | 117.4 | 154.9 |
| 提交补丁大小（字节） | 1079 | 701 | 5565 | 5495 |
| 修改的文件 | `sqlglot/parsers/sqlite.py` | 同左 | `sqlglot/parser.py`、`sqlglot/tokens.py` | 同左 |

旧运行的模型/工具时间拆分是从轨迹里相邻消息的时间戳算出来的（旧运行器不写 `timing.jsonl`）；
新运行的拆分直接取自 `timing.jsonl`。两种口径不完全相同。旧运行的“超时”按耗时 ≥175 秒的命令计数。

旧补丁在 grader 1.1 下重判过（`validation/cloud/regrade_r2_grader_1.1/haiku/`），两题仍是 `resolved`。

## 整轮

| 指标 | r2 旧 | r3 新 |
|---|---:|---:|
| 运行 ID | `r2_codespace_20261115_222042` | `r3_haiku_runtime_v2_20261115_235111` |
| 代码 | `7433850`（加本地启动修复） | `64dcbbe` |
| 启动的模型 | Luna + Haiku | 仅 Haiku |
| 同时运行的 agent 最大值 | 4 | 2 |
| 编排器总时长（秒） | 846 | 447 |
| Anthropic 费用（含访问检查，USD） | 0.017406 | 0.020836 |
| 预算（每个 provider，USD） | 1.50 | 1.50 |
| 基础设施重试 / API 重试日志 | 0 / 0 | 0 / 0 |
| 评分容器限制 | 未限制 CPU，1 个 pytest worker | 1 CPU、3 GiB，1 个 pytest worker |

## 读这些数字时要注意

- **评分变慢是配置造成的。** 新运行把评分容器限制在 1 CPU；同样设置下参考补丁的评分用了
  207 秒（9088）和 164 秒（8007），和 Haiku 补丁的 213 秒、155 秒相当。
- **8007 的调用数和费用上升了**（16 → 26 次，$0.0118 → $0.0173）。单次运行无法区分这是新提示的
  影响还是模型本身的波动。
- **两个条件同时变了三样东西**：提示和命令监督（runtime v2）、并发 agent 数（4 → 2）、是否有 Luna
  同机运行。这次复测不能把用时下降单独归因到其中任何一项。
- 9088 的新轨迹里有一次 `FormatError`（模型输出格式不合要求，被要求重发），没有影响提交。
- 新旧提交的补丁内容不同，改动的文件相同。

## 这次是怎么跑的

- Codespace `expert-chainsaw-wvwjv96x4q5hr75`，worktree `/workspaces/agent_benchmark_MVP_grading_refinement`，
  本地分支 `grading-refinement`。`git merge --ff-only origin/claude/amazing-hawking-eppntg` 成功快进到 `64dcbbe`
  （`grading-refinement` 的提交已全部包含在该分支里）。主检出没有改动。
- 运行前检查：`bench/test_runtime.py` 11 个测试通过（含 3 个 Docker 测试，零 API）；两个参考补丁在
  1 CPU / 3 GiB / 1 worker 下都判为 `resolved`；访问检查通过，花费 $0.000067。
- 密钥：Codespace 里只有 `CLAUDE_API_KEY`，在启动 shell 里映射为 `ANTHROPIC_API_KEY`，只检查了存在性。
  `OPENAI_API_KEY` 在该 shell 里被 unset，Luna 没有启动。
- 启动命令：

```bash
.venv/bin/python bench/round.py --run-id r3_haiku_runtime_v2_20261115_235111 \
  --instances sqlglot__pr9088 sqlglot__pr8007 --condition haiku=anthropic/claude-haiku-5-5 \
  --provider-budget 1.5 --agent-workers 2 --agent-cpus 1 --agent-memory 3g \
  --eval-jobs 1 --eval-workers 1 --eval-cpus 1 --eval-memory 3g \
  --step-limit 40 --wall-time 900 --poll-seconds 2
```

- 任务镜像沿用旧运行时在 Codespace 上构建的镜像，没有重建。镜像 ID 与 `hidden/*/spec.json` 里记录的
  （云容器构建的）不同，旧运行也是如此。

## 没有做的

- 没有提交或推送任何内容。新运行的输出都是 worktree 里的未跟踪文件：
  `runs/`、`results/`、`logs/rounds/`、`dataset/` 下以 `r3_haiku_runtime_v2_20261115_235111` 命名的目录，
  以及 `logs/rounds/r3_haiku_precheck/`（参考补丁检查）。`logs/rounds/LATEST` 被改为指向新运行。
- 没有运行仓库的 `round_commit.sh` 凭据扫描；只对新输出做了一次 `sk-ant-` 模式搜索，没有命中。
- worktree 里还留有两个本次产生但没用上的未跟踪项：`scripts/round2_start_haiku.sh`（早先从
  `round2_start.sh` 派生的仅 Haiku 启动脚本，运行到安装依赖时被停掉，没有调用模型）和
  `logs/rounds/r2_haiku_retest_20261115_234240/`（它的启动日志）。
