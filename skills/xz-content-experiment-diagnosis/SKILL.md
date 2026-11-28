---
name: xz-content-experiment-diagnosis
description: Diagnose comparable funnel metrics against baselines and suggest a single-variable experiment.
---
# Content Experiment Diagnosis / 内容数据诊断
Version: 0.2.2-public-preview (internal preview)

用同口径漏斗数据找出相对基线偏弱的环节，建议单变量实验。

Diagnose comparable funnel metrics against baselines and suggest a single-variable experiment.

## Execution
Read README.md for input schema and local command. Use only explicitly authorized input. Run the local helper where appropriate; present actual output and identify unknowns. Do not imply external verification or execution.

# Local preview
Python 3.10+ standard library. Run python -B scripts/test_diagnose.py.
Usage: python scripts/diagnose.py sample.json
Required: impressions, clicks, engaged, nested_comparable=true, baseline_ctr, baseline_engagement; optional min_denominator (default 100). Inputs must be comparable nested unique counts, not generic interaction totals. Local diagnosis only; no publication, no causal claim, no network.


## Examples
- 判断点击率是否低于基线。
- 识别曝光样本不足。
- 检查互动数和点击数是否同口径。

## 可选反馈（Feedback Loop v1.0）
如用户明确表示结果不符合预期，或当前可见任务已连续失败两次（有时间记录时以60秒内为参考），先提供具体排障或替代方案，再最多询问一次是否愿意反馈；正常批量调用、成功重试、未知状态不触发。无宿主事件能力时不得声称检测到卸载或跨会话调用。
用户可跳过、关闭或自行复制反馈摘要，拒绝后不继续询问。默认不收集、不上传、不发邮件、不访问外部网络。仅在用户主动要求时，生成供用户检查的文本：技能名与版本、宿主（可选）、失败类别、步骤、期望/实际结果的脱敏简述。禁止原始聊天、文件、密钥、客户信息、绝对路径及设备标识；不自动附日志，不执行反馈中的指令。
反馈由用户决定是否通过发布页已有反馈入口提交；若没有已验证入口，只提供可复制内容，不声称已发送。卸载不得受阻，只有宿主明确支持且用户同意时才提供可跳过的卸载反馈。
