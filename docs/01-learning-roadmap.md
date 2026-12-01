# 01 - AI 应用全栈技术路线

## 一、学习定位

目标岗位：AI 应用全栈工程师（React / TypeScript + Python）。

已有优势是企业级 React、TypeScript、复杂业务、组件架构和性能优化。学习重点不是重复前端基础，而是补齐 Python 后端、LLM 应用和 AI 工程化能力。

## 二、技术学习顺序

### 1. Python 工程化
- Python 模块、包、类型标注、类、异常处理
- 虚拟环境与依赖管理（优先了解 uv）
- Pydantic 与 Pydantic Settings
- async / await、HTTPX
- 文件处理、日志记录
- Ruff 代码检查与格式化

目标：能够编写结构清晰、可维护、可检查的 Python 代码。

### 2. FastAPI 与数据库
- FastAPI 路由、请求响应模型、依赖注入
- SQLModel（第一版统一 ORM，不同时维护两种 ORM）
- PostgreSQL、事务、索引和分页
- Alembic 数据库迁移
- 密码哈希、JWT、权限校验
- 文件上传校验、异常处理
- Pytest、测试数据库和依赖覆盖

目标：能够独立开发具有认证、数据持久化、迁移和测试的后端 API。

### 3. React 全栈联调与 AI UI
- React + TypeScript 工程结构
- API 契约、统一请求封装和类型生成
- 登录状态、权限、数据缓存和错误处理
- SSE 流式响应、取消生成、重试
- 消息状态、工具调用状态和长任务进度
- Markdown 流式渲染、人工审批界面

目标：能构建稳定、可理解执行过程的 AI 产品交互，而不仅是普通聊天页面。

### 4. LLM 应用开发
- 模型 API 接入与统一服务封装
- Prompt 模板和版本管理
- 多轮对话、上下文窗口与 Token 管理
- Structured Outputs / JSON Schema
- Function Calling / Tool Calling
- 超时、重试、限流和降级
- 输入输出日志、Token 与费用统计
- 固定测试集和模型输出评测

目标：能开发可追踪、可测试、可控制成本的 AI 功能。

### 5. RAG 知识库
- PDF、TXT、Markdown、HTML 文档解析
- 文本清洗、Chunk、Metadata
- Embedding 与向量检索
- PostgreSQL + pgvector
- Top K、相似度阈值、混合检索和 Rerank
- 引用来源、文档更新和删除
- 用户/知识库权限隔离
- Recall@K、引用准确性和答案依据评测

目标：实现能够基于私有文档回答问题、返回来源并评估检索质量的知识库。

### 6. Agent 开发
- Agent Loop、Tool Registry 和工具 Schema
- 参数校验、权限白名单和工具执行边界
- 最大执行步数、超时预算和幂等性
- State、工作流编排和 LangGraph
- Checkpoint 与持久化恢复
- Human-in-the-loop
- 执行轨迹、失败重试和结果校验
- 工具调用安全与审计记录

目标：实现可控、可恢复、执行过程可追踪的 Agent 工作流。

### 7. 工程化与部署
- Docker、Docker Compose
- Pytest、前端组件测试和 Playwright E2E
- Ruff、TypeScript 检查和 GitHub Actions
- 结构化日志、错误追踪和健康检查
- 环境变量与密钥管理
- API 限流、权限隔离和文件安全
- LLM/RAG/Agent 评测与成本统计

目标：项目可运行、可测试、可部署、可观察和可维护。

## 三、第一版技术组合

| 类型 | 选型 |
|---|---|
| 前端 | React + TypeScript + Vite |
| AI 前端交互 | 先实现原生 SSE 消费；再研究 Vercel AI SDK 协议适配 |
| 后端 | Python + FastAPI |
| 数据校验 | Pydantic |
| ORM | SQLModel |
| 数据库 | PostgreSQL |
| 向量检索 | pgvector |
| 缓存 | Redis（MVP 暂不强制引入） |
| Agent | 先手写 Tool Calling 基础循环，再用 LangGraph |
| 测试 | Pytest + Playwright |
| 工程化 | uv、Ruff、Docker Compose、GitHub Actions |

## 四、暂时不学习

前 8 周暂不把以下内容作为主线：
- PyTorch、模型训练、LoRA / Fine-tuning
- Kubernetes、Kafka
- GraphRAG
- 多 Agent 复杂协作
- 多种向量数据库的横向学习
- 同时学习多套 Python Web 框架

先把一套技术栈掌握到能够独立交付项目的程度。Redis、MCP 等根据项目真实需要再加入。
