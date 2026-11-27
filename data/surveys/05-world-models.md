# 最近三个月 World Model 论文阅读清单

时间范围：2026-07-29 至 2026-10-29。收录 40 篇，日期采用 arXiv 首次提交日期；本清单中最新论文为 2026-10-27。包含 35 篇分类主清单与 5 篇 Hugging Face 本周补充论文。

本清单结合已有 AI 论文日报与 arXiv 专题检索，按研究问题精选。标题、日期和原文链接经核对；方法与实验概述依据原文摘要，数值均为论文在其指定设置下报告的结果。

## 从哪几篇开始

| 阅读目标 | 推荐顺序 | 主要看什么 |
| --- | --- | --- |
| 建立整体认识 | An Introduction to World Models for Generalist Agents → From Generation to Simulation | 世界模型、策略、生成器与模拟器的边界 |
| 视频与可交互世界 | MiniWorld → WorldCrafter → WorldPlay2 → BoxWorld | 因果流式生成、持久状态、动作控制与规则执行 |
| 潜空间规划 | D-JEPA → RoboJEPA → LeWAM → OpTTA | 预测误差、动作选择与闭环适应之间的关系 |
| 机器人世界动作模型 | GE-Act 2.0 → InternW0 → Ropedia W0 → RynnWorld-Latent | 预测与动作联合训练，以及跨本体数据和动作接口 |
| Agent、Harness 与自进化 | WMRL → GAVEL → Trace2Env → RSI-Anything → Dwell | 模拟反馈、执行前验证、持久状态和策略与模型共同更新 |
| 判断模型是否真正有用 | WorldExam → WorldMemBench → AnyGoal → WorldFailBench | 反应、记忆、未见目标泛化和失败机制是否正确 |
| 跟进本周 Hugging Face | World-in-Context → Rollback → MLE-World → JAM | 交互控制、反事实训练、实验结果预测与未来监督的真实作用 |

## 先区分四种研究对象

| 类型 | 典型输入与输出 | 成效应如何判断 |
| --- | --- | --- |
| 视频世界模型 | 观察历史与动作 → 未来视频或场景状态 | 动作响应、空间一致性、状态持续性、生成延迟 |
| 潜空间世界模型 | 状态表征与动作 → 未来表征 | 多步动力学一致性、动作排序、规划成功率 |
| 世界动作模型（WAM） | 观察与任务 → 未来状态和动作 | 预测与控制是否互相促进，真实执行是否改善 |
| Agent 环境与世界代理 | 工具调用、代码或任务动作 → 状态变化、执行反馈或验证信号 | 与真实环境的一致性、训练收益、迁移和交互成本 |

最后一类范围较广，包含显式图模型、语言模拟器与生成的可执行环境。阅读时需要区分它们与学习出的神经动力学模型。

## 一、概念、综述与研究框架：3 篇

### 1. An Introduction to World Models for Generalist Agents

2026-10-22 · [论文原文](https://arxiv.org/abs/2610.30789)

从部分可观测马尔可夫决策过程（POMDP）出发，连接控制、动力系统、信号处理与强化学习，解释不同世界模型学到了什么、如何训练、如何服务决策，并讨论世界建模与策略学习如何通过条件预测统一。

**适合先读：** 建立术语和问题框架。这是概念导读，不是穷尽所有方法的综述。

### 2. Quo Vadis, World Modeling?

2026-08-03 · [论文原文](https://arxiv.org/abs/2608.02713)

提出以 Agent 可使用的反馈为中心理解世界建模，将世界代理分为动力学、空间、执行、记忆经验、技能和奖励验证六种形式，并区分推理时指导、训练时优化、Agent 与代理共同演化三个层级。

**阅读重点：** 对接 Agent 与自进化研究的分类框架。其定义主动扩展到了记忆、技能和验证代理，使用的是较宽泛的 world model 概念。

### 3. From Generation to Simulation: How Far Are World Models from Being True Simulators?

2026-08-24 · [论文原文](https://arxiv.org/abs/2608.23070)

以传统模拟器的八项能力为参照，比较潜动力学、视频生成和联合嵌入预测三条路线。分析指出，结构化状态反馈、可复现的长程演化及物理规律约束，仍是生成模型替代模拟器时的重要缺口。

**阅读重点：** 如何判断“生成得像”距离“可以当模拟器使用”还有多远。该论文虽然发表于本窗口，梳理的 200 篇工作截至 2026 年 6 月。

## 二、视频、交互与持久状态：8 篇

### 4. StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation

2026-07-29 · [论文原文](https://arxiv.org/abs/2607.26754)

联合预测画面与游戏内部状态，例如血量、技能值和计时器。视觉与状态分支保留各自表征，同时交换信息，让状态规则约束后续画面，减少外观合理但游戏机制错误的生成。

**阅读重点：** 显式状态变量如何帮助模型遵守规则；适合与 BoxWorld 的外部规则引擎路线对照。

### 5. MiniWorld: Democratizing the Training of Video World Models from Scratch

2026-08-02 · [论文原文](https://arxiv.org/abs/2608.01127)

在预训练 Video VAE 的潜空间中，从头训练块因果视频扩散 Transformer，结合 Flow Matching、分块噪声安排和两阶段训练。推理使用滚动 KV 缓存与异步去噪，控制流式生成的计算开销。

**阅读重点：** 适合作为视频世界模型的工程入口。论文称视频模型可在单台 8-GPU 服务器上用数天训练；“从头训练”不包括其使用的预训练 VAE。

### 6. WorldCycle: Self-Verifiable Reinforcement Learning for Long-Horizon Video World Models

2026-08-05 · [论文原文](https://arxiv.org/abs/2608.04964)

利用可逆动作组成的闭环构造无标注验证信号：正向动作与逆向动作执行后，应返回初始状态。用空间闭合与重复循环的一致性奖励进行强化学习，减少长程生成漂移，并提出 CycleBench。

**阅读重点：** 没有任意动作序列的真实未来视频时，如何构造可验证反馈。闭环约束依赖动作可逆及状态应返回的设置，不适用于所有不可逆物理过程。

### 7. SolarWM: Open Data and Scalable Training for Long-Horizon Video World Models

2026-09-02 · [论文原文](https://arxiv.org/abs/2609.02886)

提供多源视频数据处理和适配不同基础模型的训练框架，统一视觉、相机几何、文本和质量信息。训练流程串联双向适配、自回归初始化和分布匹配蒸馏，支持相机条件下的长程交互生成。

**阅读重点：** 多源数据怎样形成一致监督，以及短片段训练如何支持更长 rollout。摘要中的分钟至小时级生成长度，不等于该时间尺度内全部状态始终正确。

### 8. WorldCrafter: Consistent Video World Model with Implicit 3D-aware Memory

2026-09-21 · [论文原文](https://arxiv.org/abs/2609.24984)

学习可按相机视角查询的隐式三维记忆。记忆编码器整合历史多视图观察，位姿条件读出模块将其压缩成面向目标视角的固定数量 token，再供视频生成器使用。

**阅读重点：** 在有限上下文预算下，怎样保留旧观察并支持视角回访；与显式几何记忆形成清晰对照。

### 9. WorldPlay2: Extending Real-Time Interactive World Models in Control and Horizon

2026-09-28 · [论文原文](https://arxiv.org/abs/2609.35560)

将逐帧动作控制与场景外观、人物身份、动态事件等语义控制分开表示。教师和学生共用压缩记忆 token，并通过 Stable Forcing 与完整 rollout 回放改善长程蒸馏稳定性。

**阅读重点：** 多种控制信号、历史记忆和实时推理之间如何协调；适合研究交互世界的系统设计。

### 10. Persistent Planar Memory for Video World Models（PPMem）

2026-10-16 · [论文原文](https://arxiv.org/abs/2610.23795)

用有方向的平面基元保存持久三维结构。每个自回归视频块同时预测 RGB 和平面几何，将新几何合并到记忆中，再通过渲染深度约束下一块生成。

**阅读重点：** 显式几何既是生成条件，也能导出深度、法线和表面；与 WorldCrafter 的隐式视角记忆比较表示成本与适用场景。

### 11. BoxWorld: Let World Engines Control and Video Generators Render

2026-10-26 · [论文原文](https://arxiv.org/abs/2610.36371)

编码 Agent 根据用户规则创建世界引擎，负责判断交互结果，并通过布局框、持久属性和动态状态向生成器提供状态流。视频生成器负责将状态渲染为连续画面，训练中学习物体对应、状态变化和历史一致性。

**阅读重点：** 显式规则执行与生成式渲染的组合。其规则引擎承担了部分状态转移责任，不能把结果全部归因于视频模型学习到了物理规律。

## 三、JEPA、潜空间预测与规划：5 篇

### 12. D-JEPA: A Decision-Aligned Latent World Model

2026-09-21 · [论文原文](https://arxiv.org/abs/2609.24749)

针对“预测的未来更接近目标，却导致更差实际动作结果”的问题，利用已执行动作的结果学习候选未来之间的相对关系，调整决策附近的潜空间几何，使潜距离更适合动作选择。

**阅读重点：** 预测精度和决策正确性之间的差距；核心是动作候选的排序，而不只是整体重建或预测误差。

### 13. RoboJEPA: Scaling Robotic Latent World Models

2026-10-07 · [论文原文](https://arxiv.org/abs/2610.10515)

在覆盖 12 种机器人本体的数据上训练 JEPA 世界模型，研究模型、数据与计算规模如何影响潜空间想象误差，并检验该误差与下游机器人规划表现的关系。展示通过单张目标图像进行真实机器人规划。

**阅读重点：** 世界模型的规模规律及可用于预测规划质量的指标。论文报告的相关性和缩放规律应结合其数据与任务设置理解。

### 14. LeWAM: End-to-End World and Action Modeling with JEPAs

2026-10-08 · [论文原文](https://arxiv.org/abs/2610.12818)

联合训练下一潜状态预测与动作 Flow Matching，并用各向同性高斯约束组织潜状态。一个模型同时支持直接策略执行，以及通过潜动力学评估采样动作的规划。

**阅读重点：** 将世界预测和控制端到端训练，而非先训练表示再接外部策略；适合比较直接动作执行与测试时规划的收益和计算成本。

### 15. Adapt for Planning, Not just Prediction: Optimistic Test-Time World Model Adaptation（OpTTA）

2026-10-26 · [论文原文](https://arxiv.org/abs/2610.35636)

测试时同时优化已观察转移的预测损失和候选 rollout 的到达目标代价，避免模型只拟合自己已经执行过的动作。该目标在不额外增加环境交互的条件下，将规划目标纳入闭环适应。

**阅读重点：** 分布变化时模型应该怎样在线更新。仅适配预测器的设置下，论文报告平均规划成功率相对冻结模型提高 13.5 个百分点，预测损失单独适配的对照提高 6.9 个百分点。

### 16. Video World Models Need Predictable Latents

2026-10-26 · [论文原文](https://arxiv.org/abs/2610.34663)

指出为图像重建训练的潜空间未必适合动力学预测。结合时间预测目标与依赖过去观察的解码器，使表示更容易预测，同时保留像素空间的未来生成能力。

**阅读重点：** 连接生成式视频模型与潜空间规划两条路线；适合研究 VAE 或编码器设计，而不只改预测器。论文还比较了生成视频用于策略评估时与真实结果的一致性。

## 四、机器人、世界动作模型与驾驶：7 篇

### 17. GE-Act 2.0: Pretraining and Scaling a World-Action Model for Robotic Manipulation

2026-09-04 · [论文原文](https://arxiv.org/abs/2609.05588)

组合面向控制的自编码器、单步视觉规划器和逆动力学模型，分别预训练后联合优化。通过筛选与记录动作在行为上兼容的预测未来，缓解未来视觉与动作监督不匹配。

**阅读重点：** 无动作视频与带动作交互数据如何共同支持 WAM 预训练。实验直接评测预训练检查点，覆盖 100 个任务与未见场景条件。

### 18. InternW0: A Foundational Physical World Model for Efficient Real-World Interactions

2026-09-23 · [论文原文](https://arxiv.org/abs/2609.27656)

视频专家提供较长时域的预测，轻量动作专家以更高频率执行；利用 KV 复用和新观察条件下的上下文路由，减少每次动作更新重新生成未来的开销。接触相关后训练进一步加入力和触觉信息。

**阅读重点：** 预测与动作的异步多频率协作，以及真实环境变化后如何及时修正控制。实验包含多阶段实验室操作与精细接触任务。

### 19. SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models

2026-10-09 · [论文原文](https://arxiv.org/abs/2610.13781)

为驾驶模型探索出的高奖励轨迹，在重建的真实场景中渲染匹配的未来视频，同时优化轨迹规划与视频预测。有限渲染预算优先分配给预测误差较大的高奖励候选，推理时直接输出轨迹，无需模拟器调用。

**阅读重点：** 对日志中未执行过的动作，如何获得独立的视觉监督。它展示世界动作模型在自动驾驶中的训练方式。

### 20. GreenWAM: A World Foundation Model for Robotics

2026-10-13 · [论文原文](https://arxiv.org/abs/2610.18774)

用共享解剖动作空间描述 20 类机器人，联合训练视觉生成、动作条件预测和世界动作模式，并从生成模型拆出动作专家形成策略。比较同一基础模型服务预测与控制两种角色时的效果。

**阅读重点：** 统一动作接口、动作专家拆分时机，以及策略适配过程中保留世界模型训练目标对环境变化鲁棒性的影响。

### 21. Ropedia W0: Scaling Loco-Manipulation World Models across Embodiments with Human Experience

2026-10-19 · [论文原文](https://arxiv.org/abs/2610.26855)

结合人类第一视角和机器人数据，用相机位姿描述移动、投影骨架描述操作，联合覆盖移动与操作。论文构建跨本体训练数据和长程遥操作评测，并考察人类数据扩展对机器人任务的帮助。

**阅读重点：** 人类经验如何迁移到不同机器人，以及统一运动学表示能否兼顾移动和精细操作；另有策略评估、规划和世界动作建模应用。

### 22. DRILL: Training World Models to Improve Policies, Not Predict Pixels

2026-10-22 · [论文原文](https://arxiv.org/abs/2610.30814)

将“用想象轨迹训练策略后，策略回报是否提高”作为世界模型优化目标。双层训练包含近似的误差重加权版本和对策略内层更新求元梯度的版本，并在机器人操作模拟任务上比较下游学习效果。

**阅读重点：** 世界模型应如何为策略训练服务。论文在其设置中展示像素误差变大仍可能带来更好的策略，是理解评价目标错位的重要例子。

### 23. RynnWorld-Latent: A Cross-Embodiment World Model Conditioned on Universal Latent Actions

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.36791)

以具有三维依据的潜动作作为共享条件接口，联合使用人类视频、机器人演示和模拟数据，无需统一各本体的原生动作格式。通过目标机器人命令生成演示，或把来源动作迁移到编辑后的初始场景，形成合成训练数据。

**阅读重点：** 潜动作能否连接异构视频与机器人控制，以及合成数据是否改善真实机器人策略，而不只提高视频预测指标。

## 五、Agent、Harness 与自进化交叉：6 篇

### 24. Scaling Automatic Research Agents via World Models（WMRL）

2026-08-12 · [论文原文](https://arxiv.org/abs/2608.12564)

针对研究 Agent 强化学习中真实代码执行和独立沙箱占据大量时间的问题，用世界模型替代部分环境执行，并用在线去偏与逆方差去噪缓解预测奖励的偏差和噪声。论文在其研究任务设置中报告训练加速 3–4 倍。

**阅读重点：** 世界模型作为昂贵执行反馈的代理，尤其适合 AutoResearch、代码实验和训练成本优化；首次发布日期早于它在部分日报中的出现时间。

### 25. GAVEL: Graph World Models for Verified and Efficient Long-Horizon LLM Task Planning

2026-09-16 · [论文原文](https://arxiv.org/abs/2609.19315)

显式图表示物体关系、动作前置条件与效果，以及未观测位置的概率信念。在执行前预测并检查 LLM 计划，自动修复可由图规则直接处理的错误，仅将需要语义推理的问题交回 LLM 重规划。

**阅读重点：** 世界状态如何成为长程 Harness 的验证与修复组件。这里采用结构化图和规则，不是通过生成视频模拟环境。

### 26. From Traces to Agentic Worlds: Agentic Language World Models for Interactive Environment Simulation（Trace2Env）

2026-10-05 · [论文原文](https://arxiv.org/abs/2610.06100)

当原始系统不可访问、只留下交互轨迹时，整理环境 schema、证据与行为知识形成 worldbook。运行时由世界模型 Agent 联合 worldbook 和持久状态，推断动作的观察结果及后续影响。

**阅读重点：** 语言模型如何充当有状态环境。论文用真实环境回放检验模拟交互中产生的动作是否仍然有效，而不仅比较单步文本相似度。

### 27. RSI-Anything: Unlocking Recursive Self-Improvement with World Models

2026-10-09 · [论文原文](https://arxiv.org/abs/2610.13912)

利用预测世界模型选择动作与学习数据，再由真实反馈驱动策略或工作流改善，并按条件适配世界模型。组件与兼容性检查决定是否保留更新后的策略与模型组合。

**阅读重点：** 世界模型参与持久自改进的闭环，尤其是策略更新后预测器是否仍然适用。保持代码生成代理不变的代码修复设置中，论文报告成功率从静态验证器的 26.3%，经预测选择提升到 29.2%，再经模型适配到 31.2%，测试使用量相近。

### 28. Agent World Model in the Wild: Computer-Use Agent Environment Synthesis（WildAWM）

2026-10-19 · [论文原文](https://arxiv.org/abs/2610.26828)

生成同时支持 GUI、MCP 和 CLI 的可执行环境，并通过实际执行、多裁判一致性与反事实检查筛选任务和验证器。构建 341 个长程环境任务对，在合成环境中训练后检验跨基准迁移。

**阅读重点：** 这里的世界模型主要体现为可执行环境合成，适合研究训练环境生成与评测器质量；与神经网络预测下一状态的路线应分别比较。

### 29. Vision-Language Agents Can Learn in Their Own Latent Worlds（Dwell）

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.36925)

将 VLM 作为循环潜状态转移算子，同时承担世界模型与策略两种角色。从真实交互中学习预测动作后果，再通过潜空间想象改善策略，并随交互分布变化调整模型。

**阅读重点：** 不重建未来画面，能否获得足够支持行为改善的预测。论文在五个交互视觉环境中比较学习表现与想象计算开销，与 DRILL 可配套阅读。

## 六、评测、泛化与局限：6 篇

### 30. WorldExam: Benchmarking World Models from Apparent Appearance to Inherent Reactivity

2026-08-03 · [论文原文](https://arxiv.org/abs/2608.02603)

用视觉质量、控制遵循、空间一致性和世界反应四层能力构成诊断框架，覆盖 1,474 个案例和八类任务。重点检验输入未明确描述的环境后果，能否根据场景状态合理发生。

**阅读重点：** 控制人物行动与正确模拟周围世界反应之间的差别；高画质和指令遵循不能替代这一检验。

### 31. PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives

2026-08-13 · [论文原文](https://arxiv.org/abs/2608.13552)

让多模态 Agent 玩家围绕长程目标主动操作世界模型，避免固定动作序列对不同控制接口造成不公平比较。171 个场景覆盖几何一致性、交互忠实性，以及视野内外的状态演化。

**阅读重点：** 从被动观看视频转向实际交互评测；适合研究可玩世界、Agent 探测和长程一致性。

### 32. WorldMemBench: A Comprehensive Benchmark for Memory of Video World Models

2026-10-13 · [论文原文](https://arxiv.org/abs/2610.19063)

通过相机离开、多次回访和事件状态变化，分别评估静态内容保留与动态状态演化。260 个案例覆盖身份、物体、环境外观及几何、事件推进和状态持续性。

**阅读重点：** 记住初始外观与正确记住“事情已经发生过”是不同能力；多次回访可揭示单次回访无法发现的退化。

### 33. AnyGoal: On World Model Generalization Beyond Expert Rollouts

2026-10-19 · [论文原文](https://arxiv.org/abs/2610.26844)

改变任务目标，使状态因素和动作各自仍在训练支持范围内，但它们的组合在专家轨迹中较少出现。由此检验世界模型能否组合已知因素，完成新的动力学预测和规划。

**阅读重点：** 区分复现专家轨迹与学会可复用动力学；适合设计世界模型的分布外评测。

### 34. WorldFailBench: Do World Models Understand Policy Failures?

2026-10-24 · [论文原文](https://arxiv.org/abs/2610.33565)

评测世界模型是否复现策略的失败原因、失败阶段，以及场景变化引起的成功与失败边界。覆盖 LIBERO、RoboTwin 和真实人形机器人操作，比较七种世界模型。

**阅读重点：** 模型预测最终成功或失败，并不足以证明它能可靠诊断策略；对用模拟 rollout 训练、筛选策略尤其重要。

### 35. Understanding the limits of latent world models

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.37588)

通过环境状态转移与学习到的潜动力学之间的等变条件，定义更严格的忠实世界模型，并提出 latent rollout consistency（LRC）评估动作条件预测。论文在所研究模型与环境中发现，任务成功并不意味着潜空间忠实反映了真实动力学。

**阅读重点：** 为“模型学会了环境规律”提供独立于任务分数的检查。该结论针对论文测试范围，不能据此判定所有潜世界模型均无效。

## 七、Hugging Face 本周补充：5 篇

以下论文来自 2026-10-23 至 2026-10-29 的在线日报补查，同时核对 arXiv。这里标注的是论文首次提交日期，可能早于进入 Hugging Face 日报的日期。

### 36. World-in-Context: Interactive Video World Modeling with In-Context Conditioning

2026-10-23 · [论文原文](https://arxiv.org/abs/2610.33169) · [Hugging Face](https://huggingface.co/papers/2610.33169)

将视角、人物动作与相机控制统一表示为共享自注意力空间中的显式 token，并用累积控制转移参数化时序位置编码，保持不同执行区间之间的连续性。

**阅读重点：** 区分人物动作与镜头运动，研究混合控制和视角切换。适合与 WorldPlay2 的分解式控制接口比较。

### 37. Rollback: Experience Backtracking in World Models for Policy Improvement

2026-10-26 · [论文原文](https://arxiv.org/abs/2610.36068) · [Hugging Face](https://huggingface.co/papers/2610.36068)

在世界模型中回退到关键决策点，尝试其他动作并比较后果，从而形成细粒度动作监督。分布式想象搜索与异步真实机器人执行相结合，真实转移通过轻量 LoRA 更新世界模型，再驱动下一轮策略改进。

**阅读重点：** 世界模型除了向前模拟，还能提供现实环境难以实现的反事实回溯；真实经验与想象数据如何形成相互校正的闭环。

### 38. Hy-Nomas: Towards Free-form Interactive World Generation

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.36729) · [Hugging Face](https://huggingface.co/papers/2610.36729)

8B 视频扩散模型支持多轮自由文本指令和连续相机控制。将描述性上下文持续保留，把动作指令限定在对应时间窗口，并用视觉语言提示增强器将交互历史转换为下一段生成条件。

**阅读重点：** 多轮互动中哪些条件应该持续生效、哪些应该过期；训练课程逐步引入因果生成、文字交互、相机控制和模型自产历史。

### 39. MLE-World: Predicting Machine Learning Experiment Outcomes with a Learned World Model

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.37175) · [Hugging Face](https://huggingface.co/papers/2610.37175)

根据程序与数据描述预测终端输出，包括错误、训练日志和验证分数，同时估计置信度。研究 Agent 可据此比较多个候选程序，在低置信度时调用真实执行，支持修订、Best-of-N、成对判断、融合与 UCB 式搜索。

**阅读重点：** 与 WMRL 对照阅读：WMRL 侧重降低强化学习中的执行成本，MLE-World 侧重研究 Agent 推理时的候选搜索与执行分配。后者在 17 个 MLE-bench Lite 任务上评估。

### 40. Vision-Language-Action or World-Action? Just Action Models（JAM）

2026-10-27 · [论文原文](https://arxiv.org/abs/2610.37219) · [Hugging Face](https://huggingface.co/papers/2610.37219)

将骨干初始化、未来监督目标、推理时是否保留预测组件三个因素拆开比较。用 foresight loss 让当前观察特征预测未来的冻结编码，训练后移除预测头，不进行视觉生成，也不增加部署时的预测组件。

**阅读重点：** 这是世界动作模型的对照与训练目标研究，不是部署时显式运行的世界模拟器。它帮助判断 WAM 的收益到底来自未来监督、初始化，还是在线生成与规划。

## 适合继续追的研究问题

| 问题 | 可对照论文 | 可以具体观察的证据 |
| --- | --- | --- |
| 世界模型怎样真正帮助 Agent 自进化？ | WMRL、RSI-Anything、Dwell、DRILL、Rollback | 相同真实交互预算下的策略收益，以及模型随策略变化后的误差 |
| 长程一致性需要哪种记忆？ | WorldCrafter、PPMem、WorldPlay2、WorldMemBench | 多次回访、遮挡后重现、事件发生后的持久状态 |
| 预测目标应怎样贴近决策？ | D-JEPA、LeWAM、OpTTA、DRILL、JAM | 动作排序、规划成功率和策略更新收益，而不只看预测损失 |
| 规则应学习还是显式执行？ | StatePlay、BoxWorld、GAVEL | 未见动作组合、状态查询、规则修改后的结果正确性 |
| 人类视频怎样服务机器人？ | GE-Act 2.0、Ropedia W0、RynnWorld-Latent | 跨本体迁移、动作忠实度和合成数据带来的真实执行提升 |

## 检索与来源

检索截至 2026-10-29，以 arXiv 首次提交时间限定窗口。已有日报覆盖窗口中的 88 个日期，包含 2,593 篇去重论文；关键词初筛得到 247 篇候选。补充 arXiv 检索以 world model、world models、interactive video、world simulator、latent dynamics、action-conditioned、model-based reinforcement learning 等标题或摘要词检索，共获得 1,122 条去重结果，再按主题相关性与路线覆盖筛选。

另在线补查 Hugging Face [10 月 23 日](https://huggingface.co/papers/date/2026-10-23)、[24 日](https://huggingface.co/papers/date/2026-10-24)、[25 日](https://huggingface.co/papers/date/2026-10-25)、[26 日](https://huggingface.co/papers/date/2026-10-26)、[27 日](https://huggingface.co/papers/date/2026-10-27)、[28 日](https://huggingface.co/papers/date/2026-10-28)、[29 日](https://huggingface.co/papers/date/2026-10-29) 日报，以及原存档缺失的 [10 月 17 日](https://huggingface.co/papers/date/2026-10-17)。在线初筛得到 24 篇相关候选，并据此向主清单补入第 36–40 篇。抓取时 10 月 29 日列表为 7 篇，属于当日已公布内容；10 月 17、24、25 日 API 返回空列表。历史存档与这次补查共同覆盖了窗口内的全部 93 个日期。

检索范围包含较宽泛的 Agent 世界代理，但没有将所有视频生成、静态三维重建或普通预测论文都作为核心世界模型工作收录。本文是阅读导航，不是全部相关文献的完整目录。
