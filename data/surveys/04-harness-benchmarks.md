# Agent Harness Benchmark：近三个月研究分类

时间范围：2026-07-17 至 2026-10-17。资料截至 2026-10-16。收录 28 篇。

研究 Harness 构建与优化能力、运行控制、持续适应、安全恢复及失败归因的评测，并列出可用于对比长程系统的相邻任务基准。

按主要研究贡献归档，交叉方向单独标注；日期为 arXiv 首发日期。

## 直接评测 Harness 构建与优化

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-06 | [HarnessOpt-Bench](https://arxiv.org/abs/2608.06301) | 固定目标评测预算，考查优化器修改初始 Harness 后在不可见测试集上的归一化收益。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.06301) · [PDF](https://arxiv.org/pdf/2608.06301) |
| 2026-08-10 | [Evo-Bench](https://arxiv.org/abs/2608.09096) | 针对搜索、办公与通用 Agent 评测 Harness 演化，关注基座能力隔离和跨任务迁移。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.09096) · [PDF](https://arxiv.org/pdf/2608.09096) |
| 2026-09-01 | [HarnessDev](https://arxiv.org/abs/2609.01437) | 分 Creation 和 Evolution 两阶段，测完整运行基础设施的构造、迭代、留出任务表现和执行成本。 | Harness自进化 | [HF](https://huggingface.co/papers/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437) |
| 2026-09-04 | [τ^τ-Bench](https://arxiv.org/abs/2609.04611) | 让开发 Agent 根据真实业务材料与约束交付客服 Agent，再用留出模拟用户检验交付系统。 | Harness自进化 | [HF](https://huggingface.co/papers/2609.04611) · [PDF](https://arxiv.org/pdf/2609.04611) |
| 2026-10-09 | [AgentSWE](https://arxiv.org/abs/2610.13361) | 以创建、编辑、优化 Agent 为任务，用冻结提交和隐藏验收案例检验需求是否真正实现。 | Harness自进化 | [HF](https://huggingface.co/papers/2610.13361) · [PDF](https://arxiv.org/pdf/2610.13361) |
| 2026-10-14 | [Doc2Harness](https://arxiv.org/abs/2610.20344) | 先依照接口契约和开发文档构造 Harness，再用脚本化 mock 模型与确定性可观测通道测试实现。 | 长程Harness | [HF](https://huggingface.co/papers/2610.20344) · [PDF](https://arxiv.org/pdf/2610.20344) |

## 适应、记忆与持续进化

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-31 | [AgentStream](https://arxiv.org/abs/2608.00155) | 组织隔离、顺序和交错任务流，比较不同自进化方法在持续部署条件下的可靠性。 | Harness自进化、长程Harness | [HF](https://huggingface.co/papers/2608.00155) · [PDF](https://arxiv.org/pdf/2608.00155) |
| 2026-08-04 | [GDPevo](https://arxiv.org/abs/2608.03764) | 在企业工作流中重组训练阶段出现过的业务规则，用留出任务检验持久经验带来的可归因收益。 | RSI、Harness自进化 | [HF](https://huggingface.co/papers/2608.03764) · [PDF](https://arxiv.org/pdf/2608.03764) |
| 2026-08-04 | [ContinualSkillBench](https://arxiv.org/abs/2608.03874) | 用难度递增且可复用技能的任务序列，区分一般上下文适应与显式技能维护的贡献。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.03874) · [PDF](https://arxiv.org/pdf/2608.03874) |
| 2026-08-04 | [PAST-Bench](https://arxiv.org/abs/2608.04003) | 对照开启与关闭经验保留的新会话任务序列，同时测收益和保存、检索、更新路径证据。 | RSI、Harness自进化 | [HF](https://huggingface.co/papers/2608.04003) · [PDF](https://arxiv.org/pdf/2608.04003) |
| 2026-08-24 | [LongWoF-Bench](https://arxiv.org/abs/2608.23200) | 用机器可验证长工作流任务，比较已验证执行经验的不同外部表示与跨模型复用效果。 | Harness自进化、长程Harness | [HF](https://huggingface.co/papers/2608.23200) · [PDF](https://arxiv.org/pdf/2608.23200) |
| 2026-09-03 | [EVOHARNESSBENCH](https://arxiv.org/abs/2609.04280) | 外部逐步扩充工具、技能和 Agent，测旧能力保持与经验适应，重点刻画 Harness 变化带来的部署挑战。 | Harness自进化 | [HF](https://huggingface.co/papers/2609.04280) · [PDF](https://arxiv.org/pdf/2609.04280) |
| 2026-10-06 | [Agent Plasticity](https://arxiv.org/abs/2610.08902) | 跟踪学习成本及后续留出任务的性能收益，测经验转成持久能力的效率，而非只看最终分数。 | RSI、Harness自进化 | [HF](https://huggingface.co/papers/2610.08902) · [PDF](https://arxiv.org/pdf/2610.08902) |

## 运行控制、安全与恢复

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-08-18 | [HarnessRisk](https://arxiv.org/abs/2608.17597) | 覆盖配置、扩展、运行、持久化、行动控制和事故恢复六阶段，比较模型与 Harness 组合的安全性。 | Harness自进化 | [HF](https://huggingface.co/papers/2608.17597) · [PDF](https://arxiv.org/pdf/2608.17597) |
| 2026-08-23 | [ClawProBench](https://arxiv.org/abs/2608.22510) | 把模型与运行时作为评测单元，用轨迹同时评价正确性、过程、安全和重复执行可靠性。 | 长程Harness | [HF](https://huggingface.co/papers/2608.22510) · [PDF](https://arxiv.org/pdf/2608.22510) |
| 2026-08-28 | [LoopArena](https://arxiv.org/abs/2608.28281) | 固定执行 worker，考查 controller 多轮下达工作、要求核验和决定何时停止的能力。 | 长程Harness | [HF](https://huggingface.co/papers/2608.28281) · [PDF](https://arxiv.org/pdf/2608.28281) |
| 2026-10-04 | [UndoBench](https://arxiv.org/abs/2610.05622) | 用配对故障试验区分正常任务完成与恢复能力，检查确认丢失等情况下的重复外部副作用。 | 长程Harness | [HF](https://huggingface.co/papers/2610.05622) · [PDF](https://arxiv.org/pdf/2610.05622) |
| 2026-10-13 | [CLASHarness](https://arxiv.org/abs/2610.19128) | 在可验证计算机环境里制造多 Agent 状态、指令和资源冲突，测核验、冲突修复与交接。 | 长程Harness | [HF](https://huggingface.co/papers/2610.19128) · [PDF](https://arxiv.org/pdf/2610.19128) |
| 2026-10-15 | [JevAgentHarness / AgentDecisionBench](https://arxiv.org/abs/2610.21412) | 从孤立选择题到实际 Agent 控制评测决策模型，检验委派阈值与模型、Harness 配合。 | 长程Harness | [HF](https://huggingface.co/papers/2610.21412) · [PDF](https://arxiv.org/pdf/2610.21412) |

## 评测方法与组件诊断

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-07-30 | [Model or Harness?](https://arxiv.org/abs/2607.28802)（评测研究） | 按组件交互及责任侧定位失败，区分应修改模型、Harness、环境还是评分器；属于诊断方法。 | Harness自进化 | [HF](https://huggingface.co/papers/2607.28802) · [PDF](https://arxiv.org/pdf/2607.28802) |
| 2026-08-15 | [Harness the Memory](https://arxiv.org/abs/2608.15008)（评测研究） | 在统一 Harness 下对比多种记忆载体的能力与效率，为记忆组件选择提供受控实验。 | 长程Harness | [HF](https://huggingface.co/papers/2608.15008) · [PDF](https://arxiv.org/pdf/2608.15008) |
| 2026-08-15 | [LongRCA Bench](https://arxiv.org/abs/2608.15242) | 用长失败轨迹分别评测责任角色和最早决定性错误步骤，支撑 Harness 失败诊断。 | Harness自进化、长程Harness | [HF](https://huggingface.co/papers/2608.15242) · [PDF](https://arxiv.org/pdf/2608.15242) |
| 2026-09-17 | [Empirical Study of Harness Design](https://arxiv.org/abs/2609.20804)（评测研究） | 固定执行循环，受控比较规划、动作空间和上下文管理，分析模型能力与预算如何影响组件选择。 | 长程Harness | [HF](https://huggingface.co/papers/2609.20804) · [PDF](https://arxiv.org/pdf/2609.20804) |
| 2026-09-27 | [TraceDance](https://arxiv.org/abs/2609.33295) | 从真实部署轨迹构造特定行为的决策点续写评测，为部署问题提供有针对性的反馈。 | RSI、Harness自进化 | [HF](https://huggingface.co/papers/2609.33295) · [PDF](https://arxiv.org/pdf/2609.33295) |

## 相邻的长程 Agent 基准

| 首发日期 | 论文 | 研究重点 | 交叉方向 | 原文 |
| --- | --- | --- | --- | --- |
| 2026-09-21 | [OSWorld-Pro](https://arxiv.org/abs/2609.24890)（相关研究） | 将计算机使用任务拆成可评估子目标，诊断执行过程中的错误，可辅助比较不同 Harness 的效果。 | 长程Harness | [HF](https://huggingface.co/papers/2609.24890) · [PDF](https://arxiv.org/pdf/2609.24890) |
| 2026-09-25 | [AgentWorld](https://arxiv.org/abs/2609.31590)（相关研究） | 评测多角色长程协作，并追踪行动对结果的因果贡献，可用于比较通信、分工和编排机制。 | 长程Harness | [HF](https://huggingface.co/papers/2609.31590) · [PDF](https://arxiv.org/pdf/2609.31590) |
| 2026-10-06 | [CheckerBench / CheckerLab](https://arxiv.org/abs/2610.07557)（相关研究） | 要求 Agent 完整开发静态分析检查器，独立重建并测诊断质量，可检验长程编码 Harness。 | 长程Harness | [HF](https://huggingface.co/papers/2610.07557) · [PDF](https://arxiv.org/pdf/2610.07557) |
| 2026-10-09 | [APEX-Harm](https://arxiv.org/abs/2610.13623)（相关研究） | 在大型共享专业工作区测提示和脚本注入，同时观察任务完成与未授权行为。 | 长程Harness | [HF](https://huggingface.co/papers/2610.13623) · [PDF](https://arxiv.org/pdf/2610.13623) |
