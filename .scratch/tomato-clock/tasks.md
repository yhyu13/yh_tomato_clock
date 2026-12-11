# Tracer Bullet Tickets (垂直切片任务工单)

依据 Matt Pocock TDD 与 小锲工程标准，所有工单必须贯穿各层，一次一个切片：失败测试 → 最小实现 → 闭环验证。

---

### [Ticket-01] 计时与10分钟节拍器引擎 (Timer & Polling Engine)
- **阻塞关系**: 无 (首要基础切片)
- **验收标准**:
  - [ ] 测试用例涵盖：倒计时状态推进（Focus 25m, ShortBreak 5m, LongBreak 15m）。
  - [ ] 精确发射每 10 分钟一次的 `ON_INTERVAL_CHECK` 检查锚点事件（捕获“每隔10分钟去workbuddy check一次”的时序节拍）。
  - [ ] 具备事件监听机制，GUI 和简报引擎可无缝订阅。

---

### [Ticket-02] 四级任务看板与阻塞点管理 (Horizon Quad-Board & Blockers)
- **阻塞关系**: Ticket-01
- **验收标准**:
  - [ ] 支持日(Tasklist)、周(Phase)、月(Milestone)、阻塞点(Blocker)四级增删改查。
  - [ ] 状态机流转：`PENDING` -> `IN_PROGRESS` -> `WAITING_AGENT` -> `DONE`。
  - [ ] 本地 JSON 幂等持久化与加载，保证数据不丢失。

---

### [Ticket-03] Edge-TTS 语音播报门面与系统发声 (Voice Alert Facade)
- **阻塞关系**: 无 (可并行)
- **验收标准**:
  - [ ] 封装 `edge-tts` 调用，生成高质量自然普通话音频并缓存。
  - [ ] 调用本地 `/usr/bin/afplay` 实现非阻塞异步播放。
  - [ ] 单测验证在无网络或播放失败时的异常防护与静音降级。

---

### [Ticket-04] Agent 周期节律简报生成器 (Hourly / Morning / Noon / Evening Briefings)
- **阻塞关系**: Ticket-02, Ticket-03
- **验收标准**:
  - [ ] 实现针对四级看板数据的四大时段简报合成算法（每小时小结、上午结项、午后复工、晚报盘点）。
  - [ ] 产出双格式：卡片 Markdown 摘要文本 + 适合 Edge-TTS 诵读的口播文稿（30-40秒）。
  - [ ] 提供自动调度时钟（定时检测并触发相应简报与播报）。

---

### [Ticket-05] 随口倾诉自然语言输入分拣器 (Intake Text/Voice Parser)
- **阻塞关系**: Ticket-02
- **验收标准**:
  - [ ] 支持对用户口语化文本（“跟agent对齐game idea，每10分钟看一次，不满意的继续，满意的记下”）的解析。
  - [ ] 成功提取出“10分钟检查节拍”、设置对应今日专注任务，并向阻塞点池挂入“等Agent脑暴”。

---

### [Ticket-06] 经典番茄钟 + 四级折叠看板 GUI 界面集成 (Desktop GUI App)
- **阻塞关系**: Ticket-01, Ticket-02, Ticket-03, Ticket-04, Ticket-05
- **验收标准**:
  - [ ] 主界面呈现传统经典圆盘番茄钟形态（极简倒计时、开始/重置、10分钟检查节拍刻度）。
  - [ ] 右侧伸展抽屉展示四级看板与阻塞卡片，支持一键收起为小巧浮动番茄窗。
  - [ ] 底部常驻语音/文本倾诉输入 Dock，回车即分拣。
  - [ ] 界面具备“立即播报简报”与“手动触发检查”快捷交互。
