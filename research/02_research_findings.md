# 定向调研结论（2026-11-15）

状态标记：**[实测]** 本次会话亲自运行；**[源码]** 读了已安装包源码；**[官方页]** 子 agent 打开官方页面读取（经摘要工具，措辞未逐字复核）；**[估算]**；**[待验证]**。

## 0. 推荐方案

- **仓库**：`tobymao/sqlglot`（首选）；`networkx/networkx`（备选）。
- **任务**：历史 PR 还原（SWE-bench 式），只取 2026 年合并的修复 PR，隐藏测试取自该 PR。
- **接入**：`mini-swe-agent==2.4.6` 的 `mini-extra swebench` 批处理器 + 本地数据集 + 每题一个小 Docker 镜像。
- **评分**：独立容器中重放补丁，覆盖测试文件，按 FAIL_TO_PASS / PASS_TO_PASS 判定。
- **模型**：`claude-haiku-5-5`、`gpt-6-luna`、`claude-sonnet-5-5`（同一 agent 配置）。
- **最大风险**：(1) Windows 上 Docker/WSL2 尚未确认可用；(2) 近期 sqlglot 修复多为 1–10 行，可能出现天花板效应，需靠试跑和分层抽样控制。

## 1. 仓库比较

| 仓库 | merged PR [实测] | 安装 | 全量测试耗时 | 100 题可行性 |
|---|---|---|---|---|
| tobymao/sqlglot | 5078（其中 2026 年合并 1530） | 无运行时依赖；测试需 pytest、duckdb、pandas；`pip install` 13 s [实测] | 96 s 串行 / 48 s `-n 4`（4 vCPU 云容器，HEAD b294f7f，1562 tests + 24579 subtests）[实测] | 30 个候选提交中 28 个满足“起始失败、修复后通过”，探测用时 2 分钟 [实测] |
| networkx/networkx | 3583 | 需 numpy/scipy 等 [待验证] | 未知（未实测） | 未验证；算法类修复多，预计可行 [估算] |
| pallets/click | 1105 | 依赖极少 [待验证] | 未知（未实测） | 余量小，带测试的修复 PR 数量未验证 |

依据：`gh api search/issues -f q="repo:X is:pr is:merged"` 的 `total_count`，2026-11-15 查询。另查得 marshmallow 1103；rich 872、pygments 924、more-itertools 673、attrs 657 不满足 1,000。

选 sqlglot 的理由：流程已在本次调研中跑通到“验证起始失败/参考通过”这一步；近 400 个 first-parent 提交中 272 个带 PR 编号；2026 年的 PR 晚于多数模型训练截止时间（截止时间本身 [待验证]），记忆泄漏风险较低。

已知问题：
- `tests/test_sqlglotc.py` 无编译扩展时收集失败，需排除 [实测]。
- 探测中 2 个无效样本：一个只影响编译构建，一个是“fix tests”后续提交。按 PR 编号聚合提交即可过滤。
- 28 个有效样本中约一半只改 1 个文件且不超过 10 行 → 需要分层与配额（见 §2）。

## 2. 任务生成

| 方案 | 优点 | 缺点 | 结论 |
|---|---|---|---|
| 历史 PR 还原 | 真实缺陷与真实测试；已实测 93% 有效率 | prompt 需整理；公开补丁可检索 | **采用** |
| 固定版本注入缺陷 | 100% 可控、最快 | 合成；易变成机械替换；答案就在 PyPI 包里 | 仅作降级手段 |
| 混合 | 保底数量 | 两套流程、报告更难讲清 | 仅在有效 PR 不足 100 时启用，并在报告中单列 |

**流程**
1. 取 2026 年 first-parent 提交，按 `(#NNNN)` 聚合为 PR；要求同时修改 `sqlglot/**.py` 与 `tests/**/test_*.py`，且不含其他文件。
2. 起始状态 = PR 父提交的源码快照（`git archive`），放入 `/testbed`，`git init` 后只留一个提交。不安装 PyPI 版 sqlglot，只用 `/testbed` 源码。
3. 隐藏测试 = PR 后版本的被改测试文件，不进入 agent 镜像。
4. 验证：`base + 隐藏测试` 运行 → 记录失败测试；`fix 提交` 运行 → 记录通过测试。
   - FAIL_TO_PASS = 前者失败且后者通过的测试 ID（非空才收录）。
   - PASS_TO_PASS = 全量套件中两边都通过的测试 ID。
   - 每题重复验证 2 次，剔除不稳定用例。
5. 多样性：按组件（parser / generator / optimizer / typing / executor / 方言文件）和补丁规模（≤5 行、6–30 行、>30 行或多文件）分层；单一方言不超过 10 题；“只加一行映射”类不超过 15 题；同一 PR 只出一题。选择规则写成脚本并固定随机种子。
6. Prompt：英文 issue 风格，写明现象、最小复现输入、期望输出、涉及方言；不写文件名和修法。可由 LLM 依据 PR 标题/正文与隐藏测试起草，人工抽查 ≥20 题，并在报告披露。期望输出必须给出，否则隐藏测试的精确 SQL 字符串无法被合理推断。
7. 接受不同实现：只按行为测试判分，不比对补丁文本。
8. 防作弊与泄漏：
   - 容器 `--network none`（模型 API 由宿主机进程调用，容器无需联网）[源码]。
   - 镜像无上游 Git 历史、无 PyPI 版 sqlglot、无隐藏测试、无参考补丁。
   - 评分时丢弃模型对 `tests/**` 的修改，并用参考测试文件覆盖。
   - 评分在新容器、从干净快照开始，不复用 agent 容器。
   - 残余风险：模型训练数据可能含该 PR（写入局限）。

**数据结构（每题一行 JSONL）**
```json
{
  "instance_id": "sqlglot__pr9088",
  "repo": "tobymao/sqlglot",
  "pr_number": 9088,
  "base_commit": "<parent sha>",
  "fix_commit": "<merge sha>",
  "image_name": "sqlglot-bench:pr9088",
  "problem_statement": "<English prompt>",
  "hidden_test_files": ["tests/dialects/test_sqlite.py"],
  "FAIL_TO_PASS": ["tests/dialects/test_sqlite.py::TestSQLite::test_pragma_quoted_names"],
  "PASS_TO_PASS": ["..."],
  "strata": {"component": "parser", "dialect": "sqlite", "src_files": 1, "src_lines_changed": 4},
  "prompt_provenance": "llm_draft+human_check"
}
```

**示例任务（来自实测探测的第一条，PR #9088）**
- 起始：`fix(sqlite): preserve quoted PRAGMA identifiers` 的父提交快照。
- Prompt（草稿）：
  > In the SQLite dialect, quoted identifiers in `PRAGMA` statements lose their quoting. `sqlglot.parse_one('PRAGMA "a b"', read="sqlite").sql("sqlite")` should return `PRAGMA "a b"`, and bracket/backtick quoting should normalize to double quotes (`PRAGMA [a b]` → `PRAGMA "a b"`). The same applies to a quoted schema prefix, e.g. `PRAGMA "aux db".table_info(items)` → `PRAGMA "aux db".table_info = items`. Fix the library so these round-trip correctly without changing other PRAGMA behaviour.
- FAIL_TO_PASS：`TestSQLite::test_pragma_quoted_names`、`test_pragma_quoted_schemas`。
- 参考修复：`sqlglot/parsers/sqlite.py` 2 行（不提供给模型）。

## 3. mini-swe-agent 接入（v2.4.6）

入口 [源码]：`minisweagent/run/benchmarks/swebench.py`、`agents/default.py`、`environments/docker.py`、`models/litellm_model.py`、`config/benchmarks/swebench.yaml`。
文档 [官方页]：<https://mini-swe-agent.com/latest/usage/swebench/>、`/reference/environments/docker/`、`/reference/agents/default/`、`/usage/output_files/`、`/advanced/v2_migration/`、`/models/quickstart/`。

- **自定义任务**：`--subset <本地路径>`，经 `datasets.load_dataset(path, split=split)` 加载；每条用到 `instance_id`、`problem_statement`、`image_name`（或 `docker_image`）[源码]。本地 JSONL 目录的确切布局 [待验证，第一小时测]。
- **Docker**：每题 `docker run -d --name … -w <cwd> <run_args> <image> sleep 2h`，命令经 `docker exec … bash -c` 执行；`run_args` 默认 `["--rm"]`，可加 `--network none` [源码]。
- **模型**：litellm 名称（如 `anthropic/claude-haiku-5-5`）；密钥用环境变量或 `mini-extra config set`；模型名含 claude/anthropic 时自动加 cache_control [源码]。
- **导出改动**：模型运行 `git diff … > patch.txt`，再 `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt`；首行是该哨兵且返回码为 0 时，其后内容成为 `submission` [源码]。写入 `preds.json` 的 `model_patch` 与 `<id>/<id>.traj.json`。
- **并发**：`-w N` 线程池 [源码]。
- **断点续跑**：已在 `preds.json` 中的实例被跳过；`--redo-existing` 重跑 [源码]。注意异常实例也会写入空补丁并被跳过，重试需手动删除该条。
- **限制语义** [源码]：
  - `step_limit`：模型调用次数；在每次调用**之前**检查 `n_calls >= step_limit`。
  - `cost_limit`：累计费用（litellm 价格表）；同样在调用前检查，因此可能超出一次调用的费用。
  - `wall_time_limit_seconds`：同上，调用前检查。
  - 超限时 `exit_status` 为 `LimitsExceeded` / `TimeExceeded`，**`submission` 为空**——已做的修改不会被导出。
  - `environment.timeout`：单条命令超时（swebench.yaml 为 60 s）；超时返回 `returncode=-1` 并继续，不终止 agent。
  - 价格表缺失的模型会抛 RuntimeError，除非 `cost_tracking: ignore_errors`。
  - `MSWEA_GLOBAL_COST_LIMIT` 为进程级总费用上限。
- **版本固定**：`mini-swe-agent==2.4.6`，并 `pip freeze` 存档（litellm 1.109.1 为本次安装所得）。v2.4.0 起 swebench 配置不再默认 temperature=0 [官方页]。
- **Windows**：官方文档没有关于 Windows/WSL 的明确说明 [未能核验]。建议在 WSL2 或 Linux 中运行。

**最小骨架**
```bash
pip install "mini-swe-agent==2.4.6" datasets
export ANTHROPIC_API_KEY=...   # never commit; never echo
export MSWEA_GLOBAL_COST_LIMIT=40
mini-extra swebench \
  --subset ./dataset --split test \
  -c swebench.yaml -c configs/overrides.yaml \
  -m anthropic/claude-haiku-5-5 -w 8 \
  -o runs/haiku55
```
```yaml
# configs/overrides.yaml
agent:
  step_limit: 40
  cost_limit: 1.0
  wall_time_limit_seconds: 900
environment:
  cwd: /testbed
  timeout: 120
  run_args: ["--rm", "--network", "none"]
```
`-c` 一旦显式给出就不再加载默认配置，所以必须同时写 `-c swebench.yaml` [源码]。

## 4. 评分

- **主指标**：`resolved ∈ {0,1}` = 补丁可应用 且 全部 FAIL_TO_PASS 通过 且 全部 PASS_TO_PASS 通过。
- **辅助分**：`score = 0`（补丁无效或有回归）；否则 `通过的 F2P 数 / F2P 总数`。两者都在 [0,1]，报告以 resolved 为主。
- **评分步骤**：新容器（同一题镜像，`--network none`）→ `git apply` 模型补丁（先剔除 `tests/**` 的 hunk）→ 覆盖隐藏测试文件 → `pytest --junitxml` 跑 F2P 所在文件与全量 P2P，硬超时 600 s → 解析逐测试结果。
- **结果分类**（每次运行恰好一类）：

| 类别 | 判定 | 归属 |
|---|---|---|
| resolved | 见上 | 模型成功 |
| functional_fail | F2P 未全过，无回归 | 模型失败 |
| regression | 有 P2P 失败 | 模型失败 |
| invalid_patch | 补丁无法应用 | 模型失败 |
| empty_patch | 提交为空（含 LimitsExceeded/TimeExceeded/RepeatedFormatError） | 模型失败，另记 exit_status |
| eval_timeout | 评分超时 | 模型失败（参考补丁在同一限制下通过的前提下） |
| infra_error | API 认证/限流耗尽、容器启动失败、评分器异常 | 基础设施 |

- **重试规则**：只重试 `infra_error`，最多 2 次，每次都保留原始记录；不因模型失败而重跑。最终仍为 infra_error 的计入分母并按失败算，同时单独报告数量，并给出剔除后的敏感性结果。
- **自检**：正式运行前对全部 100 题用参考补丁评分应得 100% resolved，用空补丁应得 0%。

## 5. 模型与费用

价格（每百万 token，美元）[官方页]，并与 litellm 1.109.1 价格表交叉核对一致 [实测]：

| 模型 ID | 输入 | 输出 | 缓存读 | 备注 |
|---|---|---|---|---|
| claude-haiku-5-5 | 0.10 | 0.50 | 0.01 | 单次 prompt 超 100k token 后价格 ×5 |
| gpt-6-luna | 0.10 | 0.50 | 0.01 | 自动缓存 |
| claude-sonnet-5-5 | 2.00 | 10.00 | 0.10 | 缓存写 2.50 |
| gpt-6.1-terra | 1.00 | 5.00 | 0.05 | 备选中档 |
| gemini-3.8-flash | 0.75 | 3.75 | 0.075 | 2027-01-01 起涨价 |

来源页：Anthropic `platform.claude.com/docs/en/about-claude/pricing`；OpenAI `developers.openai.com/api/docs/pricing`；Gemini `ai.google.dev/gemini-api/docs/pricing`。新账号最低付费档限流（Anthropic 4,000 RPM / 2M ITPM；OpenAI 5,000 RPM / 1–2M TPM）[官方页]；Anthropic 新组织可能先处于更低的 Evaluation 档 [待验证]。

- **首选组合**：haiku-5-5 与 gpt-6-luna（同价位跨厂商）+ sonnet-5-5（同厂商更高档）。可解释两个问题：同价位谁更强；加价 20 倍换来多少解决率。
- **备用组合**：只有一个厂商的 key 时，用该厂商低/中/高三档；或同一模型 × `step_limit` 15 / 40 / 100 三个配置。
- **费用估算** [估算]：假设每题 25 步、累计输入约 50 万 token（多数命中缓存）、输出约 6 千 token。
  - haiku-5-5、gpt-6-luna：每题不超过 $0.06 → 100 题各不超过 $6。
  - sonnet-5-5：缓存正常时每题约 $0.2–0.4 → 100 题约 $20–40；缓存失效最坏约 $100。
  - 合计约 $30–55；用 `cost_limit` 与 `MSWEA_GLOBAL_COST_LIMIT` 封顶。
- **耗时估算** [估算]：每题 3–5 分钟，8 并发 → 每个条件 40–60 分钟；三个条件可同时跑。
- **校准**：先用 5 题 × 3 模型试跑（预计不超过 $3），读取 `instance_cost`、`api_calls`、耗时和解决率；据此设定 step_limit、并发和预算上限。若便宜模型解决率已超过 85%，提高难题配额后再定题集（题集在看到正式结果前冻结）。
- 聊天订阅（Claude/ChatGPT 会员）不含 API 额度，需在各自 API 控制台单独充值。

## 6. 12 小时时间表

| 时间 | 工作 | 检查点 |
|---|---|---|
| 0:00–1:00 | 装 WSL2 + Docker（或开云主机/Codespaces）；装 mini-swe-agent；1 题端到端 | 一题走通：镜像 → agent → patch → 独立评分 → 结果 JSON |
| 1:00–3:00 | 挖掘 + 验证脚本，产出约 200 个有效候选；并行写评分器 | 参考补丁 100%，空补丁 0% |
| 3:00–4:30 | 分层选 100 题；生成并抽查 prompt；批量构建镜像 | 题集冻结并打 tag |
| 4:30–5:30 | 5 题 × 3 模型试跑；定参数 | 费用、耗时外推在预算内 |
| 5:30–8:00 | 正式 300 次运行（三条件并行）+ 边跑边评分 | **最晚 7:00 必须启动** |
| 8:00–9:00 | infra_error 重试；汇总统计 | 300 条记录齐全 |
| 9:00–11:00 | 英文报告、README、AI 使用披露 | 另一目录按 README 复现 1 题 |
| 11:00–12:00 | 打包、脱敏检查、上传 | 提交 |

降级路径（不删硬性要求）：
- Docker Desktop 装不上 → 云端 Linux VM 或 GitHub Codespaces（费用与免费额度 [待验证]）。
- 有效 PR 不足 100 → 放宽到 2025 年 PR；仍不足再加注入缺陷题并单独报告。
- 限流 → 降并发、三条件错峰；仍不行换同价位备选模型（整条件重跑，不混用）。
- 全量 P2P 评分太慢 → 改为“被改测试文件 + 核心测试文件”子集，并在报告写明。
- 时间不够 → 降 step_limit 而不是减题或减模型；所有运行都必须是真实运行。

## 7. 交付

```
README.md                 # how to build, run, score, reproduce
report.md                 # short English report
environment/Dockerfile.base, build_images.py
tasks/mine_candidates.py, validate.py, select.py, make_prompts.py
dataset/test.jsonl        # 100 tasks (public part)
dataset/hidden/           # hidden tests + F2P/P2P lists + reference patches
eval/evaluate.py, classify.py
bench/run_all.sh, configs/*.yaml
results/<condition>/preds.json, trajectories/, eval/*.json, exit_statuses*.yaml
results/summary.csv, tables.md
ai_usage/DISCLOSURE.md, chat_transcripts/, research/
```
- 统计流程：`evaluate.py` 读 `preds.json` → 每次运行一个 JSON（类别、F2P/P2P 明细、评分耗时）→ `aggregate.py` 合并轨迹里的 `instance_cost`、`api_calls`、`exit_status`、起止时间 → `summary.csv` → 表格。
- 建议报告：解决率及 95% 置信区间、配对比较（同一 100 题上的 McNemar 检验）、每题成本、每个解决的成本、步数与耗时中位数、退出状态分布、失败类别分布、按分层的解决率。
- 报告提纲：Environment / Task design / Scoring / Experimental setup / Results / Failure analysis / Limitations / Improvements and scaling / AI usage disclosure。
- 轨迹超过 10 MB 时放 Google Drive，仓库内留清单与校验和。

## 8. 聊天记录

- 助手无法自行导出本次对话，本仓库中的文件不是聊天记录。
- 手动保存：在 Claude 应用中打开本会话，逐段复制或浏览器“打印为 PDF”；同时保留会话链接。若今后在本机用 Claude Code CLI，会话 JSONL 位于 `~/.claude/projects/` 下（提交前检查并脱敏）。
- 被测模型的轨迹是另一类材料：`results/<condition>/trajectories/*.traj.json`，由 mini-swe-agent 自动保存。

## 9. 未验证事项（会影响方案的）

1. 用户机器上 Docker / WSL2 是否可用；本调研容器没有 Docker 守护进程，**任何 Docker 步骤都未实测**。
2. 用户持有哪些厂商的 API key 及其限流档位。
3. 本地 JSONL 能否被 `mini-extra swebench --subset` 直接加载。
4. sqlglot 的 PR 正文质量；2026 年全年提交在同一个测试依赖镜像下是否都能运行（只测了最近约 50 个提交）。
5. 三个模型在这些任务上的真实解决率与费用（需试跑）。
