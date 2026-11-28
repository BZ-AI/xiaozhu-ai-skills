# 商机探针 / Demand Probe

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
检查需求证据与实验定义，区分访谈、到账和反证。
适用人群：独立创业者、产品经理。

## English
Check demand evidence and experiment definitions without claiming market validation.
For: Independent builders and product managers.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
python scripts/probe.py examples/case-1.json

## Boundaries / 边界
Validates user-attested evidence and experiment definition only. Does not verify external sources or market demand.
已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 将需求假设整理成验证实验。
- 核查未带来源的成交记录。
- 遇到反证时建议暂停。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Define a measurable experiment for this demand hypothesis.
- Mark payment claims without evidence as unknown.
- Recommend holding when counterevidence exists.

### Runnable synthetic examples
The examples directory includes three inputs for the command above.

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
