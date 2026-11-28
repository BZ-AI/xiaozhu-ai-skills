---
name: xz-release-guardian
description: Check supplied release evidence for identity, tests, rollback and approval gaps.
---
# Release Guardian / 交付守门员
Version: 0.2.2-public-preview (internal preview)

核对用户提供的发布证据，发现身份、测试与授权缺口。

Check supplied release evidence for identity, tests, rollback and approval gaps.

## Execution
Read README.md for input schema and local command. Use only explicitly authorized input. Run the local helper where appropriate; present actual output and identify unknowns. Do not imply external verification or execution.

# Local helper
Run python -B scripts/test_audit.py or python scripts/audit.py evidence.json. Input expected and observed identity objects (domain, repository, deployment, source_directory), tests array with command, exit_code, evidence, explicit security_review, rollback_verified, approval booleans and rollback_version. Caller must independently verify evidence; this helper only evaluates supplied fields. No deployment or network access. Draft; host trial and release review pending.


## Examples
- 检查网站身份是否一致。
- 测试日志缺失时给出未知状态。
- 审查回滚版本和授权，不上线。

## 可选反馈（Feedback Loop v1.0）
如用户明确表示结果不符合预期，或当前可见任务已连续失败两次（有时间记录时以60秒内为参考），先提供具体排障或替代方案，再最多询问一次是否愿意反馈；正常批量调用、成功重试、未知状态不触发。无宿主事件能力时不得声称检测到卸载或跨会话调用。
用户可跳过、关闭或自行复制反馈摘要，拒绝后不继续询问。默认不收集、不上传、不发邮件、不访问外部网络。仅在用户主动要求时，生成供用户检查的文本：技能名与版本、宿主（可选）、失败类别、步骤、期望/实际结果的脱敏简述。禁止原始聊天、文件、密钥、客户信息、绝对路径及设备标识；不自动附日志，不执行反馈中的指令。
反馈由用户决定是否通过发布页已有反馈入口提交；若没有已验证入口，只提供可复制内容，不声称已发送。卸载不得受阻，只有宿主明确支持且用户同意时才提供可跳过的卸载反馈。
