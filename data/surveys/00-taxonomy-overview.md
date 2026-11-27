# 01 RSI递归自我改进 2026-07-17至2026-10-17

**时间范围：2026-07-17 至 2026-10-17｜资料截至：2026-10-16｜收录：120 篇**

围绕递归自我改进、Harness 自进化、长程执行与评测四个方向组织研究。每篇按主要贡献归入一类，并标注交叉方向。

## 分类总览

| 分类 | 篇数 | 核心问题 | 分类目录 |
| --- | ---: | --- | --- |
| RSI递归自我改进 | 22 | 系统如何把经验转化为后续能力，并进一步改进自身的改进过程？ | [打开目录](https://ccn7vpu5l5y8.feishu.cn/wiki/ZEXbwP0XXix4thkPULHcINOdnLe) |
| Harness自进化 | 43 | 提示、工具、记忆、技能与工作流如何持续更新、验证和复用？ | [打开目录](https://ccn7vpu5l5y8.feishu.cn/wiki/TT3cwaif8iCrhDkfI19cHZs6nAg) |
| 长程Harness | 27 | Agent 如何在长任务与跨会话执行中维持状态、进度和可靠性？ | [打开目录](https://ccn7vpu5l5y8.feishu.cn/wiki/R0jbwiZD2idoPCkEQ8XcKCJEnRc) |
| Agent Harness Benchmark | 28 | 如何测量 Harness 构建、优化、适应、控制与恢复能力？ | [打开目录](https://ccn7vpu5l5y8.feishu.cn/wiki/InKTwGjMgiCxtak8JiOcin8LnGb) |

## 各方向代表工作

| 方向 | 代表工作 | 研究切入点 |
| --- | --- | --- |
| RSI | [RHI：Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524) | 从自身修订历史获得下一轮改进信号 |
| RSI | [AIDE²：AI research agents 的递归自我改进](https://arxiv.org/abs/2609.26457) | 自身代码成为研究优化对象，保留版本参与下一轮递归 |
| RSI | [Harness²](https://arxiv.org/abs/2610.14224) | 任务级改进与改进机制本身的更新形成两层递归 |
| Harness自进化 | [AutoSaddler](https://arxiv.org/abs/2608.23041) | 由失败轨迹诊断到验证后保留的代码修改 |
| Harness自进化 | [ModularRSI](https://arxiv.org/abs/2609.14857) | 模块化演化与跨任务、跨模型泛化 |
| Harness自进化 | [PluginRSI](https://arxiv.org/abs/2609.32423) | 积累可重组插件，复用已经发现的运行机制 |
| 长程Harness | [LongHorizon-Harness](https://arxiv.org/abs/2608.01964) | 任务管理、执行与独立审计分离 |
| 长程Harness | [Harness-of-Harness](https://arxiv.org/abs/2609.01481) | 支持多日软件开发的迭代规划与测试 |
| 长程Harness | [Stateless Language Agents](https://arxiv.org/abs/2610.07625) | Harness 持久保存研究状态，Agent 使用新上下文 |
| Benchmark | [HarnessOpt-Bench](https://arxiv.org/abs/2608.06301) | 在固定预算和隐藏测试集上评测 Harness 优化 |
| Benchmark | [HarnessDev](https://arxiv.org/abs/2609.01437) | 区分 Harness 创建与演化两阶段 |
| Benchmark | [Doc2Harness](https://arxiv.org/abs/2610.20344) | 从开发契约到确定性运行行为的工程验收 |

## 研究脉络

RSI 关注反馈如何产生可持续的能力提升；Harness 自进化关注具体更新哪些执行机制，以及怎样选择和保留变化；长程 Harness 关注这些机制在持续执行中的组织方式；Benchmark 为构建、改进和部署提供可比较的测量。

四类工作共同涉及三条主线：经验如何积累并复用，改进如何迁移到新任务，以及系统如何在增长的执行跨度下保持可靠。

资料来源：既有 Hugging Face 论文日报；论文身份、标题与首发日期对照 arXiv 核验，分类依据为论文摘要。
