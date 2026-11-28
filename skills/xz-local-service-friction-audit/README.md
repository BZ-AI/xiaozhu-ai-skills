# 门店客服痛点诊断 / Local Service Friction Audit

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
从匿名咨询统计识别常见问题和规则缺口，形成FAQ草案。
适用人群：小型门店经营者。

## English
Rank anonymized contact counts and identify confirmed-rule FAQ candidates.
For: Small service-business operators.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
python scripts/friction.py examples/case-1.json

## Boundaries / 边界
Uses authorized anonymized aggregate counts and confirmed rules. Human confirms FAQ wording; no automated messaging.
已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 汇总入店咨询频次。
- 对未确认退款规则创建人工核实项。
- 排除频次冲突的重复记录。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Rank authorized anonymous entry enquiries.
- Flag unconfirmed refund rules for human review.
- Exclude duplicate IDs with conflicting counts.

### Runnable synthetic examples
The examples directory includes three inputs for the command above.

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
