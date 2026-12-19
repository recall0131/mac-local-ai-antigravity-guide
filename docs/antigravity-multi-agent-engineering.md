# Google Antigravity（AGY）+ 本地模型多代理工程化落地指南

> 作者：**李郑（Recall Li / RECALL.LI）** · 官网工程复盘：[https://www.lizheng.info/it-ai/articles/ai-agent-engineering-inverted-trust-pyramid-2026](https://www.lizheng.info/it-ai/articles/ai-agent-engineering-inverted-trust-pyramid-2026) · 顾问服务：[https://www.lizheng.info/it-ai/consulting](https://www.lizheng.info/it-ai/consulting)

## 一、为什么大多数 AI Agent 落地死在“Demo 之后”？

很多个人和团队用上 Google Antigravity（AGY）或其他多代理框架后，第一周非常兴奋，第二周开始崩溃，原因集中在四点：

1. **试图造一个“万能大代理”**：把规划、写码、发外部平台、查库全塞进一个超长对话，上下文膨胀后频频失忆跑偏；
2. **用口头提示词代替工程门禁**：靠“请务必仔细检查”祈祷 AI 不犯错，而不是用单测、Schema 校验和静态规则兜底；
3. **所有杂活都烧顶级模型 Token**：读日志、改格式、初筛文案全调用最贵模型，账单与额度瞬间见底；
4. **缺少人工审批与回滚护栏**：删文件、发公开内容、改生产配置没有显式确认闸门，一次幻觉就是生产事故。

## 二、实战验证的四大工程支柱

### 支柱 1：主控 + 专职子代理 + Skills 解耦
- **主控代理（Coordinator）**：只做需求对齐、任务拆解、安全闸门、独立验收与结案，不把海量原始日志和长文件塞进主上下文；
- **短寿专职子代理（Short-lived Subagents）**：按独立任务启动（如只读调研、代码改造、视觉验收），交付结构化产物后立即回收，防止上下文污染与僵尸进程；
- **技能模块（Skills）**：把反复验证通过的 SOP 沉淀为按需加载的 `SKILL.md` 与确定性脚本，经验跨会话永久复用。

### 支柱 2：三池算力分流（Compute Three-Pool Routing）
- **① 顶级推理池（Antigravity 旗舰模型）**：专注复杂系统设计、核心工程变更与最终把关；
- **② 性价比并发池**：承接多路只读资料采集、横向对比与异模初审；
- **③ 本地 0 成本池（Apple Silicon Mac 本地模型）**：承接敏感文档处理、隐私数据清洗、日志初筛与离线异模盲审，边际现金成本归零。

### 支柱 3：倒置信任金字塔（Inverted Trust Pyramid）
将质量保障重心倒置：
- **底层 80%+（确定性机器门禁）**：自动化单测、Red → Green → Revert 回退校验、静态 lint、结构化 Schema 验收清单、前置合规禁词检查；
- **中层 15%（独立异模盲审）**：用与主开发不同的模型（如本地 Qwen4 / 独立审查代理）做对抗式代码与安全审查；
- **顶层 5%（人工关键拍板）**：仅把方向决策、花钱、外发、删除与切生产留给人拍板。

### 支柱 4：可审计状态与可回滚交付
- 所有生产改造必须纳入私有 Git 仓库管理，变更前保留明确备份；
- 外部发布执行**单次提交锁 + 管理页独立刷新回读**，彻底杜绝重复发布与“假成功”。

## 三、一人公司 / 小团队落地检查表

- [ ] 选出 1 条最高频、规则最清晰、耗时最痛的业务流水线（不要贪多同时上 5 条）
- [ ] 先用白话写出人工 SOP，明确每一步的输入、输出与验收标准
- [ ] 标出哪些步骤用确定性脚本就能解决，绝不交给大模型
- [ ] 为高风险操作（外发、删库、改生产）加硬性人工确认门禁
- [ ] 用过去 2 周的真实历史样本跑通回归测试后再上线

> 如需帮团队在 Google Antigravity + 本地 Mac 上设计多代理工作流与确定性门禁，欢迎前往 [官网在线留言板（支持公开 / 私密）](https://www.lizheng.info/it-ai/consulting#message-board)、直接联系 Telegram [@recall_li](https://t.me/recall_li) 或查看 [L2+ 顾问服务详情](https://www.lizheng.info/it-ai/consulting#services)。
