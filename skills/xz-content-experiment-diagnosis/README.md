# 内容数据诊断 / Content Experiment Diagnosis

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
用同口径漏斗数据找出相对基线偏弱的环节，建议单变量实验。
适用人群：自媒体创作者。

## English
Diagnose comparable funnel metrics against baselines and suggest a single-variable experiment.
For: Content creators.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
# Local preview
Python 3.10+ standard library. Run python -B scripts/test_diagnose.py.
Usage: python scripts/diagnose.py sample.json
Required: impressions, clicks, engaged, nested_comparable=true, baseline_ctr, baseline_engagement; optional min_denominator (default 100). Inputs must be comparable nested unique counts, not generic interaction totals. Local diagnosis only; no publication, no causal claim, no network.


## Boundaries / 边界
# Local preview
Python 3.10+ standard library. Run python -B scripts/test_diagnose.py.
Usage: python scripts/diagnose.py sample.json
Required: impressions, clicks, engaged, nested_comparable=true, baseline_ctr, baseline_engagement; optional min_denominator (default 100). Inputs must be comparable nested unique counts, not generic interaction totals. Local diagnosis only; no publication, no causal claim, no network.

已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 判断点击率是否低于基线。
- 识别曝光样本不足。
- 检查互动数和点击数是否同口径。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Compare click-through rate with my baseline.
- Flag an insufficient impression sample.
- Reject incompatible engagement and click counts.

### Runnable synthetic example
From this directory: `python scripts/diagnose.py examples/case-1.json`

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
