# gpt-5.4-mini on 35 single-PR development tasks (mini54)

日期：2026-11-16（UTC）。模型 `openai/gpt-5.4-mini`（返回的模型 id `gpt-5.4-mini-2026-03-17`），条件名 `mini54`。每题只跑一次。

运行：`mini54_20261116_035644_a`（Codespace `musical-spork`，18 题）、`mini54_20261116_035644_b`（`literate-lamp`，17 题）。代码 `3f11de8`，评分器 1.4。

## 设置

- 每题 40 次模型调用、agent 墙钟 900 秒、单条命令 180 秒；agent 容器 1 CPU / 3 GiB / 无网络；每台 4 个 agent 并发。
- 评分：评分器 1.4，单队列（`--eval-jobs 1`），2 个 pytest 进程，评分容器 2 CPU / 4 GiB，评分超时 900 秒。
- 预算：每台 8.50 美元（每题上限约 0.45 / 0.48 美元）。参数与 `scripts/single_model_shard.sh` 相同；直接调用 `bench/round.py`，因为参考补丁检查刚在同一机器、同一提交、同一评分器上做过（见下）。
- 清单：`tasks/rounds/mini54_shard_a.txt`、`mini54_shard_b.txt`、`mini54_shards.json`。分组内按 id 排序后交替分配。

### 中止的第一次运行

第一次运行 `mini54_20261116_034221_{a,b}` 每台预算 2 美元，`bench/round.py` 由此给每题设的费用上限约 0.105 / 0.112 美元。gpt-5.4-mini 每次调用 0.002–0.006 美元，几道题在 19–26 次调用时就因费用上限以 `LimitsExceeded` 结束，限制条件和之前 Luna/Haiku 轮次（40 次调用先到）不同。经同意把总预算放宽到 20 美元以内后，第一次运行在约 2 分钟时被中止并整轮重跑。它的产物原样保留，带 `ABORTED` 标记，不计入结果。它已评分的 7 道里，7263 和 7631 当时是 `functional_fail`、重跑后 `resolved`（两次都是正常提交，不是被截断），可见同一模型单次结果有波动。

参考补丁检查：35 道全部在本机用评分器 1.4 评过一次并得到 `resolved`，记录在 `logs/rounds/mini54_20261116_034221_{a,b}/reference_*.json`。没有跳过任何一道。

## 逐题结果

| 题目 | 分组 | 台 | 退出状态 | 类别 | F2P | 回归 | 调用 | 费用 USD | agent 秒 | 评分秒 |
|---|---|---|---|---|---|---|---|---|---|---|
| pr6665 | 最早 5 道 | a | Submitted | fail_and_regression | 0/1 | 1 | 28 | 0.134 | 94.5 | 50.0 |
| pr7631 | 最早 5 道 | b | Submitted | resolved | 1/1 | 0 | 8 | 0.022 | 21.9 | 44.8 |
| pr8007 | 最早 5 道 | a | Submitted | regression | 1/1 | 2 | 23 | 0.122 | 70.5 | 39.1 |
| pr8389 | 最早 5 道 | b | Submitted | functional_fail | 0/1 | 0 | 8 | 0.030 | 35.4 | 36.5 |
| pr9088 | 最早 5 道 | a | Submitted | resolved | 2/2 | 0 | 10 | 0.029 | 30.8 | 63.0 |
| pr8260 | 易 | b | Submitted | resolved | 2/2 | 0 | 9 | 0.055 | 29.4 | 37.6 |
| pr8762 | 易 | a | Submitted | resolved | 1/1 | 0 | 15 | 0.079 | 58.1 | 50.8 |
| pr8769 | 易 | b | Submitted | resolved | 1/1 | 0 | 6 | 0.013 | 28.3 | 50.2 |
| pr8825 | 易 | a | Submitted | resolved | 1/1 | 0 | 8 | 0.023 | 27.1 | 57.6 |
| pr8994 | 易 | b | Submitted | resolved | 1/1 | 0 | 11 | 0.034 | 44.0 | 56.3 |
| pr8284 | 中 | a | Submitted | functional_fail | 0/1 | 0 | 10 | 0.053 | 37.9 | 37.8 |
| pr8369 | 中 | b | Submitted | resolved | 2/2 | 0 | 16 | 0.054 | 56.7 | 36.7 |
| pr8632 | 中 | a | Submitted | resolved | 2/2 | 0 | 8 | 0.031 | 27.7 | 56.8 |
| pr8905 | 中 | b | Submitted | resolved | 1/1 | 0 | 7 | 0.037 | 25.1 | 54.5 |
| pr8952 | 中 | a | Submitted | functional_fail | 0/1 | 0 | 12 | 0.040 | 34.1 | 58.7 |
| pr6876 | 难 | b | Submitted | functional_fail | 0/1 | 0 | 25 | 0.084 | 66.3 | 50.8 |
| pr7263 | 难 | a | Submitted | resolved | 1/1 | 0 | 7 | 0.025 | 21.1 | 50.3 |
| pr7649 | 难 | b | Submitted | functional_fail | 0/1 | 0 | 13 | 0.073 | 76.7 | 43.3 |
| pr8044 | 难 | a | Submitted | functional_fail | 0/1 | 0 | 14 | 0.062 | 51.7 | 41.7 |
| pr8596 | 难 | b | Submitted | functional_fail | 0/1 | 0 | 13 | 0.044 | 50.9 | 50.0 |
| pr7280 | 难单题 | a | Submitted | resolved | 1/1 | 0 | 12 | 0.047 | 33.6 | 51.8 |
| pr7549 | 难单题 | b | LimitsExceeded | empty_patch | 0/1 | — | 40 | 0.226 | 129.7 | — |
| pr7630 | 难单题 | a | Submitted | fail_and_regression | 2/3 | 3 | 31 | 0.143 | 101.3 | 44.8 |
| pr7690 | 难单题 | b | Submitted | functional_fail | 0/1 | 0 | 17 | 0.094 | 63.2 | 46.3 |
| pr7729 | 难单题 | a | LimitsExceeded | empty_patch | 0/2 | — | 40 | 0.243 | 190.5 | — |
| pr7796 | 难单题 | b | LimitsExceeded | empty_patch | 0/1 | — | 40 | 0.203 | 174.0 | — |
| pr7990 | 难单题 | a | Submitted | functional_fail | 0/1 | 0 | 37 | 0.161 | 116.3 | 43.8 |
| pr8026 | 难单题 | b | Submitted | fail_and_regression | 0/85 | 25 | 23 | 0.120 | 98.5 | 22.0 |
| pr8321 | 难单题 | a | Submitted | functional_fail | 4/7 | 0 | 11 | 0.061 | 43.9 | 39.8 |
| pr8395 | 难单题 | b | RepeatedFormatError | empty_patch | 0/2 | — | 40 | 0.204 | 151.5 | — |
| pr8588 | 难单题 | a | Submitted | functional_fail | 0/3 | 0 | 17 | 0.104 | 79.6 | 52.8 |
| pr8896 | 难单题 | b | Submitted | functional_fail | 0/1 | 0 | 20 | 0.117 | 98.1 | 55.1 |
| pr8972 | 难单题 | a | Submitted | functional_fail | 0/1 | 0 | 28 | 0.139 | 111.8 | 60.4 |
| pr8978 | 难单题 | b | Submitted | functional_fail | 0/3 | 0 | 21 | 0.104 | 68.7 | 57.2 |
| pr8995 | 难单题 | a | RepeatedFormatError | empty_patch | 0/2 | — | 14 | 0.068 | 50.5 | — |

“回归”是 P2P 未通过数；没有提交补丁的运行没有评分，记为 —。

## 按分组的解决率

| 分组 | 题数 | mini54 | Luna | Haiku | Luna/Haiku 来源 |
|---|---|---|---|---|---|
| 最早 5 道 | 5 | 2/5 | 5/5 | 5/5 | dev20_gha_20261116（GitHub Actions，评分器 1.3） |
| 易 | 5 | 5/5 | 5/5 | 5/5 | dev20_gha_20261116（GitHub Actions，评分器 1.3） |
| 中 | 5 | 3/5 | 4/5 | 5/5 | dev20_gha_20261116（GitHub Actions，评分器 1.3） |
| 难 | 5 | 1/5 | 4/5 | 5/5 | dev20_gha_20261116（GitHub Actions，评分器 1.3） |
| 难单题 | 15 | 1/15 | 9/15 | 12/15 | r4_hardsingle_20261116_022738（Codespace，评分器 1.3） |
| 合计 | 35 | 12/35 | 27/35 | 32/35 | |

- 之前的 Luna/Haiku 结果是评分器 1.3 评的，这一轮是 1.4。1.4 只会把原来的 `resolved` 变成 `regression`（F2P/P2P 之外的测试失败也挡住 `resolved`），不会让失败变成通过；这一轮唯一受 1.4 新规则影响的记录是 8026（本来就 0/85）。
- 最早 5 道和 round 3 的 15 道，之前三模型的结果是在 GitHub Actions 上跑的，机器不同，耗时不能和这里直接比较。
- 每题每个模型只跑一次，看不出同一模型的波动（中止的第一次运行里已经有两道结果翻转）；35 道开发题不能用来估计正式题集的解决率，也不足以比较模型能力。

## 失败归因（初步）

| 题目 | 分组 | 类别 | 归因 |
|---|---|---|---|
| pr6665 | 最早 5 道 | fail_and_regression | 模型做错：限定列时多出 `_0` 之类的列，并引入 1 个回归（`test_qualify_columns`） |
| pr8007 | 最早 5 道 | regression | 模型做错：改了 tokenizer，F2P 通过但 Teradata 的 `CHARACTER SET LATIN …` 解析坏了（2 个回归） |
| pr8389 | 最早 5 道 | functional_fail | 模型做错：化简丢了括号，`-(a + b)` 输出成 `-a + b`，改变了语义 |
| pr8284 | 中 | functional_fail | 模型做错：期望 `CAST(1 AS INT)`，输出 `CAST(1 AS "int")` |
| pr8952 | 中 | functional_fail | 模型做错：期望 `REGEXP_REPLACE('abcb', 'b')`，输出多了第三个参数 `''` |
| pr6876 | 难 | functional_fail | 模型做错：目标语句仍报 `ParseError` |
| pr7649 | 难 | functional_fail | 模型做错：多输出了 `FORMAT JSON`（Luna 上一轮在同一题也失败） |
| pr8044 | 难 | functional_fail | 模型做错：目标语句仍报 `ParseError: Expected END IF` |
| pr8596 | 难 | functional_fail | 模型做错：期望补上 `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`，补丁没加 |
| pr7549 | 难单题 | empty_patch | 超限：用满 40 次调用，没有提交；其中 6 次是不含工具调用的回复（格式错误） |
| pr7630 | 难单题 | fail_and_regression | 模型做错：类型被重复输出（`:> LONGTEXT :> LONGTEXT`），另有 3 个回归 |
| pr7690 | 难单题 | functional_fail | 模型做错：目标语句仍报 `ParseError` |
| pr7729 | 难单题 | empty_patch | 超限：用满 40 次调用，没有提交（1 次格式错误） |
| pr7796 | 难单题 | empty_patch | 超限：用满 40 次调用，没有提交（1 次格式错误） |
| pr7990 | 难单题 | functional_fail | 模型做错：解析结果不是 `exp.Create`；题面第 20 行明确要求 `exp.Create`。Luna 失败在同一断言，Haiku 失败在另一处 |
| pr8026 | 难单题 | fail_and_regression | 模型做错：没有创建题面接口约定里的 `sqlglot.optimizer.journal` 模块，测试文件无法导入（另有 `tests.test_executor` 收集失败，评分器 1.4 记为意外失败） |
| pr8321 | 难单题 | functional_fail | 模型做错：`DISTINCT … ORDER BY` 的结果顺序和 `OFFSET` 不对（Luna 上一轮在同类断言上也失败） |
| pr8395 | 难单题 | empty_patch | 提交格式失败：连续 9 次回复没有工具调用，以 `RepeatedFormatError` 结束 |
| pr8588 | 难单题 | functional_fail | 模型做错：`AS OF SCN` 输出成 `AS OF SCN SCN`，部分语句仍报 `ParseError` |
| pr8896 | 难单题 | functional_fail | 模型做错：要求的 `UnsupportedError` 和警告都没有出现 |
| pr8972 | 难单题 | functional_fail | 拿不准：期望 `t.x` 时输出 `x`，并报 `Unknown column: x`。三个模型在这题上都没通过（Luna 无补丁，Haiku 失败在同类 fixture 上），题面的完整判定规则没有独立实现验证过 |
| pr8978 | 难单题 | functional_fail | 模型做错：`(NAMED result)` 被转换成 `AS result`，期望保持 `SELECT x FROM t` |
| pr8995 | 难单题 | empty_patch | 提交格式失败：14 次调用里 4 次格式错误，有 1 次尝试提交但没有成功，以 `RepeatedFormatError` 结束 |

汇总：模型做错 17，超限 3，提交格式失败 2，拿不准 1。没有归为题面歧义、测试过严或基础设施的失败；8972 拿不准。

证据：每个失败都有具体的错误输出或 `ParseError`，评分器没有异常，没有评分超时、命令超时或基础设施错误；35 道参考补丁在同一机器、同一评分器上都是 `resolved`。“超限”与“提交格式失败”是 agent 在 40 次调用内没有交出补丁，按规则算模型失败。

## 每台运行情况

| | a（musical-spork） | b（literate-lamp） |
|---|---|---|
| 编排器墙钟 | 933 秒 | 772 秒 |
| 最大并发 agent（按每题起止时间） | 4 | 4 |
| 监控看到的最多 agent 容器 | 12 | 10 |
| 最高 1 分钟负载（4 核） | 11.0 | 5.8 |
| 费用（含访问检查） | $1.5664 | $1.5125 |
| API 重试（全部是 TPM 限速） | 29 | 31 |
| 提交 / 解决 | 16 / 6 | 14 / 6 |

- 限速：两台共享同一个 OpenAI 组织的每分钟 token 上限（200 万 TPM），共 60 次撞上限，每次等 4 秒后重试成功，没有请求被放弃。
- 监控看到的容器数（12 / 10）高于 4。按每题起止时间算的并发是 4；多出来的应是任务结束后尚未被移除的容器。没有进一步核实它们是否还在占 CPU。
- 总费用：本轮 3.079 美元；中止的第一次运行 1.699 美元；单独的访问检查 0.0002 美元。合计约 4.78 美元，低于 20 美元的上限。

## 产物

- `runs/mini54_20261116_035644_{a,b}/`：轨迹、`summary.json`、`report.md`、`status.json`、`monitor.jsonl`。
- `results/mini54_20261116_035644_{a,b}/`：提交与应用的补丁、`score.json`、原始测试输出。
- `logs/rounds/mini54_20261116_035644_{a,b}/`：编排器日志、git 状态、参考检查记录的说明。
- 中止的运行：`runs|results|logs/rounds/mini54_20261116_034221_{a,b}/`（含参考补丁检查）；`logs/mini54_precheck/`：运行前单独的访问检查。
