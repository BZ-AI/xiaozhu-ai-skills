# 商品淘汰师 / Stock Triage

Version / 版本: 0.2.2-public-preview

作者 / Author: 朱永池 · 小朱AI养成

## 中文
基于汇总销量与库存计算销售速度和库存天数，给出人工审查清单。
适用人群：小型零售商、库存文员。

## English
Calculate sales velocity and stock coverage from aggregated SKU data; flag items for review.
For: Retail operators and inventory analysts.

## Installation / 安装
Public preview. Run the local Python helper directly (Python 3.10+ standard library). Native agent-host installation and automatic invocation have not been independently verified; follow the host’s official skill instructions and review first. No network or automatic telemetry.
公开预览版：可直接运行本地 Python 程序（Python 3.10+）。未独立验证各 Agent 宿主安装或自动调用；如需安装请按宿主官方说明检查。不联网、不自动上报。

## Local use / 本地运行
# Local draft implementation
CSV must be pre-aggregated to one row per SKU, columns sku, units, stock; optional revenue and cost_of_goods_sold. Reconcile returns/duplicates before running. Example: python scripts/triage.py sample.csv --days 30 --slow-rate 1 --low-days 7. Output JSON is a review list, not an automatic delisting decision.

Run: python -B scripts/test_triage.py
Only deterministic local logic tested; host integration, user trials, full dedupe, licensing and package validation remain pending. No network access, no auto-reporting.


## Boundaries / 边界
# Local draft implementation
CSV must be pre-aggregated to one row per SKU, columns sku, units, stock; optional revenue and cost_of_goods_sold. Reconcile returns/duplicates before running. Example: python scripts/triage.py sample.csv --days 30 --slow-rate 1 --low-days 7. Output JSON is a review list, not an automatic delisting decision.

Run: python -B scripts/test_triage.py
Only deterministic local logic tested; host integration, user trials, full dedupe, licensing and package validation remain pending. No network access, no auto-reporting.

已通过本地功能测试；具体宿主兼容性尚未独立验证。不自动执行外部操作。

## 示例提示 / Example prompts
- 用30天销量和库存计算可售天数。
- 找出零销量商品，不自动淘汰。
- 检查负库存和缺成本的记录。

English: Use my authorized synthetic input; report unknowns; return a reviewable result without external actions.

## Feedback / 反馈
Optional, user-controlled, no automatic collection. See SKILL.md.

## License / 许可
Proprietary use license; see LICENSE. Free for personal and internal organizational use, redistribution requires permission.

### English example prompts
- Calculate stock coverage using 30-day SKU aggregates.
- Find zero-sales items without removing them.
- Flag invalid inventory and missing cost data.

### Runnable synthetic example
From this directory: `python scripts/triage.py examples/case-1.csv --days 30`

## Verification / 验证范围
Local CLI functionality has passed independent synthetic-input testing. Examples are synthetic, not customer data or measured customer outcomes. No guarantee of native Codex, WorkBuddy or other agent installation; no external actions are executed.
本地功能已通过独立合成数据测试。示例为合成数据，不代表真实客户成果。未声明任何宿主已安装或通过端到端验证。
