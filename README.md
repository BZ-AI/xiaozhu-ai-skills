# 小朱 AI Skills

两个面向真实工作的 Agent Skills：一个把离职交接从零散信息变成可签字、可追踪的交接材料；一个让复杂 AI 任务始终围绕目标推进，并用证据而不是“差不多”判断完成。

## Skills

### employee-handover

把任务台账、聊天记录和资料目录整理为结构化离职交接单，可输出 Excel 主表与未完成任务、资料位置、关键对接人、检查表等附页。它支持自动连接和手动导入两条路径，并明确记录来源、覆盖缺口与隐私边界。

适合：员工离职、岗位轮换、长期休假、项目负责人更替、外包撤场。

### goal-loop

为复杂、多步骤、容易中断的任务建立 Goal Ledger 和 `PROJECT-CHECKPOINT.md`，持续执行“实施—验证—修复—再验证”，防止漏项、失败即停、只做简单部分和过早宣布完成。

适合：软件开发、调试、网站交付、文档与数据项目、深度研究、多 Agent 协作和跨会话长期任务。

## Install

把目标 Skill 文件夹复制到你的 Agent Skills 目录，或使用支持 GitHub 仓库安装的客户端指向对应目录：

```text
skills/employee-handover/
skills/goal-loop/
```

不同客户端的安装目录与调用语法可能不同，请以客户端官方文档为准。

## Author

小朱AI养成 · 527856337@qq.com

## License

当前版本允许个人与组织内部使用；再分发、转售、再许可或发布修改版需取得作者书面许可。详见每个 Skill 内的 `LICENSE.txt`。

---

# Xiao Zhu AI Skills

Two practical Agent Skills for real-world work: one turns scattered offboarding information into a reviewable handover package; the other keeps complex AI work aligned with the original goal and requires evidence before completion.

## Included Skills

### employee-handover

Transforms task trackers, authorized chat exports, and document folders into a structured employee handover workbook. It can produce a three-part main sheet plus appendices for open tasks, document locations, key contacts, and sign-off checks. It supports both connected data sources and manual imports, with explicit provenance, coverage gaps, and privacy controls.

Use it for employee departures, role transitions, extended leave, project-owner changes, and vendor offboarding.

### goal-loop

Adds goal-driven execution discipline to complex or interruptible work. It maintains a Goal Ledger and `PROJECT-CHECKPOINT.md`, runs execute–validate–repair–revalidate loops, and blocks premature completion when required work is missing or unverified.

Use it for software delivery, debugging, websites, documents, data work, research, multi-agent collaboration, and long-running projects.

## Author and License

Created by Xiao Zhu AI / 小朱AI养成 · 527856337@qq.com. Personal and internal organizational use is permitted; redistribution, resale, sublicensing, or publishing modified versions requires written permission. See each Skill's `LICENSE.txt`.
