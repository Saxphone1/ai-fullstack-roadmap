# AI 应用全栈工程师学习路线

> 目标：基于已有 React + TypeScript 经验，转型为 AI 应用全栈工程师（偏前端）。

## 学习目标

补齐 Python 后端、LLM 应用、RAG、Agent、工程化与部署能力。最终通过 DevMate 项目证明能够独立交付一个完整 AI 应用。

## 技术路线

| 阶段 | 周次 | 主题 |
|---|---:|---|
| 后端基础 | 1–2 | Python、FastAPI、数据库、前后端联调 |
| LLM 应用 | 3 | 模型 API、结构化输出、流式交互 |
| RAG | 4 | 文档处理、向量检索、检索评测 |
| Agent | 5–6 | Tool Calling、LangGraph、状态和人工审批 |
| 工程化 | 7 | 测试、安全、可观测性、部署 |
| 项目与求职 | 8 | DevMate 完善、项目复盘、面试 |

## 文档导航

- [技术路线与选型](docs/01-learning-roadmap.md)
- [GitHub 学习资源](docs/02-github-resources.md)
- [8 周详细学习任务](docs/03-weekly-learning-plan.md)
- [DevMate MVP 设计](docs/04-devmate-project.md)
- [阶段验收标准](docs/05-acceptance-checklist.md)
- [每日学习记录模板](docs/06-daily-learning-log.md)
- [工程化、安全与评测清单](docs/07-engineering-checklist.md)

## 学习进度

| 周次 | 主题 | 当前状态 |
|---|---|---|
| Week 01 | Python + FastAPI | 🟡 进行中；[交付报告](progress/weekly/week-01.md) |
| Week 02 | React + FastAPI 全栈 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 03 | LLM 应用开发 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 04 | RAG 知识库 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 05 | Tool Calling + Agent | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 06 | LangGraph 工作流 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 07 | 工程化与部署 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |
| Week 08 | 项目完善与面试 | ⬜ 未开始；从[周报模板](progress/weekly/template.md)创建 |

进度目录和报告规范见 [progress/README.md](progress/README.md)。AI 评审上下文见 [AI_CONTEXT.md](AI_CONTEXT.md)。

## 核心项目

**DevMate：AI 开发者助手。** MVP 先完成单用户开发日报闭环：手动记录 + Git 提交 → LLM 生成带来源依据的日报草稿 → 人工审核 → 保存和查询。任务拆解、日志分析、RAG 和复杂 Agent 工作流放到后续迭代。

详见 [DevMate 项目设计](docs/04-devmate-project.md)。

## 学习原则

1. 每天至少 4 小时编码实践；根据实际进度调整 8 周节奏。
2. 先理解基础调用链路，再引入框架。
3. 每项成果必须对应真实代码、运行步骤或测试证据。
4. 区分计划、进行中、部分完成和已验收，不把学习笔记等同于功能交付。
5. 不提交密钥、个人数据或未获授权的资料。

## 状态定义

- ⬜ 未开始
- 🟡 进行中
- 🟠 部分完成
- ✅ 已验收（有代码、测试或运行证据，并通过评审）

> 当前状态以 progress/weekly 中的报告和对应代码为准。README 中的状态需要在每次周报验收后同步更新。
