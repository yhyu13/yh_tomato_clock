# Wayfinder Map: Python GUI 番茄钟与多 Agent 协同系统

**状态**: 规划与决策阶段 (In Progress)  
**标签**: `wayfinder:map`  

## Destination (最终交付目标)
一个跨平台原生 Python GUI 番茄钟桌面客户端，集成番茄工作法严谨状态机、专注数据分析、网络资源/API 深度接入，以及内建针对“与 WorkBuddy/Agent 对齐游戏创意”的自动化周期调度（每 10 分钟自动检查并记录满意 idea）。

## Notes
- **方法论与治理**: 遵循 `TEMPLATE-GOVERNANCE`（R1-R6 门禁）与 `pstack / yhstack` 严谨证据交付。
- **规划工具链**: 结合 `wayfinder`（决策地图）、`speckit`（契约化规格）以及 Matt Pocock TDD 红绿实现。
- **领域词汇**: 严格遵守项目根目录 [GLOSSARY.md](../../GLOSSARY.md)。

---

## Decisions So Far (决策清单)
- **DEC-001 (治理框架)**: 已采用 `TEMPLATE-GOVERNANCE` + `TEMPLATE` 双层治理模型搭建仓库，门禁测试 18 项全绿。
- **DEC-002 (分工边界)**: 0 阶段问题探索（Wayfinder）、0 到 1 规格与任务分解（Speckit）、1 阶段实现交付与证据链（yhstack / pstack）。

---

## Open Decision Tickets (待决前沿工单)
- **TICKET-01**: GUI 渲染框架与跨平台底层技术选型 (Tkinter / CustomTkinter vs PyQt/PySide vs Webview)
- **TICKET-02**: Agent 任务 1（对齐 Game Idea）的执行通道与通信机制 (WorkBuddy 本地接口 / 自动化定时器 / 轮询协议)
- **TICKET-03**: 网络深度研究能力的边界与表现形式 (番茄钟背景白噪音流 / 网络同步 / 番茄社区 API / 自动化抓取)
- **TICKET-04**: 本地数据存储与持久化方案 (SQLite / JSON 文件 / 多端同步)
