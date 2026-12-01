# 02 - GitHub 学习资源

按照学习顺序整理，避免同时打开太多项目。

## 一、Python 和 FastAPI

### 1. FastAPI

GitHub：https://github.com/fastapi/fastapi

中文教程：https://github.com/fastapi/fastapi/tree/master/docs/zh/docs/tutorial

重点：

- 路由
- 请求参数和请求体
- Pydantic
- 依赖注入
- 异步接口
- 数据库
- 安全认证
- 测试

使用方式：先看官方教程，再独立实现任务管理 API。

### 2. Full Stack FastAPI Template

GitHub：https://github.com/fastapi/full-stack-fastapi-template

重点：

- React + TypeScript
- FastAPI
- PostgreSQL
- SQLModel
- Docker
- JWT
- Pytest
- Playwright

使用方式：第二周克隆运行，研究完整全栈工程结构。

## 二、LLM 应用开发

### 3. OpenAI Structured Outputs Samples

GitHub：https://github.com/openai/openai-structured-outputs-samples

重点：

- Structured Outputs
- JSON Schema
- 模型结构化返回
- 工具调用
- AI 应用示例

### 4. Vercel AI SDK

GitHub：https://github.com/vercel/ai

重点：

- React AI UI
- 流式输出
- 对话状态
- Tool Calling
- AI 交互体验

注意：当前主项目采用 FastAPI 作为后端，不要同时引入第二套后端架构。

### 5. OpenAI Cookbook

GitHub：https://github.com/openai/openai-cookbook

重点：

- API 使用
- Prompt
- Tool Calling
- AI 应用案例
- 模型输出处理

## 三、RAG

### 6. RAG From Scratch

GitHub：https://github.com/langchain-ai/rag-from-scratch

重点：

- RAG 基础原理
- 文档索引
- 向量检索
- 检索与生成
- RAG 优化

学习方式：按照 Notebook 顺序学习，每个概念自己实现一次。

### 7. pgvector

GitHub：https://github.com/pgvector/pgvector

重点：

- 向量数据类型
- 相似度计算
- 余弦距离
- HNSW 索引
- 向量查询

学习方式：配合 PostgreSQL 实际运行查询，不只看介绍。

## 四、Agent

### 8. LangGraph 101

GitHub：https://github.com/langchain-ai/langgraph-101

重点：

- State
- Nodes
- Edges
- 工具调用
- 工作流
- Checkpoint
- Human-in-the-loop
- 流式输出

学习方式：先实现一个简单 Agent，再用 LangGraph 重构。

### 9. Dify

GitHub：https://github.com/langgenius/dify

重点：

- AI 应用架构
- RAG
- Workflow
- 模型管理
- Agent
- 可观测性

学习方式：作为架构研究资料，不要求从零复刻 Dify。

## 五、推荐阅读顺序

| 阶段 | 仓库 | 使用时机 |
|---|---|---|
| Python | FastAPI | 第 1 周 |
| 全栈 | Full Stack FastAPI Template | 第 2 周 |
| LLM | Structured Outputs Samples | 第 3 周 |
| 前端 AI | Vercel AI SDK | 第 3 周 |
| RAG | RAG From Scratch | 第 4 周 |
| 向量数据库 | pgvector | 第 4 周 |
| Agent | LangGraph 101 | 第 6 周 |
| 架构研究 | Dify | 第 7–8 周 |
| 补充案例 | OpenAI Cookbook | 全阶段 |

**学习原则：** 克隆、运行、理解、修改、复现。不要只收藏仓库，也不要把阅读源码当成完成任务。