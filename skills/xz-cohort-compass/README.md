# 学员陪跑助手 / Cohort Compass

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
统计经授权匿名学员进度，识别逾期、卡点和未知记录。
适用人群：教练、培训管理员。

## English
Summarize consented anonymous cohort progress and open blockers.
For: Coaches and training administrators.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
# Local helper v0.1.0-draft
Python standard library only. Run python scripts/cohort.py sample.json --today 2026-11-28. Input JSON array: anonymous id, consented boolean, status complete/exempt/pending/blocked, due and updated ISO dates for open tasks. Unknown status remains in eligible denominator and is separately flagged; rate is confirmed completions only. No chat import or sending. Run python -B scripts/test_cohort.py. Local tests only; host trial and release review pending.


## Boundaries / 边界
# Local helper v0.1.0-draft
Python standard library only. Run python scripts/cohort.py sample.json --today 2026-11-28. Input JSON array: anonymous id, consented boolean, status complete/exempt/pending/blocked, due and updated ISO dates for open tasks. Unknown status remains in eligible denominator and is separately flagged; rate is confirmed completions only. No chat import or sending. Run python -B scripts/test_cohort.py. Local tests only; host trial and release review pending.

已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 统计非豁免学员完成率。
- 识别逾期且有卡点的任务。
- 缺少更新时间时标待核实。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Calculate completion among non-exempt learners.
- Identify overdue tasks with reported blockers.
- Flag missing update dates for verification.

### Runnable synthetic example
From this directory: `python scripts/cohort.py examples/case-1.json --today 2026-11-28`

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
