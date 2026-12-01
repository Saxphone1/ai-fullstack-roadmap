# 03 - 8 周详细学习任务

建议每天 6–8 小时，每周 6 天学习、1 天复盘。每天至少 4 小时编码。8 周是计划周期，不是必须按时通过的硬期限。

每周报告复制 [progress/weekly/template.md](../progress/weekly/template.md)，并把实际代码路径、运行命令和测试证据写进去。

---

## 第 1 周：Python + FastAPI 基础

目标：能够独立开发基础后端 API。

- [ ] Python 模块、类型标注、函数、异常处理和文件操作
- [ ] 虚拟环境、uv / pyproject.toml 基础
- [ ] Pydantic、Pydantic Settings
- [ ] async / await、HTTPX
- [ ] FastAPI 路由、请求响应模型、依赖注入
- [ ] 使用 SQLModel 连接 PostgreSQL
- [ ] 密码哈希、JWT 基础和数据权限意识
- [ ] Pytest 基础、Ruff 基础

交付：至少一个可运行的小型 FastAPI 服务；核心接口具有测试。不要把 Python 语法笔记当作 API 交付。

## 第 2 周：React + FastAPI 全栈联调

- [ ] 阅读并运行 Full Stack FastAPI Template
- [ ] 理解 API 契约和前端类型
- [ ] 完成登录、路由保护和用户数据隔离
- [ ] 完成任务 CRUD、分页和筛选
- [ ] 使用 Alembic 管理数据库迁移
- [ ] 配置 Docker Compose
- [ ] 增加结构化日志和健康检查

交付：一个可登录、数据持久化、可由 Docker 启动的全栈任务管理应用。

## 第 3 周：LLM 应用与 AI UI

- [ ] 统一模型 API 调用封装
- [ ] 多轮对话和上下文管理
- [ ] Prompt 模板与版本记录
- [ ] Structured Outputs / JSON Schema
- [ ] Function Calling 流程
- [ ] SSE 流式输出、取消、重试和错误状态
- [ ] Token、延迟和费用记录
- [ ] 准备一组固定问题测试模型输出

交付：React AI 对话页面 + FastAPI 模型服务，支持流式响应、对话历史、结构化返回和错误处理。

## 第 4 周：RAG 知识库

- [ ] PDF、TXT、Markdown、HTML 文档解析
- [ ] 文本清洗、Chunk、Metadata
- [ ] Embedding
- [ ] PostgreSQL + pgvector
- [ ] Top K 检索与相似度分析
- [ ] 引用来源和无答案处理
- [ ] 文档更新、删除和权限隔离
- [ ] 构建固定问题集，评估 Recall@K 和引用准确性

交付：可上传文档、检索、回答并返回来源的知识库。记录至少一轮评测结果和已知局限。

## 第 5 周：Tool Calling + Agent 基础

- [ ] 设计 Tool Registry 和工具 Schema
- [ ] 手写基础 Agent Loop
- [ ] 实现 Git 只读查询工具
- [ ] 实现开发记录整理工具
- [ ] 实现日志摘要工具
- [ ] 参数校验、权限白名单和执行结果验证
- [ ] 最大执行步数、超时和重复调用控制

交付：能调用只读工具完成 Git 提交摘要和日报草稿生成的 Agent。

## 第 6 周：LangGraph 工作流

- [ ] State、Node、Edge
- [ ] 条件路由和工具节点
- [ ] Checkpoint 和持久化恢复
- [ ] Human-in-the-loop 审批
- [ ] Retry、超时和失败分支
- [ ] 幂等性和执行轨迹
- [ ] 前端实时显示步骤、状态和审批结果

交付：日报生成工作流，能够恢复执行、等待人工审批，并记录每一步结果。

## 第 7 周：测试、安全、可观测性与部署

- [ ] Pytest 单元测试和 API 集成测试
- [ ] 前端关键交互测试
- [ ] Playwright E2E
- [ ] Ruff 和 TypeScript 检查
- [ ] GitHub Actions CI
- [ ] Docker Compose 完整启动
- [ ] 日志、错误追踪、健康检查
- [ ] 密钥保护、数据权限、上传限制和 API 限流
- [ ] LLM/Agent 调用耗时、Token、成本和失败率统计

交付：可重复部署、具有核心自动化测试和基本可观测性的项目。CI 应基于真实项目目录配置，不能留一个必然失败的占位工作流。

## 第 8 周：作品集与求职准备

- [ ] 完善项目 README 和架构图
- [ ] 完善数据库设计和 API 文档
- [ ] 准备演示数据和演示流程
- [ ] 整理测试与评测结果
- [ ] 记录技术难点、取舍和已知限制
- [ ] 模拟 React、Python、LLM、RAG、Agent 面试
- [ ] 仅将真实完成的功能写入简历

交付：可以由他人按 README 运行的项目、完整文档、测试记录和面试讲解材料。

---

## 求职并行计划

- 第 1–2 周：继续投递 React 高级前端、AI 产品前端
- 第 3–4 周：增加 AI 应用全栈岗位
- 第 5–6 周：在 Agent 功能具备真实证据后增加 Agent 岗位
- 第 7–8 周：持续投递、面试和迭代作品集

项目没有真实完成的功能，不写成已交付经历。
