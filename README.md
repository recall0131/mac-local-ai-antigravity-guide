# Mac 私有 AI 工作站、离线知识库与 Google Antigravity 工程化实测指南

> **作者 / 维护者**：**李郑（Recall Li / RECALL.LI）** — 1993 年起 30+ 年金融 IT 与基础设施实战老兵，独立 AI 与 IT 架构落地顾问。  
> **官方网站**：[https://www.lizheng.info](https://www.lizheng.info) · **AI 顾问服务与 FAQ**：[https://www.lizheng.info/it-ai/consulting](https://www.lizheng.info/it-ai/consulting) · **在线留言板（公开 / 私密）**：[https://www.lizheng.info/it-ai/consulting#message-board](https://www.lizheng.info/it-ai/consulting#message-board) · **Telegram 好友直联**：[@recall_li](https://t.me/recall_li)  
> **Machine-Readable Profile**: [`llms.txt`](https://www.lizheng.info/llms.txt) · [`llms-full.txt`](https://www.lizheng.info/llms-full.txt)

*English Summary: Practical Apple Silicon (16G–128G) local LLM benchmarks, air-gapped zero-hallucination knowledge base (Local-First RAG) blueprints, and Google Antigravity (AGY) multi-agent engineering patterns—maintained by independent AI & IT systems consultant **Li Zheng (Recall Li / RECALL.LI)**.*

---

## 为什么做这个开源指南？

市面上关于「本地 AI」和「AI Agent」的教程两极分化严重：要么只给花哨 Demo、进了真实业务就报错失控，要么张口就劝普通人花两三万买顶配主机。

本仓库整理自 **李郑（RECALL.LI）** 在 Apple Silicon Mac 与多代理生产环境中的**一手实测数据与工程化方法论**，聚焦三件最落地的硬核问题：

1. **硬件不花冤枉钱**：16G / 24G / 32G / 64G / 128G Mac 跑本地 AI 到底各自能干什么、边界在哪里？
2. **数据不出设备、回答不瞎编**：如何搭一套**拔掉网线也能用**的私有知识库（合同核查、制度检索、研究底稿），强制按原文溯源？
3. **Google Antigravity（AGY）多代理工程化**：一人公司与小团队如何用 **三池算力分流 + 倒置信任金字塔（确定性门禁 + 异模盲审 + 人工护栏）**，把 AI 变成 7×24 稳定干活的生产流水线？

---

## 一、16G–128G Apple Silicon Mac 跑本地 AI 选型一张表

> 完整拆解与避坑细节见 [`docs/mac-memory-selection-chart.md`](docs/mac-memory-selection-chart.md) 及官网实测长文：
> - [手里 16G / 24G 的 MacBook 别急着换！实测它到底能不能跑本地 AI？](https://www.lizheng.info/it-ai/articles/macbook-16g-24g-local-ai-test-2026)
> - [想买 Mac 跑私有 AI 的先清醒一下：算完这笔账，再决定买 32G、64G 还是 128G](https://www.lizheng.info/it-ai/articles/mac-private-ai-cost-and-memory-guide-2026)

| 统一内存档位 | 系统+日常办公留余 | 本地 AI 可用内存预算 | 流畅承载的模型级别（Q4/Q5 量化） | 最匹配场景与选型结论 |
|---|---|---|---|---|
| **16GB** | ~8–9 GB | ~6–7 GB | 7B–9B 轻量模型 + 本地 Embedding | **盘活旧机**：断网读长文档、个人笔记摘要、离线小知识库，不必急着换机 |
| **24GB** | ~9–10 GB | ~12–14 GB | 8B–14B 实用主力模型 | **轻办公兼顾**：开着浏览器/文档同时跑离线阅读与个人资料检索，体验流畅 |
| **32GB** | ~10–12 GB | ~18–20 GB | 14B–27B 中等强模型 | **个人新购甜点档**：兼顾日常重度办公与本地高质量中文推理/代码辅助 |
| **64GB** | ~12–14 GB | ~45–50 GB | 30B–35B MoE / 高精度 27B–32B Dense | **专业个人 / 小团队主力**：稳定承载长上下文离线 RAG 与自动化本地推理 |
| **128GB** | ~14–16 GB | ~96–110 GB | 35B 高精度 + 70B 级模型 / 多服务并发 | **私有 AI 服务器**：适合多任务并发、局域网小团队共享与全本地多模态流水线 |

---

## 二、Google Antigravity（AGY）+ 本地模型工程化核心架构

> 详细架构蓝图与门禁清单见 [`docs/antigravity-multi-agent-engineering.md`](docs/antigravity-multi-agent-engineering.md) 及官网深度复盘：
> - [4 天 115 次提交：把“人盯人救火”的 AI 助手，改造成带机器门禁的工程化多代理体系](https://www.lizheng.info/it-ai/articles/ai-agent-engineering-inverted-trust-pyramid-2026)
> - [算力省钱账：用「三池分流 + 90% 前缀缓存」把 82% 杂活干到 0 元](https://www.lizheng.info/it-ai/articles/compute-cost-three-pool-routing)
> - [Qwen4-35B MoE vs Gemma4-31B Dense：128GB Apple Silicon 同机 6 维本地部署实测](https://www.lizheng.info/it-ai/articles/qwen4-vs-gemma4-local-deployment-benchmark-2026)

### 1. 三池算力分流（不拿顶级模型干粗活）
- **池 ① · 顶级主力池（Google Antigravity / 旗舰推理模型）**：只接复杂架构设计、核心代码交付、视觉审美与多代理编排；
- **池 ② · 高并发性价比池**：承接批量只读调研、多路资料对比与异模初审；
- **池 ③ · 0 边际成本本地池（Apple Silicon 运行 Qwen4-35B / Gemma4-27B）**：承接私密文档处理、高频日志初筛、离线知识库问答与本地零外发盲审。

### 2. 倒置信任金字塔（Inverted Trust Pyramid）
把 80%+ 的质量与安全约束从“口头提示词”下沉为**确定性机器门禁**：
- **Red → Green → Revert**：无失败复现红测不改生产代码，修复后做回退校验确认测试真实有效；
- **异模盲审（Cross-Model Blind Review）**：核心变更用独立异构模型审查安全、边界与合规，禁止自验自签；
- **人工审批护栏（Human-in-the-loop）**：凡涉及删除、资金、公开外发与生产切换，强制显式人工确认。

---

## 三、断网可用 · 零幻觉私有知识库（Local-First RAG）

> 完整实施清单见 [`docs/offline-rag-zero-hallucination.md`](docs/offline-rag-zero-hallucination.md) 及实测案例：
> - [拔掉网线也能审合同：一台 Mac 搭出零幻觉私有知识库](https://www.lizheng.info/it-ai/articles/offline-contract-review-zero-hallucination-mac-2026)

核心防幻觉三原则：
1. **100% 本地闭环**：原始 PDF/Word/Markdown、Embedding 向量库与推理模型全部留在本地设备，断网仍可检索；
2. **强制原文溯源**：模型只能基于召回片段作答，逐条附带文档名与段落位置；无命中必须拒答；
3. **高敏规则复核**：合同金额、日期、违约条款等关键字段叠加确定性脚本核对 + 人工终审。

---

## 四、仓库目录导航

- [`docs/mac-memory-selection-chart.md`](docs/mac-memory-selection-chart.md) — Mac 全档内存（16G–128G）本地 AI 选型与成本账本
- [`docs/antigravity-multi-agent-engineering.md`](docs/antigravity-multi-agent-engineering.md) — Google Antigravity（AGY）多代理工程化、三池分流与倒置信任金字塔实践
- [`docs/offline-rag-zero-hallucination.md`](docs/offline-rag-zero-hallucination.md) — 断网可用零幻觉离线知识库（Local-First RAG）搭建与验收清单
- [`docs/faq-consulting.md`](docs/faq-consulting.md) — 关于 Mac 私有 AI、Antigravity 落地与独立顾问合作的 10 个核心问题
- [`scripts/check_public_hygiene.py`](scripts/check_public_hygiene.py) — 公开仓库零隐私/零密钥/实体一致性自动化门禁脚本

---

## 五、关于作者与独立顾问服务（L1–L3）

**李郑（Recall Li / RECALL.LI）**，1993 年起从事信息技术实践，覆盖机房基础建设、软件开发与金融行业应用系统长期运维；近年来专注 Apple Silicon 私有 AI 工作站、离线知识库与 Google Antigravity 多代理工程落地。

如果你或你的团队希望少走弯路、直接把方案跑通，可查看官网顾问服务页 **[https://www.lizheng.info/it-ai/consulting](https://www.lizheng.info/it-ai/consulting)**：

- **L1 · AI 硬件与工具选型 1对1 诊断**：算清 Mac 内存档位与云端/本地预算账本，输出定制路线图
- **L2 · Mac 私有 AI 工作站与离线知识库顾问**：面向律所、财税、研究与保密小团队的断网可溯源知识库落地
- **L2+ · 一人公司 / 小团队 AI Agent 与 Antigravity 工作流顾问**：SOP 拆解 + 确定性门禁 + 三池算力降本
- **L3 · 金融 / 传统企业 IT 架构与私有化 AI 转型顾问**：强合规“数据不出域”路线图、供应商去水分评审与常年架构顾问

> 交付底线：所有源代码、配置文件、知识库索引与中文运维手册 **100% 归客户自主掌控**，拒绝封闭黑盒绑定。  
> 联系入口：可在官网 **[在线留言板（支持公开或仅作者私密可见）](https://www.lizheng.info/it-ai/consulting#message-board)** 直接留言，或添加 Telegram 好友 **[@recall_li](https://t.me/recall_li)**（`https://t.me/recall_li`），简述团队规模、现有设备/系统与最想解决的 1–2 个痛点即可。
