# 04 - DevMate 项目设计

## 一、项目定位

**DevMate：AI 开发者助手**

目标用户：个人开发者或研发团队。

目标：将日常开发记录、Git 提交、错误日志和知识库整合，通过 LLM 与 Agent 自动完成信息整理和辅助任务。

## 二、V1 功能范围

| 功能 | 说明 | 技术能力 |
|---|---|---|
| 日报 / 周报 | 基于手动记录及 Git 提交生成 | LLM |
| 任务拆解 | 将自然语言需求转换成任务 | Structured Outputs |
| Git 分析 | 读取提交记录、分析改动 | Tool Calling |
| 错误日志分析 | 提取错误并分析原因 | LLM |
| 个人知识库 | 导入文档并进行问答 | RAG |
| Agent | 组合工具完成任务 | LangGraph |

数据来源：

- 手动记录
- Git 仓库
- HTML 文件中的文本
- 后续可接入其他开发工具

## 三、技术架构

### 前端

React + TypeScript + Vite

负责：

- 登录与用户管理
- 任务管理
- AI 对话
- 日报周报
- 知识库管理
- Agent 执行过程
- 审批和执行结果

### 后端

Python + FastAPI

负责：

- REST API
- 用户认证
- 业务逻辑
- LLM 调用
- Agent 编排
- RAG 服务
- 工具注册和执行

### 数据层

- PostgreSQL：用户、任务、对话、文档、执行记录
- pgvector：知识库向量
- Redis：后续用于缓存和任务辅助状态管理

### AI 层

- 模型 API
- Prompt 模板
- Structured Outputs
- Function Calling
- LangGraph
- RAG

## 四、建议项目目录

```text
devmate/
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       ├── features/
│       ├── hooks/
│       ├── services/
│       └── stores/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── agents/
│   │   ├── tools/
│   │   ├── rag/
│   │   └── core/
│   └── tests/
│
├── docs/
│   ├── architecture.md
│   ├── database.md
│   └── api.md
│
├── docker-compose.yml
└── README.md
```

## 五、开发顺序

### 阶段 1：基础业务系统

完成用户认证、任务管理、数据持久化。

### 阶段 2：LLM 能力接入

完成 AI 对话、日报生成、任务拆解、结构化输出。

### 阶段 3：工具调用

接入 Git 分析、日志分析和任务创建工具。

### 阶段 4：RAG 知识库

实现文档解析、Embedding、向量检索和知识问答。

### 阶段 5：Agent 工作流

完成任务规划、工具调用、人工审批、状态持久化及异常恢复。

### 阶段 6：部署与优化

完成 Docker、测试、日志、项目文档。

## 六、Agent 示例工作流

用户：

“分析今天的 Git 提交，帮我生成日报，并规划明天的工作。”

执行过程：

1. 接收任务
2. 拆解任务
3. 调用 Git 工具
4. 分析提交
5. 汇总工作内容
6. 生成日报草稿
7. 等待人工确认
8. 保存日报
9. 生成明日计划

注意：

模型提出工具调用，不代表工具执行成功。实际执行必须经过服务端权限校验、参数校验和结果检查。

## 七、项目验收目标

- 完整的前后端工程
- 用户数据持久化
- AI 流式对话
- Git 工具调用
- 日报生成
- RAG 知识库
- Agent 工作流
- 状态持久化
- 人工审批
- Docker 部署

采用模块化单体架构，先保证交付完整性，不急于微服务拆分。