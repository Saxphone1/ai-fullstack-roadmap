# 06 - 每日学习记录与每周复盘

## 一、每日学习记录

每天创建一条记录，建议文件名：`notes/YYYY-MM-DD.md`。

```markdown
# YYYY-MM-DD 学习记录

## 今日计划
- [ ] 任务一
- [ ] 任务二

## 实际完成
-

## 编码成果
- 完成的功能：
- 相关代码路径：
- Git Commit：

## 验证
- 执行命令：
- 实际结果：
- 未验证内容：

## 遇到的问题
- 现象：
- 原因：
- 解决方式：

## 技术理解
1.
2.

## 尚未解决
-

## 明日计划
- [ ]
```

## 二、每周交付报告

每周只维护一份正式交付报告，放在 `progress/weekly/week-XX.md`。从 [周报模板](../progress/weekly/template.md) 复制。周报链接到代码、测试和 Commit，不要复制源码。

每周评审报告放在 `progress/reviews/week-XX-review.md`。

## 三、Git 提交建议

| 类型 | 用途 |
|---|---|
| feat | 新功能 |
| fix | 修复问题 |
| refactor | 重构 |
| test | 测试 |
| docs | 文档 |
| chore | 工程配置 |

```bash
git add .
git commit -m "feat: implement task CRUD API"
git commit -m "test: add task service tests"
git commit -m "docs: update week 01 learning report"
```

## 四、学习纪律

1. 不要只看视频和教程。
2. 每天保留实际编码或实验记录。
3. 尽量独立解决问题，再使用 AI 辅助分析。
4. 每个功能都要自己讲清楚。
5. 每周进行一次代码和知识检查。
6. 遇到不会的内容，记录问题和解决过程。
