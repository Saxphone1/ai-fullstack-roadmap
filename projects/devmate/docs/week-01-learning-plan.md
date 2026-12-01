# DevMate · Week 01 学习与交付计划

> **主题：Python + FastAPI 基础**
>
> 本文档是 DevMate 项目的 Week 01 执行计划。学习练习、正式项目代码和验收证据按项目归档；本文件描述计划，不代表其中任何功能已经实现或通过验收。
>
> - 仓库：`Saxphone1/ai-fullstack-roadmap`
> - 项目目录：`projects/devmate/`
> - 本周正式代码：`projects/devmate/backend/`
> - 本周验收证据：`projects/devmate/evidence/week-01/`
> - 基础语法练习仍保留在：`progress/labs/week-01/python_code/`

## 1. 本周目标

**目标：能够独立开发基础后端 API。**

本周围绕 DevMate 的“开发工作记录”场景，完成一个可启动、可连接 PostgreSQL、具备基础认证和数据权限、核心接口有自动化测试的 FastAPI 后端。

本周覆盖以下全部学习项：

- [ ] Python 模块、类型标注、函数、异常处理和文件操作
- [ ] 虚拟环境、uv / pyproject.toml 基础
- [ ] Pydantic、Pydantic Settings
- [ ] async / await、HTTPX
- [ ] FastAPI 路由、请求响应模型、依赖注入
- [ ] 使用 SQLModel 连接 PostgreSQL
- [ ] 密码哈希、JWT 基础和数据权限意识
- [ ] Pytest 基础、Ruff 基础

### 1.1 最终交付物

**DevMate Work Records API**：一个提供用户认证和个人工作记录管理能力的小型后端服务。

交付必须同时满足：

1. 可按 README 中的步骤创建环境、安装依赖并启动 FastAPI。
2. 可通过 Swagger UI（`/docs`）查看和调用接口。
3. 能连接真实 PostgreSQL 数据库并完成数据写入、查询和更新。
4. 用户密码使用安全哈希保存，不保存明文密码。
5. 登录后签发 JWT，受保护接口能够识别当前用户。
6. 工作记录的读写均受当前用户约束，不能通过修改请求参数访问其他用户的数据。
7. 核心 API 有 Pytest 自动化测试，异步 HTTP 客户端有独立测试。
8. Ruff 检查通过；运行命令、测试输出和 PostgreSQL 验证过程有真实记录。

### 1.2 本周 API 范围

| 接口 | 方法 | 用途 | 认证 |
|---|---|---|---|
| `/health` | GET | 健康检查 | 否 |
| `/api/v1/auth/register` | POST | 用户注册 | 否 |
| `/api/v1/auth/login` | POST | 登录并获取 JWT | 否 |
| `/api/v1/users/me` | GET | 获取当前用户信息 | 是 |
| `/api/v1/work-records` | POST | 创建工作记录 | 是 |
| `/api/v1/work-records` | GET | 查询当前用户的记录列表 | 是 |
| `/api/v1/work-records/{id}` | GET | 查询一条工作记录 | 是 |
| `/api/v1/work-records/{id}` | PATCH | 修改一条工作记录 | 是 |
| `/api/v1/work-records/{id}` | DELETE | 删除一条工作记录 | 是 |

工作记录至少包含标题、内容、记录日期、创建时间和更新时间。记录必须关联 `user_id`。

### 1.3 权限与安全约束

- 注册和登录请求使用 Pydantic Schema 校验。
- 数据库中只保存密码哈希；优先使用 Argon2。
- JWT Secret 从环境变量读取，不写入代码或 Git。
- JWT 至少包含用户标识和过期时间；受保护接口通过统一依赖解析当前用户。
- 创建记录时，`user_id` 从当前登录用户取得，不接受客户端自行指定。
- 查询、修改和删除都必须同时按记录 ID 与当前用户 ID 过滤。
- 跨用户访问返回 404，避免通过资源 ID 探测其他用户记录。
- 不将真实密码、Token、数据库连接凭据写入提交、日志或测试输出。

## 2. 每日学习安排

建议每天投入 **6–8 小时**，其中至少 4 小时用于实际编码。每天结束前运行当天测试、检查 Git diff，并提交可验证的阶段成果。若某天未达到验收条件，应先补齐再推进，不以日历日期代替完成状态。

### Day 1 · Python 工程基础与环境

**学习内容**

- 模块、包、导入路径、函数、作用域。
- 类型标注：基础类型、集合类型、联合类型、可选值和返回值标注。
- 异常处理：`try / except / else / finally`、主动抛出异常。
- 文件操作：`pathlib`、`shutil`、路径校验。
- 虚拟环境、uv、pyproject.toml、依赖安装和锁定。

**编码任务**

1. 检查本地 Python、Git 和仓库状态。
2. 运行已有的文件备份练习及 Pytest，补充必要的边界测试。
3. 在 `projects/devmate/backend/` 初始化独立 Python 项目。
4. 使用 uv 创建和管理虚拟环境、依赖及锁文件。
5. 建立 FastAPI 项目的基础目录和入口占位文件。

**当天交付**

- [ ] 已有文件处理练习的测试结果。
- [ ] `backend/pyproject.toml` 和 `backend/uv.lock`。
- [ ] 项目目录骨架。
- [ ] 可说明模块导入、类型标注和异常处理的使用场景。

**验收命令**

```bash
cd projects/devmate/backend
uv sync
uv run python --version
uv run pytest --version
uv run ruff --version
```

### Day 2 · Pydantic 与配置管理

**学习内容**

- Pydantic `BaseModel`、字段类型与校验。
- `Field` 约束、默认值、必填项和错误信息。
- 请求模型、响应模型与数据库模型的职责区别。
- Pydantic Settings、环境变量和 `.env`。
- 配置默认值、敏感配置和启动时校验。

**编码任务**

1. 定义用户注册、登录请求 Schema。
2. 定义工作记录的创建、更新和响应 Schema。
3. 为标题、内容、邮箱、密码等字段增加合理约束。
4. 实现应用 Settings，读取数据库 URL、JWT Secret、算法和过期时间。
5. 提供不含真实凭据的 `.env.example`。
6. 编写正常输入、缺失字段、非法格式和边界值测试。

**当天交付**

- [ ] `app/schemas/` 下的请求和响应模型。
- [ ] `app/core/config.py`。
- [ ] `backend/.env.example`。
- [ ] Pydantic 校验测试。

**验收标准**

能解释为什么请求 Schema 不直接等同于数据库 Table Model；能说明环境变量如何覆盖默认配置；无效输入会在进入业务逻辑前被拒绝。

### Day 3 · async / await 与 HTTPX

**学习内容**

- 同步函数、协程、`async def` 和 `await`。
- 事件循环与 I/O 等待的基本机制。
- 异步 HTTP 请求与连接生命周期。
- HTTPX `AsyncClient`、超时、状态码和异常处理。
- 外部服务不可用时的错误处理方式。

**编码任务**

1. 编写独立的异步 HTTP 客户端封装。
2. 设置连接和整体请求超时。
3. 处理连接异常、超时和非成功 HTTP 状态码。
4. 使用 HTTPX MockTransport 或等效 mock 方式测试，不依赖真实第三方 API。
5. 明确本周数据库访问采用的同步/异步方式，避免在 `async def` 中直接执行阻塞式数据库操作。

**当天交付**

- [ ] `app/integrations/http_client.py` 或等效客户端模块。
- [ ] HTTPX 异步请求测试。
- [ ] 一份同步与异步 I/O 的简短说明。

**验收标准**

能写出并运行一个异步 HTTP 请求；能处理超时和网络错误；测试不需要真实 API Key 或外部服务在线。

### Day 4 · FastAPI 路由、Schema 与依赖注入

**学习内容**

- FastAPI 应用实例、APIRouter 和路由组织。
- Path、Query、Body 参数。
- 请求模型、响应模型和状态码。
- `Depends` 依赖注入。
- HTTPException 与统一错误响应。
- Swagger UI / OpenAPI 文档。

**编码任务**

1. 创建 `app/main.py` 和应用工厂或应用入口。
2. 创建健康检查接口。
3. 建立 auth、users、work-records 路由模块。
4. 将路由注册到主应用。
5. 实现基础依赖定义，预留数据库 Session 和当前用户依赖。
6. 使用 FastAPI TestClient 或 HTTPX ASGITransport 编写接口测试。

**当天交付**

- [ ] 可以启动的 FastAPI 服务。
- [ ] 路由和请求/响应 Schema。
- [ ] `/health` 接口测试。
- [ ] Swagger UI 可访问。

**验收标准**

服务启动无错误；`/docs` 可查看接口；能说明路由拆分、响应模型和 Depends 的作用。

### Day 5 · SQLModel 与 PostgreSQL

**学习内容**

- SQLModel Table Model、字段和主键。
- Engine、Session、事务与数据库连接。
- PostgreSQL 连接配置。
- SQLModel 查询、插入、更新和删除。
- 数据模型关系与用户归属字段。

**编码任务**

1. 准备本地 PostgreSQL 数据库和独立开发库。
2. 配置数据库连接 URL，凭据只从环境变量读取。
3. 创建 User、WorkRecord 两个 Table Model。
4. 实现数据库 Engine 和 Session 依赖。
5. 实现工作记录 CRUD。
6. 在查询条件中加入用户归属约束所需的查询结构。
7. 实际执行插入、查询、更新和删除，检查 PostgreSQL 中的数据。

**当天交付**

- [ ] `app/models/user.py`。
- [ ] `app/models/work_record.py`。
- [ ] `app/db/session.py`。
- [ ] 工作记录 CRUD API。
- [ ] `evidence/week-01/database-verification.md` 的真实验证记录。

**验收标准**

服务能连接 PostgreSQL；工作记录能够持久化；重启服务后数据仍存在。记录使用的数据库类型、验证命令和结果，不在文档中填写密码。

### Day 6 · 密码哈希、JWT 与数据权限

**学习内容**

- 密码哈希与验证，理解哈希不可逆和盐值概念。
- Argon2 密码哈希的使用。
- JWT 的 Header、Payload、Signature、过期时间。
- Bearer Token 认证流程。
- FastAPI 当前用户依赖。
- IDOR / 越权访问及服务端数据范围校验。

**编码任务**

1. 实现密码哈希和密码验证模块。
2. 实现用户注册和登录 API。
3. 登录成功后签发 JWT。
4. 实现解析 Token、验证签名和过期时间的逻辑。
5. 实现 `get_current_user` 依赖。
6. 保护用户信息和工作记录接口。
7. 工作记录的创建、列表、详情、更新和删除都使用当前用户 ID 约束。
8. 测试错误密码、重复注册、缺失 Token、无效 Token、过期 Token 和跨用户访问。

**当天交付**

- [ ] `app/core/security.py`。
- [ ] 注册、登录与当前用户 API。
- [ ] 受认证保护的工作记录 API。
- [ ] 认证和数据权限测试。

**验收标准**

数据库中不存在明文密码；无效或过期 Token 无法访问受保护接口；用户 A 无法读取、修改或删除用户 B 的记录。

### Day 7 · 整合、测试与最终验收

**整合任务**

1. 从项目目录按 README 步骤重新安装依赖。
2. 配置 PostgreSQL 并启动服务。
3. 通过 Swagger 完成注册、登录、记录 CRUD 流程。
4. 运行全部 Pytest。
5. 运行 Ruff 检查和格式检查。
6. 检查配置、异常处理、认证和数据权限。
7. 修复问题并重新执行失败的测试。
8. 整理 API 使用说明、数据库验证记录和本周验收清单。
9. 更新本周真实进度，不把计划中的功能标记为完成。

**当天交付**

- [ ] 可复现启动的 FastAPI 服务。
- [ ] 核心 API 自动化测试。
- [ ] PostgreSQL 实际连接和数据持久化证据。
- [ ] Ruff 检查结果。
- [ ] 项目 README / 运行说明。
- [ ] Week 01 验收清单和复盘记录。

## 3. 项目目录与交付归档

本周正式交付全部放入 DevMate 项目，不再使用 `progress/labs/week-01/output/` 作为最终项目产物目录。

计划中的项目结构如下；实际创建时按任务逐步增加文件，不要求第一天一次性生成所有文件：

```text
projects/devmate/
├── docs/
│   └── week-01-learning-plan.md
├── backend/
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── .env.example
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── deps.py
│   │   │   └── routes/
│   │   │       ├── health.py
│   │   │       ├── auth.py
│   │   │       ├── users.py
│   │   │       └── work_records.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   ├── db/
│   │   │   └── session.py
│   │   ├── integrations/
│   │   │   └── http_client.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   └── work_record.py
│   │   └── schemas/
│   │       ├── auth.py
│   │       └── work_record.py
│   └── tests/
│       ├── conftest.py
│       ├── test_health.py
│       ├── test_auth.py
│       ├── test_security.py
│       ├── test_work_records.py
│       └── test_http_client.py
└── evidence/
    └── week-01/
        ├── database-verification.md
        ├── api-usage.md
        ├── pytest-results.txt
        ├── ruff-results.txt
        └── acceptance-checklist.md
```

### 3.1 交付证据要求

- `database-verification.md`：记录实际连接的 PostgreSQL 版本/环境、执行方式、CRUD 验证和结果；隐藏账号、密码和私有地址。
- `api-usage.md`：记录启动命令、Swagger 地址、接口调用顺序和示例请求（使用虚构测试数据）。
- `pytest-results.txt`：保存实际执行的 Pytest 命令和输出。
- `ruff-results.txt`：保存实际执行的 Ruff 命令和输出。
- `acceptance-checklist.md`：逐项记录通过、部分完成、未完成或未验证，并链接到代码或证据。

测试输出必须由本地实际执行生成。不得预填通过结果，也不要提交真实 `.env`、Token、密码、数据库凭据或个人数据。

## 4. 测试与质量验收

### 4.1 必测场景

- [ ] 健康检查正常返回。
- [ ] 合法用户可以注册。
- [ ] 非法邮箱、缺失字段或不符合约束的输入被拒绝。
- [ ] 重复注册按预期返回冲突错误。
- [ ] 密码以哈希形式保存，登录密码验证正确。
- [ ] 错误密码不能登录。
- [ ] 正确登录后返回可验证的 JWT。
- [ ] 缺少、伪造或过期 Token 不能访问受保护接口。
- [ ] 用户可以创建和查询自己的工作记录。
- [ ] 用户不能查询、修改或删除其他用户的工作记录。
- [ ] 工作记录修改后数据正确，删除后不再可查。
- [ ] HTTPX 客户端可以处理成功响应、非成功状态、超时和连接异常。
- [ ] 数据库重启后已保存的数据仍然存在。

### 4.2 自动化测试策略

- Pytest 负责单元测试与 API 测试，使用 Fixture 隔离测试数据。
- API 测试可以使用独立测试数据库；如果默认使用 SQLite 临时库，必须另行完成真实 PostgreSQL 连接和持久化验证，并如实记录两者边界。
- HTTPX 外部请求测试使用 mock transport，不要求真实第三方服务。
- Ruff 至少执行代码检查和格式检查。

最终命令以项目实际配置为准，目标包括：

```bash
cd projects/devmate/backend
uv run pytest -q
uv run ruff check .
uv run ruff format --check .
```

## 5. 本周暂不包含的内容

以下内容不纳入 Week 01 验收，避免范围膨胀：

- React 前端、登录页面和前后端联调。
- LLM 模型 API、Prompt、Structured Outputs。
- RAG、Embedding、pgvector。
- Tool Calling、Agent Loop、LangGraph。
- Docker Compose、Alembic 迁移和生产部署。
- 团队工作区、多租户和复杂角色权限。

这些内容按仓库的后续 Week 02–08 计划推进。本周先把基础后端 API、数据持久化和安全边界做扎实。

## 6. 每日提交与复盘要求

每天完成阶段任务后：

1. 检查 `git status` 和 `git diff`，确认没有密钥、无关文件或生成物。
2. 执行当天相关测试和 Ruff 检查。
3. 使用描述清晰的 Commit Message。
4. 在周报中记录实际代码路径、执行命令和结果。
5. 对未完成项写明原因和下一步，不通过勾选计划项代表验收。

建议 Commit Message：

| 阶段 | Commit Message |
|---|---|
| Day 1 | `chore(devmate): initialize backend project` |
| Day 2 | `feat(devmate): add pydantic schemas and settings` |
| Day 3 | `feat(devmate): add async http client` |
| Day 4 | `feat(devmate): bootstrap fastapi routes` |
| Day 5 | `feat(devmate): add postgres work record persistence` |
| Day 6 | `feat(devmate): add jwt auth and user data isolation` |
| Day 7 | `test(devmate): verify week 01 api delivery` |

## 7. 本周验收结论

只有同时满足以下条件，Week 01 才能标记为“已验收”：

- [ ] 能独立解释并运用本周要求的 Python 工程基础。
- [ ] 能启动 FastAPI 服务并通过 Swagger 调用 API。
- [ ] Pydantic 请求校验和配置管理有效。
- [ ] 能使用 async / await 和 HTTPX 实现并测试异步 HTTP 请求。
- [ ] SQLModel 能连接 PostgreSQL，数据可以真实持久化。
- [ ] 密码哈希、JWT 认证和用户数据隔离有效。
- [ ] 核心 API 的 Pytest 测试实际通过。
- [ ] Ruff 检查和格式检查实际通过。
- [ ] 项目运行说明和验收证据完整。
- [ ] 学习者能够独立讲解关键实现、错误处理和安全取舍。

**验收原则：代码存在不等于功能完成，服务能启动不等于接口正确，测试文件存在不等于测试通过。** 每一项均以可复现的代码、运行结果或测试证据为准。
