# Apple Silicon Mac（16G–128G）跑本地 AI 选型与成本账本

> 作者：**李郑（Recall Li / RECALL.LI）** · 官网实测合集：[https://www.lizheng.info/it-ai/articles](https://www.lizheng.info/it-ai/articles) · 1对1 选型诊断：[https://www.lizheng.info/it-ai/consulting](https://www.lizheng.info/it-ai/consulting)

## 一、核心原则：内存容量 > 芯片代际，先算场景再买机器

Apple Silicon 的统一内存（Unified Memory）让 Mac 成为个人与小团队搭建静音、低功耗私有 AI 工作站的高性价比载体。但最常见的踩坑是**脱离真实工作流盲目追顶配**或**买小了内存无法同时办公+推理**。

判断内存是否够用的简化经验公式：

```text
建议统一内存 >= 操作系统与日常办公常驻(8~14GB) + 目标模型量化权重体积 + 上下文 KV Cache(2~8GB)
```

## 二、五档统一内存实测定位

### 1. 16GB：盘活手头旧机，先跑通场景
- **能稳定做什么**：运行 7B–9B（Q4_K_M 约 4.5–5.5GB）模型 + 本地 Embedding，完成断网长文档阅读、个人笔记整理与私有资料检索。
- **不适合做什么**：同时开几十个重度网页标签 + 视频剪辑 + 14B 以上大模型。
- **实测参考**：[手里 16G / 24G 的 MacBook 别急着换！实测它到底能不能跑本地 AI？](https://www.lizheng.info/it-ai/articles/macbook-16g-24g-local-ai-test-2026)

### 2. 24GB：轻量主力机的舒适底线
- **能稳定做什么**：日常办公与 8B–14B 模型并行不频繁触发 Swap 交换分区，适合个人知识库、会议纪要脱敏汇总、基础脚本编写。

### 3. 32GB：新购个人 Mac 兼顾本地 AI 的甜点起点
- **能稳定做什么**：稳定运行 14B–27B 级别模型与较大上下文窗口，中文理解与结构化提取能力明显跃升。

### 4. 64GB：重度专业个人与小团队桌面工作站
- **能稳定做什么**：从容承载 30B–35B MoE（如 Qwen4-35B 类架构）或高精度 27B–32B Dense 模型，支持较长上下文的合同核查、代码评审与批量文档离线处理。

### 5. 128GB：7×24 私有 AI 服务器与多任务并发
- **能稳定做什么**：同时挂起大模型推理 + 本地向量检索 + 语音/视觉本地流水线，支持局域网内 3–10 人小团队共享访问。
- **实测参考**：
  - [想买 Mac 跑私有 AI 的先清醒一下：算完这笔账，再决定买 32G、64G 还是 128G](https://www.lizheng.info/it-ai/articles/mac-private-ai-cost-and-memory-guide-2026)
  - [Qwen4-35B MoE vs Gemma4-31B Dense：128GB Apple Silicon 同机 6 维本地部署实测](https://www.lizheng.info/it-ai/articles/qwen4-vs-gemma4-local-deployment-benchmark-2026)

## 三、买机前的 4 个必查清单

1. **我是否真的有“数据不能上传云端”的刚需？**（若无保密要求，低频场景直接买云端订阅往往更划算。）
2. **我的高频文档总量与单次上下文长度是多少？**（决定 Embedding 与 KV Cache 占用。）
3. **我需要便携（MacBook Pro）还是 7×24 常驻静音服务（Mac mini / Mac Studio）？**
4. **SSD 容量是否留足 1TB+？**（多个量化模型权重 + 向量索引 + 备份很容易占掉 200–400GB。）

> 需要结合你当前设备、软件清单与预算做一次 1对1 精准测算，欢迎前往 [官网在线留言板（支持公开 / 私密）](https://www.lizheng.info/it-ai/consulting#message-board)、直接联系 Telegram [@recall_li](https://t.me/recall_li) 或查看 [L1 选型诊断说明](https://www.lizheng.info/it-ai/consulting#services)。
