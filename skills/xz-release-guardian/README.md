# 交付守门员 / Release Guardian

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
核对用户提供的发布证据，发现身份、测试与授权缺口。
适用人群：开发者、网站维护者。

## English
Check supplied release evidence for identity, tests, rollback and approval gaps.
For: Developers and site maintainers.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
# Local helper
Run python -B scripts/test_audit.py or python scripts/audit.py evidence.json. Input expected and observed identity objects (domain, repository, deployment, source_directory), tests array with command, exit_code, evidence, explicit security_review, rollback_verified, approval booleans and rollback_version. Caller must independently verify evidence; this helper only evaluates supplied fields. No deployment or network access. Draft; host trial and release review pending.


## Boundaries / 边界
# Local helper
Run python -B scripts/test_audit.py or python scripts/audit.py evidence.json. Input expected and observed identity objects (domain, repository, deployment, source_directory), tests array with command, exit_code, evidence, explicit security_review, rollback_verified, approval booleans and rollback_version. Caller must independently verify evidence; this helper only evaluates supplied fields. No deployment or network access. Draft; host trial and release review pending.

已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 检查网站身份是否一致。
- 测试日志缺失时给出未知状态。
- 审查回滚版本和授权，不上线。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Compare expected and observed site identities.
- Mark missing test evidence as unknown.
- Review rollback and approval evidence without deploying.

### Runnable synthetic example
From this directory: `python scripts/audit.py examples/case-1.json`

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
