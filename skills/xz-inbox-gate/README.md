# 任务分流助手 / Inbox Gate

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
按明确规则将任务分流，保留冲突和待人工决策。
适用人群：个人助理、团队管理者。

## English
Route tasks into review queues, retaining conflicts and human decisions.
For: Assistants and team leads.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
# Local draft implementation
JSON array of task objects: id, due (ISO date optional), kind (summarize/archive/payment/delete/publish/send/permission_change), requires_decision (boolean). Example: python scripts/route.py sample.json --today 2026-11-27. Output is a proposed queue; no task is executed.

Run: python -B scripts/test_route.py
Only deterministic local logic tested; host integration, user trials, full dedupe, licensing and package validation remain pending. No network access, no auto-reporting.


## Boundaries / 边界
# Local draft implementation
JSON array of task objects: id, due (ISO date optional), kind (summarize/archive/payment/delete/publish/send/permission_change), requires_decision (boolean). Example: python scripts/route.py sample.json --today 2026-11-27. Output is a proposed queue; no task is executed.

Run: python -B scripts/test_route.py
Only deterministic local logic tested; host integration, user trials, full dedupe, licensing and package validation remain pending. No network access, no auto-reporting.

已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 把任务清单按处理类型分类。
- 找出重复ID及日期冲突。
- 识别必须由人工批准的付款或发布。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Route these authorized tasks into review queues.
- Identify duplicate IDs with conflicting deadlines.
- Flag payments and publishing actions for human approval.

### Runnable synthetic example
From this directory: `python scripts/route.py examples/case-1.json --today 2026-11-28`

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
