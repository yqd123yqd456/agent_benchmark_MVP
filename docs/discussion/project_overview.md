# 项目概览：sqlglot coding-agent benchmark

日期：2026-11-20。这份文档给第一次看这个仓库的人用，一页讲清题目、运行方式和目前的结果。
想讨论的问题和改进方向在 [`open_questions.md`](open_questions.md)。

## 这是什么

用 [tobymao/sqlglot](https://github.com/tobymao/sqlglot) 已合并的真实 PR 做成修 bug 的题目，
让模型通过 [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) 2.4.6 在 Docker 容器里改代码，
再用上游 PR 的测试自动判分。思路和 SWE-bench 相同，范围限定在一个仓库。

目前是开发阶段：所有题目都是开发题，结果用来调试题目和流程，不是正式的模型排名。

## 一道题怎么定义

| 项目 | 定义 |
|---|---|
| 起点 | PR 父提交的源码快照，放在 `/testbed`，重新初始化成只有一个提交的 git 仓库 |
| 提示 | issue 风格的问题描述（`tasks/prompts/<id>.md`），写行为和例子，不写文件名 |
| agent 环境 | 任务镜像，无网络，1 CPU / 3 GiB；没有上游 git 历史，没有 PyPI 上的 sqlglot |
| 隐藏材料 | PR 合并后的测试文件和参考补丁（`hidden/<id>/`），不进 agent 的镜像 |
| 判分 | 新开一个容器，只应用补丁里 `sqlglot/**` 的部分，用隐藏测试覆盖 `tests/`，跑完整测试 |
| 通过标准 | `resolved`：FAIL_TO_PASS 测试全过，PASS_TO_PASS 测试没有回归 |

题目有两种，共 77 个实例：

- **单 PR 题**（61 道，其中 58 道跑过模型）：一个 PR 对应一道题。
- **多 PR 组合题**（16 个实例，14 道在用）：把连续的 3–8 个真实 PR 合成一道题，一次要改多处。
  另外 2 个实例一个被排除、一个已退役。

## 一次运行的流程

```mermaid
flowchart LR
  A[manifest<br/>题目 × 模型] --> B[plan<br/>分片]
  B --> C[模型访问检查]
  C --> D[分片 runner]
  D --> E[构建任务镜像<br/>参考补丁检查]
  E --> F[agent 容器<br/>无网络]
  F --> G[判分容器<br/>隐藏测试]
  G --> H[上传证据]
  H --> I[汇总报告]
```

- **调度**：GitHub Actions 的托管 runner，由 manifest 驱动（[`bench-matrix.yml`](../../.github/workflows/bench-matrix.yml)）。
  一个分片处理 1–3 道题，分片内严格串行，分片之间并行（上限 40）。支持断点续跑。
- **分片内的顺序**：准备环境一次；每道题构建一次镜像并用参考补丁验证判分器；然后每个模型在新容器里跑，
  跑完在另一个新容器里判分。
- **限制**：单 PR 题每题 40 次模型调用、900 秒墙钟、单条命令 180 秒。组合题是 150 次调用、2400 秒。
- **结果分类**：`resolved`、`functional_fail`、`regression`、`fail_and_regression`、`empty_patch`、
  `invalid_patch`、`eval_timeout` 是模型结果。`infra_error` 和 `not_run` 是基础设施结果，会重试并单独统计。
- **记录**：每次运行保留完整轨迹、每一步的模型耗时和工具耗时（`timing.jsonl`）、token 用量、估算费用和判分输出。

## 目前的结果

每个模型每道题只跑了一次。四组题目互不重叠，所有组合都拿到了有效分数，没有基础设施失败和缺失。

| 轮次 | 平台 | 题目 | Haiku 5.5 | Luna | GPT-5.4 mini | Sonnet 5.5 |
|---|---|---|---|---|---|---|
| `dev20` | Actions | 20 道单 PR 题 | 20/20 | 18/20 | 11/20 | 20/20 |
| `r4_hardsingle` | Codespaces | 15 道改动较大的单 PR 题 | 12/15 | 9/15 | 1/15 | 未跑 |
| `r5_hardsingle` | Actions | 23 道改动较大的单 PR 题 | 23/23 | 20/23 | 5/23 | 未跑 |
| `r4c` | Actions | 14 道多 PR 组合题 | 13/14 | 8/14 | 1/14 | 未跑 |
| 单 PR 题合计 | | 58 道 | 55/58 | 47/58 | 17/58 | |

模型 id：`anthropic/claude-haiku-5-5`、`openai/gpt-6-luna`、`openai/gpt-5.4-mini`、`anthropic/claude-sonnet-5-5`。

前两行的 GPT-5.4 mini 是后来在 Codespaces 上单独跑的一轮（判分器 1.4，其余模型是 1.3），
见 [`mini54_report.md`](../mini54_report.md)。

估算费用：`dev20` 1.82 美元，`r5_hardsingle` 2.47 美元，`r4c` 3.81 美元（三个模型合计）。

读这张表要注意三点：

- **单次运行**：r4c 上 Luna 的 8/14，95% 区间是 33–79%，不足以比较模型。
- **单 PR 题对较强的模型接近饱和**：Haiku 55/58，Sonnet 在跑过的 20 道上全过。再强的模型在这些题上分不出来。
- **费用是估算**：来自 litellm 的价格表和 provider 返回的 token 数，不是账单。

## 仓库里东西在哪

| 目录 | 内容 |
|---|---|
| `tasks/` | 选题、构建题目、提示、每轮的 manifest |
| `environment/` | 基础镜像和任务镜像的 Dockerfile、锁定的依赖 |
| `hidden/` | 每道题的隐藏测试、参考补丁、FAIL_TO_PASS / PASS_TO_PASS 列表 |
| `bench/` | agent 配置、命令监督、单轮编排（`round.py`） |
| `eval/` | 判分器（`evaluate.py`）和它的自检 |
| `scripts/` | Actions 分片逻辑（`actions_shard.py`）、汇总、构建脚本 |
| `runs/`、`results/`、`logs/` | 轨迹、判分输出、日志（都提交在 git 里） |

## 各轮的详细报告

- 组合题的题目清单和结果：[`r4_composite_results.md`](../r4_composite_results.md)，审计：[`r4_composite_audit.md`](../r4_composite_audit.md)
- 23 道难单 PR 题：[`summary.md`](../../results/r5_hardsingle_gha_20261116_044739/_summary/summary.md)
- 20 道开发题：[`summary.md`](../../results/dev20_gha_20261116/_summary/summary.md)
- 运行时的改动（命令监督、分阶段计时、异步判分）：[`runtime_v2.md`](../runtime_v2.md)
- 判分器和题目质量的审查：[`grading_review.md`](../grading_review.md)
