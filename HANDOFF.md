# 🤝 Agent Tomato Clock · 交接文档 (Handoff & Operations)

本文档旨在为接手本项目的工程师提供环境准备、运行排障、Git 发布及后续演进指南。

---

## 一、交付物清单

1. **可运行应用程序**:
   - `run.py`: 桌面端主入口。
   - `src/tomato_clock/`: 包含计时、四级看板、语音、分拣与 GUI 完整源码。
2. **文档资产**:
   - `README.md`: 仓库全局介绍与快速开始。
   - `USER_MANUAL.md`: 面向终端用户的详细操作指南。
   - `TECHNICAL_MANUAL.md`: 面向研发人员的架构与设计手册。
   - `WORKBENCH.md`: 研发进度跟踪看板（Done/Todo/Blocking）与 Prompt Pro 模板库。
   - `GLOSSARY.md`: 领域专业术语表。
   - `AGENTS.md`: 包含治理门禁与协作规范。
3. **验证套件**:
   - `tests/`: 包含 36 项自动化单元测试，支持 CI/CD 快速验证。

---

## 二、运行环境与依赖说明

- **Python 版本**: 3.10+ (已在 Python 3.13 验证通过)
- **操作系统**: macOS 优先 (音效播放原生支持 `afplay`)，Linux/Windows 支持界面并可拓展播放器适配。
- **依赖库**:
  - `edge-tts`: 负责高质量云端神经元语音合成。
  - `tkinter`: Python 标准库自带，无需额外编译。
- **安装依赖**:
  ```bash
  pip install edge-tts
  ```

---

## 三、快速启动与日常操作

```bash
# 1. 启动桌面应用
python3 run.py

# 2. 运行完整自动化测试集
python3 -m unittest discover -s tests -v

# 3. 运行文档与引用合法性巡检
python3 scripts/check-refs.py
```

---

## 四、后续演进建议 (Next Steps)

1. **麦克风语音直录**: 可引入轻量级 `sherpa-onnx` 或调用本地系统录音接口，实现点击麦克风直接出字。
2. **多端状态同步**: 可接入本地 SQLite 或导出 Markdown 每日总结至用户个人的知识库。
