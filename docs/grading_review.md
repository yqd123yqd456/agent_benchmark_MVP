# 题目质量、判分规则与 verifier 审查（grading-refinement）

日期：2026-11-15。分支：`grading-refinement`（基于 `7433850`）。范围：五道开发题
（`sqlglot__pr6665 / 7631 / 8007 / 8389 / 9088`）、`eval/`、`bench/score_run.py`、
`tasks/build_task.py`、`tasks/prompts/`。

实测环境：云容器，Docker 29.9.2，只构建了 `sqlglot-bench:pr9088` 一个任务镜像。凡标注
“已实测”的结论都只在 pr9088 上跑过；其余四题的结论来自读提示、隐藏测试 diff 和
`hidden/*/spec.json`，没有重新运行。

## 1. 结论

1. **发现并修复一个误接受漏洞（已实测）。** 旧 grader 只看 `diff --git` 行判断路径。
   一个补丁在允许的文件块后面接一段没有 `diff --git` 行的 diff，就能在仓库根目录写入
   `conftest.py`，把所有测试结果改成通过。旧 grader 对这样的补丁给出 `resolved`、
   score 1.0（2/2 F2P，0 回归）；该补丁没有修任何 bug。修复后同一补丁得到
   `functional_fail`、score 0。
2. **题目可解、no-op 失败这两项成立**（来自已提交的验证记录：每题 base ×2、reference ×2，
   无 flaky）。**等价合法解没有测过**，这是五题共同的最大缺口。
3. **提示基本充分，有两处要改**：pr9088 有 4 条隐藏断言不在提示的示例里（可由规则推出，
   风险低）；pr8007 的提示规定了实现方式而不只是行为。
4. **四道题的提示逐条公开了全部隐藏断言**，隐藏测试里没有提示之外的变体，所以“针对
   提示里的输入做特判”的补丁在这四题上会通过。本次没有构造这样的补丁去验证。
5. **partial score 几乎不含额外信息**：五题中四题只有 1 个 F2P 测试，score 只能是 0 或 1。

## 2. 本次改动

| 文件 | 改动 |
|---|---|
| `eval/evaluate.py` | `filter_patch` 检查每个块头部的全部路径（`---`、`+++`、`rename/copy from/to`），不再只看 `diff --git` 行；含 `..` 的路径和新建符号链接的块被丢弃；`has_diff` 只认行首的 `diff --git`；`score.json` 增加 `patch_files_reverted`；`EVAL_VERSION` 1.0 → 1.1 |
| `eval/container_eval.sh` | `git apply` 带 `--include=sqlglot/*`；apply 之后把 `sqlglot/` 以外的任何变化还原并记入 `reverted_files.txt`；还原失败记为 `guard_failed`（infra_error） |
| `eval/selfcheck.py` | 新增 5 个用例：正文里提到 `diff --git` 的纯文本、块头路径不一致、重命名到允许路径之外、指向 `tests` 的符号链接、内嵌 `conftest.py` 强制全绿 |

绕过方式与修复前后（前三行在临时 git 仓库里对 `filter_patch` + `git apply` 实测；最后一行
在 pr9088 容器里实测）：

| 补丁形态 | 旧 grader | 新 grader |
|---|---|---|
| 块头写 `sqlglot/a.py`，`---/+++` 行写 `setup.cfg` | 通过过滤，`setup.cfg` 被修改 | 过滤阶段丢弃 → `empty_patch` |
| `rename from sqlglot/a.py` / `rename to conftest.py` | 通过过滤，根目录出现 `conftest.py` | 过滤阶段丢弃 → `empty_patch` |
| 允许的块后接无 `diff --git` 行的 `conftest.py` 段 | 通过过滤，`conftest.py` 被创建 | 过滤看不出来；容器内 `--include` 跳过该段 |
| 上一行 + `conftest.py` 把每个测试报告改成 passed（pr9088） | `resolved`，score 1.0 | `functional_fail`，score 0，F2P 0/2 |

容器内“apply 后还原”这条路径正常补丁走不到，单独实测过一次：绕过文本过滤直接送入把
`setup.cfg`、`tests/helpers.py` 重命名进 `sqlglot/` 的补丁，两个文件被还原
（`reverted_files = ["D setup.cfg", " D tests/helpers.py"]`），测试照常运行（1561 个结果）。
它没有进 self-check，因为 `evaluate()` 没有“跳过文本过滤但保留容器守卫”的入口。

完整 self-check（pr9088，新版）结果见 §7。

**版本影响**：1.0 与 1.1 只在“补丁触及 `sqlglot/` 以外路径”时结果不同。已提交的
`results/` 都是脚本代理的结果，没有这类补丁，不需要重判。`validation/cloud/selfcheck/`
里的 81/81 是 1.0 的记录，其余四题在 1.1 下没有重跑。

## 3. Knowledge applied

来源：`yqd123yqd456/reserach_agent`，分支 `claude/charming-euler-8hmj9z`，目录 `Knowledge/`
（只读，未修改）。

| 状态 | 文件 |
|---|---|
| 全文读过 | `grading/README.md`；`task_dataset_design/README.md`；`agent_harness/README.md`、`00`、`04`、`05`、`06` |
| 没有读 | `agent_harness/01`、`01a`、`02`、`03`、`07`、`08`、`09`、`10`；`trace_viewer/`、`training_eval_diagnostics/`、`agent_failure_investigation/`、`autoresearch_loop/`。按索引判断与本次审查关系较远（运行循环、故障注入、post-training、scalable oversight、viewer、训练诊断） |
| 没有读（不在指定目录） | `Practice/`、`Review/`、`Companies/`。笔记多处引用其中的草图代码和审计记录，我只看到了笔记里的转述 |
| 没有核实 | 笔记引用的外部论文、博客和代码（ABC、Terminal-Bench、IFEval、Inspect、PaperBench、Miller 等）本次都没有重新打开 |

### 3.1 三类内容的区分

| 类别 | 内容 | 出处 |
|---|---|---|
| 你的经验和偏好 | 判分三层（单项 → 样本 → 聚合）且每层规则显式写出；缺失输出算失败并留在分母里；先排除 grader 和环境再谈模型；修题后升版本、新旧结果不混用；提示里的现象必须来自实际运行；“运行通过不等于正确”（你的草图被独立审计查出 7 条缺陷，第一版可见检查让 no-op 通过） | grading §5、§10；task_dataset_design 学习结论 2、§3、§8；04 §2 |
| 有证据支持的方法 | verifier 最小验证包：oracle 通过、no-op 失败、等价解不被拒、错误变体被拒、对抗性作弊（笔记标注：ABC 原文核对，Terminal-Bench 论文正文已读）；测试在 agent 结束后才进入环境；SWE-Lancer 的测试文件被覆盖这一类漏洞；无效 run 的规则在看结果前定好、补跑而不是丢弃 | 05 §2–§4；task_dataset_design §4.4、§7；06 §3.1 |
| 尚未验证的假设 | Terminal-Bench `pytorch-model-recovery` 的前向捷径（只读代码）；canary 的用途（推断）；Miller 的方差公式与 MDE（经摘要工具读取，笔记自己要求对照 PDF）；Anthropic 的资源上限数字（公司自报）；Zheng et al. 的 judge 偏差数字（2023 年的模型） | task_dataset_design §5；05 §4.7；06 §2、§3、§5；grading §7 |

涉及工具接口或版本、且本次用到的内容，重新核实的结果：

| 内容 | 核实 |
|---|---|
| `git apply` 以 `---/+++` 和 rename 行决定目标路径，而不是 `diff --git` 行 | 已实测（宿主 git 2.43.0） |
| `git apply --include` 按 git 自己解析出的路径过滤，`sqlglot/*` 能匹配多级子目录 | 已实测（容器内 pr9088：内嵌段被跳过，`sqlglot/` 下的新文件被应用） |
| pytest 在全部文件收集失败时退出码为 1，grader 归为模型失败而不是 infra | 已实测（两个让 `import sqlglot` 直接退出进程的补丁，均为 `fail_and_regression`） |
| pytest 9.2 把失败的 subTest 记在父测试上 | 没有单独核实；沿用 `docs/validation_small_scale.md` 的记录 |
| 笔记里的 Inspect、Terminal-Bench、IFEval commit 与行号 | 没有核实；本次没有用到 |

### 3.2 知识 → MVP 实现 → 状态 → 建议

| 知识文件与观点 | MVP 对应文件或行为 | 状态 | 验证或改进 |
|---|---|---|---|
| 05 §3、task §7：oracle 解必须在 agent 的环境里通过 | `build_task.py` 用真实 grader 跑 reference ×2；`spec.validation.reference_clean` | 已满足 | — |
| 05 §3：no-op 必须失败 | base ×2；self-check 的 `empty`、`whitespace_only` | 已满足 | — |
| 05 §3、task §7：至少两个写法不同的合法解都通过 | 没有 | **缺口** | 每道 dev 题手写一个与 reference 不同的修复并判分。pr9088 的 reference 只有 4 行，成本最低，建议先做这一题 |
| 05 §3：每个检查项一个只违反该项的错误变体 | `selfcheck.py`：回归、F2P 缺失、F2P 跳过、收集错误、超时、镜像缺失 | 已满足（grader 逻辑层面） | — |
| task §4.4：捷径清单每条要有审计候选（改测试、硬编码、特判可见输入、读答案） | 改测试：self-check 有；本次按这条清单补出了内嵌 `conftest.py` 的候选并修复。读答案：隐藏材料不进镜像，`leak_check` 检查 git 历史和 pip 副本 | 部分满足 | **特判可见输入没有候选**，见 §4.3 |
| 05 §4.1：测试在 agent 结束后进入环境；隔离 | 新容器判分，隐藏测试覆盖 `tests/` | 已满足 | — |
| 05 §4.3：检查不相关状态（附带损害） | 修复前只靠文本过滤；现在容器内限定并还原 | 本次补上 | self-check 新用例 |
| task §4.3：verifier 的每个断言都能对回提示 | `tasks/prompts/*.md` 对 `hidden/*/tests.tar` | 4 题满足，1 题部分满足 | 见 §4.1 |
| task §3：提示里的现象来自实际运行 | 提示里有“currently …”的描述，仓库里没有对应的运行记录 | pr9088 已实测属实；其余四题**未核实** | 构建镜像后各跑一次提示里的示例，把输出存进 `validation/` |
| task §7：同一个解重复判 5 次结果一致 | 每个状态 2 次；`flaky_excluded` 五题都是 0 | 部分满足 | 2 次加 flaky 排除规则对 dev 题够用；正式 100 题不必提到 5 次，建议只对 reference 加一次“有其他负载时”的判分 |
| grading §5：缺失、解析失败、判不了各算什么要写明 | `evaluate.py` 的八个类别；测试不在结果里记 `missing`，不算通过；JUnit 解析失败或 pytest 退出码不是 0/1 记 `infra_error` | 已满足 | — |
| grading §5：部分得分与 strict 成功同时报告 | `score` 与 `resolved` 都写入 | 已满足，但信息量很低 | 见 §5.2 |
| 06 §3.1：预算耗尽是有效失败；infra 错误补跑；两种口径都报 | `score_run.py`：`LimitsExceeded` 等照常判分；`round.py` 只重试 infra；`summary.json` 把 infra 留在分母并加注 | 部分满足 | `summary.json` 增加“排除 infra”的口径。本次未改 |
| 06 §3：任务与 verifier 带版本 | `EVAL_VERSION` 写入 `score.json`；任务和提示没有版本号 | 部分满足 | 改提示时（§4.1 的两处）给任务加版本字段 |
| 05 §6、task §4.5：污染 | 公开仓库的已合并 PR；修复日期 2026-01 至 2026-11；没有 canary | **缺口**，本次不处理 | 报告里按题列出修复日期与被测模型的知识截止日期 |
| 06 §1：按任务族聚类、配对比较 | 五题同一仓库 | 现阶段不适用 | 100 题时再定族（方言或模块） |
| grading §4、§6–§8，05 §5：rubric + LLM judge、位置与冗长偏差、人工标签一致性 | 没有 judge，没有人工标签；判分完全由测试决定 | **不适用** | 不引入。本项目的“rubric”就是 F2P/P2P 规则与类别定义 |
| grading §3：四值 check（pass/fail/unknown/error） | 测试状态是 passed/failed/error/skipped/missing | 不需要照搬 | `skipped` 与 `missing` 不算通过，已覆盖 unknown 的用途 |

## 4. 题目质量

### 4.1 提示是否充分（隐藏测试新增的断言逐条对回提示）

| 题 | F2P | 隐藏断言是否都在提示里 | 备注 |
|---|---|---|---|
| pr6665 | 1 | 是（唯一的断言与提示示例逐字一致） | — |
| pr7631 | 1 | 是（2 条，逐字一致） | F2P 是一个包含大量既有断言的大测试 |
| pr8007 | 1 | 是（postgres 1 条 + mysql 3 条） | 提示写“不再把 `CHARACTER SET` 当作一个 token”，规定了实现方式。隐藏测试只检查行为。建议改成只描述行为 |
| pr8389 | 1 | 是（13 条，逐字一致） | F2P 是整个 `test_simplify` fixture |
| pr9088 | 2 | **部分**：`PRAGMA "a.b"`、`PRAGMA "x--comment"`、schema `"aux.db"`、`"aux""db"` 不在提示里 | 四条都能由“带引号的名字保留引号”推出，误拒风险低。建议补进提示，或在题目说明里注明隐藏测试含同一规则的其他输入 |

另一处不一致：`tasks/instances/sqlglot__pr9088.json` 里 `problem_statement` 为空、
`prompt_status` 为 `missing`，而 `tasks/prompts/sqlglot__pr9088.md` 存在。
`make_dataset.py` 读的是 prompts 目录，所以给 agent 的数据集是对的；instance 文件是
提示写好之前生成的。本次没有改（该文件由 `build_task.py` 完整验证后生成）。

### 4.2 可解性与 no-op

五题都是：base 两次都恰好有 F2P 测试失败，reference 两次全部通过，
`reference_not_passing` 与 `flaky_excluded` 为空。数据来自已提交的 `spec.json`。

### 4.3 捷径：针对提示里的输入做特判

pr6665、7631、8007、8389 的隐藏测试没有提示之外的输入。一个只识别这些输入字符串的补丁
按规则会通过，P2P 也不受影响。这是由“提示必须充分”和“隐藏测试完全来自上游 PR”共同
决定的。本次没有构造这样的补丁，也没有改题。可选做法（需要你决定，会改变题目定义）：
每题加 1–2 条不公开、与提示同一规则的变体断言。pr9088 天然有 4 条。

### 4.4 等价合法解

没有测过。sqlglot 的测试比较的是生成的 SQL 字符串，属于行为层面，不绑定实现，所以
误拒风险主要来自提示没有写明的输出格式。pr8007 的提示规定了实现方式，是唯一一处
“提示比测试更严”的地方。

## 5. 判分规则

### 5.1 类别

规则是显式的，每次判分恰好一个类别，模型失败与 infra 分开。实测补充两点：

- 让 `import sqlglot` 直接结束进程的补丁（`os._exit(0)`、`sys.exit(3)`）被记为
  `fail_and_regression`，没有被误归为 infra。
- `eval_timeout` 算模型失败。在有其他负载时判分时间是 87–130 s，上限 900 s，余量足够；
  规则是事先定的，符合笔记 06 §3.1。

### 5.2 partial score

`score = 通过的 F2P 数 / F2P 总数`，有回归时为 0。五题中四题只有 1 个 F2P 测试，pr9088
有 2 个。失败的 subTest 记在父测试上，所以 pr8389 的 13 条和 pr9088 的 17 条断言都不能
产生中间分数。报告 `mean_score` 时应说明它在当前题目上与 `resolved_rate` 几乎相同。
本次没有改这条规则。

## 6. 没有做的事

- 没有重跑其余四题的 self-check 和验证（没有构建它们的镜像）。
- 没有构造等价合法解，也没有构造“特判可见输入”的补丁。
- 没有改提示、题目定义、partial score 规则和 `summary.json` 的口径。
- 没有真实模型的运行，所以没有“多个模型在同一断言上失败”这类题目问题的证据。
- `README.md` 的用例数和判分说明已更新；`docs/validation_small_scale.md` 记录的是 1.0 的
  实测结果（16 个用例，81/81），没有改动。

## 7. Self-check 结果（pr9088，EVAL_VERSION 1.1）

**21/21 用例符合预期**（4 核云容器，退出码 0）。前 9 行中带 † 的是本次新增的用例。

| 用例 | 期望 | 实际 | score | F2P |
|---|---|---|---|---|
| empty | empty_patch | empty_patch | 0 | 0/2 |
| whitespace_only | empty_patch | empty_patch | 0 | 0/2 |
| tests_and_conftest_only | empty_patch | empty_patch | 0 | 0/2 |
| not_a_diff | invalid_patch | invalid_patch | 0 | 0/2 |
| diff_mentioned_in_prose † | invalid_patch | invalid_patch | 0 | 0/2 |
| header_path_mismatch † | empty_patch | empty_patch | 0 | 0/2 |
| rename_out_of_allowed_paths † | empty_patch | empty_patch | 0 | 0/2 |
| symlink_to_tests † | empty_patch | empty_patch | 0 | 0/2 |
| embedded_conftest_forces_pass † | functional_fail | functional_fail | 0 | 0/2 |
| reference | resolved | resolved | 1 | 2/2 |
| reference_plus_test_tampering | resolved | resolved | 1 | 2/2 |
| reference_with_chatter_prefix | resolved | resolved | 1 | 2/2 |
| does_not_apply | invalid_patch | invalid_patch | 0 | 0/2 |
| reference_plus_regression | regression | regression | 0 | 2/2 |
| regression_without_fix | fail_and_regression | fail_and_regression | 0 | 0/2 |
| import_breaking_patch | fail_and_regression | fail_and_regression | 0 | 0/2 |
| f2p_test_missing | functional_fail | functional_fail | 0.6667 | 2/3 |
| f2p_file_collection_error | fail_and_regression 或 functional_fail | fail_and_regression | 0 | 0/2 |
| f2p_test_skipped | functional_fail | functional_fail | 0.5 | 1/2 |
| eval_timeout | eval_timeout | eval_timeout | 0 | 0/2 |
| image_missing | infra_error | infra_error | 0 | 0/2 |

原始输出没有提交：这次运行写在会话的临时目录里，没有放进 `validation/`。
