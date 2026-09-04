# Release Notes

## employee-handover 1.1.2

- 标准化 Agent Skills frontmatter，把作者、邮箱和版本移入 `metadata`。
- 新增运行环境说明、最小权限、数据范围确认和默认不留存边界。
- 修正 Windows PowerShell 编码示例，避免混用 Bash 命令。
- 保留自动连接与手动导入双路径，以及 Excel/Markdown/CSV 降级能力。

## goal-loop 1.0.1

- 标准化 Agent Skills frontmatter，把扩展字段移入 `metadata`。
- 新增兼容性和许可证声明。
- 修正 README 中检查点模板路径。
- 保留 Goal Ledger、修复循环、证据分级、断点恢复和 Exit Gate。

## Publishing statement / 发布说明

这两个 Skill 采用开放的 Agent Skills 目录结构发布。它们不包含可执行脚本、凭据、Cookie、Token、私钥或真实员工数据。`employee-handover` 只应处理用户有权提供的数据；`goal-loop` 不授予提交、推送、部署或生产变更权限。

These packages use the open Agent Skills directory format. They contain no executable scripts, credentials, cookies, tokens, private keys, or real employee data. `employee-handover` must only process data the user is authorized to provide, and `goal-loop` never grants permission to commit, push, deploy, or mutate production systems.

Author: 小朱AI养成 / Xiao Zhu AI
Contact: 527856337@qq.com
