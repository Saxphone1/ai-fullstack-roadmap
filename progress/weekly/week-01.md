# Week 01 - Python 基础与 FastAPI 起步

> 状态：🟡 进行中（依据仓库当前可见内容填写，不代表阶段验收通过）
> 评审结论：尚未评审

## 1. 本周目标
- [x] 已开始整理 Python 基础语法学习笔记
- [ ] 完成可复用的 Python 文件处理练习
- [ ] 学习类型标注、Pydantic 和配置管理
- [ ] 完成 FastAPI 基础 API
- [ ] 接入 PostgreSQL
- [ ] 完成 Pytest 自动化测试

## 2. 当前仓库可见成果

| 交付项 | 当前状态 | 证据 |
|---|---|---|
| Python 基础笔记 | 已有笔记，掌握程度未验证 | [notes/python](../../notes/python/README.md) |
| Week 01 数据处理练习 | 已有 Markdown 练习说明 | [python基础和数据处理.md](../labs/week-01/python_code/python基础和数据处理.md) |
| 文件备份练习 | 有初始脚本，已拆分为函数 | [backup_file.py](../labs/week-01/python_code/backup_file.py) |
| Pytest 自动化测试 | 已添加测试文件，执行结果待本地验证 | [test_backup_file.py](../labs/week-01/python_code/test_backup_file.py) |
| FastAPI API | 尚无代码证据 | 待实现 |
| PostgreSQL / JWT | 尚无代码证据 | 待实现 |

## 3. 证据边界

- 仓库已有 Python 学习笔记。
- 原有“测试.py”实际是文件备份程序，不是 Pytest 测试。本次整改将其职责拆分为备份函数和独立测试文件。
- 本次无法在 GitHub 连接环境中运行 Python 测试；请本地运行并补充真实输出。
- 尚无 FastAPI 服务、数据库模型或 JWT 接口实现，因此这些目标仍未完成。

## 4. 本地验证方式

在仓库根目录执行：

```bash
python -m pip install pytest ruff
python -m pytest progress/labs/week-01/python_code -q
ruff check progress/labs/week-01/python_code
```

请补充实际执行结果和 Python 版本。未执行前不要填写“测试通过”。

## 5. Git 记录
- 本周代码和笔记提交：请补充实际 Commit 链接。
- 本次整改：见本次 Pull Request。

## 6. 下一步
- [ ] 本地运行 Pytest 和 Ruff，并记录真实输出
- [ ] 补充文件处理练习说明
- [ ] 完成 Python 类型标注和 Pydantic 练习
- [ ] 建立 FastAPI 最小服务
- [ ] 完成带输入校验和异常处理的 API

## 7. AI 评审记录
- 当前结论：部分完成（静态仓库检查）
- 已确认：有基础笔记和文件备份练习代码
- 未验证：本地执行结果、测试结果和学习者知识掌握程度
- 下一步：运行测试，并补充 FastAPI 最小 API 代码证据
