# 小朱 AI Skills

面向真实工作的 Agent Skills：一个把离职交接从零散信息变成可签字、可追踪的交接材料；一个让复杂 AI 任务始终围绕目标推进，并用证据而不是“差不多”判断完成。

## Skills

### employee-handover

把任务台账、聊天记录和资料目录整理为结构化离职交接单，可输出 Excel 主表与未完成任务、资料位置、关键对接人、检查表等附页。它支持自动连接和手动导入两条路径，并明确记录来源、覆盖缺口与隐私边界。

适合：员工离职、岗位轮换、长期休假、项目负责人更替、外包撤场。

### goal-loop

为复杂、多步骤、容易中断的任务建立 Goal Ledger 和 `PROJECT-CHECKPOINT.md`，持续执行“实施—验证—修复—再验证”，防止漏项、失败即停、只做简单部分和过早宣布完成。

适合：软件开发、调试、网站交付、文档与数据项目、深度研究、多 Agent 协作和跨会话长期任务。


## Public preview batch / 首批公开预览（2026-11-28）

The following ten skills passed local functional tests using synthetic inputs. Native agent-host compatibility has not been independently verified. 每个作品保留专有使用许可；本地功能已验证，宿主安装兼容性未验证。

- [Stock Triage / 商品淘汰师](skills/xz-stock-triage/) — Calculate sales velocity and stock coverage from aggregated SKU data; flag items for review. 基于汇总销量与库存计算销售速度和库存天数，给出人工审查清单。
- [Inbox Gate / 任务分流助手](skills/xz-inbox-gate/) — Route tasks into review queues, retaining conflicts and human decisions. 按明确规则将任务分流，保留冲突和待人工决策。
- [Release Guardian / 交付守门员](skills/xz-release-guardian/) — Check supplied release evidence for identity, tests, rollback and approval gaps. 核对用户提供的发布证据，发现身份、测试与授权缺口。
- [Cohort Compass / 学员陪跑助手](skills/xz-cohort-compass/) — Summarize consented anonymous cohort progress and open blockers. 统计经授权匿名学员进度，识别逾期、卡点和未知记录。
- [Context Bridge / 上下文桥接](skills/xz-context-bridge/) — Build structured handoff records from approved excerpts and identify conflicts. 从用户批准的结构化摘录生成交接记录并标记冲突。
- [Demand Probe / 商机探针](skills/xz-demand-probe/) — Check demand evidence and experiment definitions without claiming market validation. 检查需求证据与实验定义，区分访谈、到账和反证。
- [Vault Intake Audit / 知识库整理预检](skills/xz-vault-intake-audit/) — Plan reversible filing from an authorized path inventory; detect conflicts. 根据授权路径清单拟定可逆分类计划，检查重名和越界。
- [Skill Fit Audit / 技能适配审查](skills/xz-skill-fit-audit/) — Compare explicit structured acceptance rules to actual outputs and flag holdout leakage. 比较结构化验收规则和实际输出，记录未知项与保留集重叠。
- [Content Experiment Diagnosis / 内容数据诊断](skills/xz-content-experiment-diagnosis/) — Diagnose comparable funnel metrics against baselines and suggest a single-variable experiment. 用同口径漏斗数据找出相对基线偏弱的环节，建议单变量实验。
- [Local Service Friction Audit / 门店客服痛点诊断](skills/xz-local-service-friction-audit/) — Rank anonymized contact counts and identify confirmed-rule FAQ candidates. 从匿名咨询统计识别常见问题和规则缺口，形成FAQ草案。

Read each folder’s README for runnable local examples and LICENSE for use terms.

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

当前版本允许个人与组织内部使用；再分发、转售、再许可或发布修改版需取得作者书面许可。详见每个 Skill 内的 LICENSE 或 LICENSE.txt。

---

# Xiao Zhu AI Skills

Practical Agent Skills for real-world work: one turns scattered offboarding information into a reviewable handover package; the other keeps complex AI work aligned with the original goal and requires evidence before completion.

## Included Skills

### employee-handover

Transforms task trackers, authorized chat exports, and document folders into a structured employee handover workbook. It can produce a three-part main sheet plus appendices for open tasks, document locations, key contacts, and sign-off checks. It supports both connected data sources and manual imports, with explicit provenance, coverage gaps, and privacy controls.

Use it for employee departures, role transitions, extended leave, project-owner changes, and vendor offboarding.

### goal-loop

Adds goal-driven execution discipline to complex or interruptible work. It maintains a Goal Ledger and `PROJECT-CHECKPOINT.md`, runs execute–validate–repair–revalidate loops, and blocks premature completion when required work is missing or unverified.

Use it for software delivery, debugging, websites, documents, data work, research, multi-agent collaboration, and long-running projects.

## Author and License

Created by Xiao Zhu AI / 小朱AI养成 · 527856337@qq.com. Personal and internal organizational use is permitted; redistribution, resale, sublicensing, or publishing modified versions requires written permission. See each Skill's LICENSE or LICENSE.txt.
