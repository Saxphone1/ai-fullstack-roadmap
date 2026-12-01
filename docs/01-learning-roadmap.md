# 01 - AI 应用全栈技术路线

## 一、学习定位

目标岗位：AI 应用全栈工程师（React / TypeScript + Python）。

不重新学习已经熟练掌握的 React 基础，重点补齐后端和 AI 应用开发能力。

## 二、技术学习顺序

### 1. Python 工程化

学习内容：

- Python 模块化和包管理
- 类型标注、类、装饰器
- Pydantic
- async / await
- 异常处理
- HTTPX
- 虚拟环境与依赖管理

目标：能够编写结构清晰、可维护的 Python 后端代码。

### 2. FastAPI 后端

学习内容：

- 路由与请求响应
- Pydantic 数据校验
- 依赖注入
- SQLAlchemy / SQLModel
- PostgreSQL
- JWT 认证与权限管理
- 文件上传
- SSE
- Pytest

目标：能够独立开发具有认证、数据库和异常处理的后端 API。

### 3. React 全栈联调

学习内容：

- React + TypeScript 工程结构
- 前后端 API 契约
- 统一请求封装
- 登录状态管理
- 接口错误处理
- 数据缓存
- 流式响应渲染

目标：完整交付一个前后端分离应用。

### 4. LLM 应用开发

学习内容：

- 模型 API 接入
- Prompt Engineering
- 多轮对话
- Structured Outputs
- Function Calling
- SSE 流式输出
- Token 和上下文管理
- 超时、重试和降级

目标：能够将大模型能力集成到真实业务系统中。

### 5. RAG 知识库

学习内容：

- 文档解析
- 文本清洗
- Chunk 切分
- Embedding
- 向量检索
- PostgreSQL + pgvector
- 混合检索
- Rerank
- 引用来源

目标：独立实现一个能够基于私有文档回答问题的知识库。

### 6. Agent 开发

学习内容：

- Agent Loop
- Tool Calling
- Tool Registry
- State 管理
- 工作流编排
- LangGraph
- Checkpoint
- Human-in-the-loop
- Retry 和异常恢复

目标：实现能够规划任务、调用工具、保存状态和处理异常的 Agent。

### 7. 工程化与部署

学习内容：

- Docker
- Docker Compose
- Pytest
- Playwright
- GitHub Actions
- 日志与错误追踪
- 环境变量管理
- API 限流
- AI 调用成本统计

目标：让项目具备可运行、可测试、可部署和可维护的能力。

## 三、推荐技术组合

第一版项目统一采用：

| 类型 | 选型 |
|---|---|
| 前端 | React + TypeScript + Vite |
| 后端 | Python + FastAPI |
| ORM | SQLAlchemy / SQLModel |
| 数据库 | PostgreSQL |
| 向量检索 | pgvector |
| 缓存 | Redis |
| AI | 模型 API |
| Agent | LangGraph |
| 容器 | Docker Compose |
| 测试 | Pytest + Playwright |

## 四、暂时不学习的内容

以下内容暂时不作为前 8 周重点：

- PyTorch 和模型训练
- LoRA / Fine-tuning
- Kubernetes
- Kafka
- GraphRAG
- 多 Agent 复杂协作
- 多种向量数据库
- 同时学习多套 Python Web 框架

先把一套技术栈掌握到能够独立交付项目的程度。