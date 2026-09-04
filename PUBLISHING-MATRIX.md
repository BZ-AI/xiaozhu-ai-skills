# 发布渠道核验（2026-09-04）

结论：当前两个产物是 **Agent Skills / SKILL.md 指令包**，不是 MCP 服务、API 插件、工作流模板或完整智能体。因此只有 GitHub 与兼容 Agent Skills 的分发渠道可以原样承载；其他市场需要另做产品封装，不能把“上传同一个压缩包”当成上架。

| 渠道 | 当前适配 | 本次状态 | 准确动作 |
| --- | --- | --- | --- |
| GitHub | 原生权威源 | 待登录 | 发布本目录为公开仓库；当前 `gh` 账号 `BZ-AI` 的本地凭据已失效 |
| skills.sh | 原生索引/安装 | 依赖 GitHub | 官方说明 Skill 托管于 GitHub；用户首次用 `npx skills add <owner/repo>` 安装后会被遥测发现并进入排行，无独立“投稿审核”步骤 |
| Agent Skills 标准生态 | 原生格式 | 已通过格式验证 | 两个目录均通过 `skills-ref validate` |
| Claude / Anthropic Skills | 可本地或 API 上传使用 | 非中央商店投稿 | Anthropic 官方仓库是示例与官方 Skill；第三方通常通过自有 GitHub 仓库、Claude Code plugin marketplace 或 API 分发，不能声称提交到 Anthropic 官方精选库 |
| Claude Code Plugins | 需插件壳 | 未转换 | 若要 `/plugin install`，需增加 `.claude-plugin/plugin.json`、marketplace 清单与 `skills/` 结构；可作为第二阶段产品 |
| awesome-* / 社区清单 | 清单投稿 | 依赖公开仓库 | 先有稳定 GitHub URL，再按每个清单的贡献规则发 PR；不是统一的 `agent-skills` 官方商店 |
| 千问办公技能市场 | 未证实支持通用 SKILL.md 投稿 | 不发布 | 本次未找到可核验的官方通用 SKILL.md 投稿规范，不能依据二手说法声称“直接兼容” |
| Coze / 扣子 | 需插件、工作流或智能体封装 | 不适配原包 | 需要按平台模型重做输入输出、权限、测试与商店资料；不是格式转换一下即可 |
| ModelScope / 阿里百炼 | 需创空间、应用或智能体 | 不适配原包 | 可以围绕两个 Skill 做可体验应用，但不是 SKILL.md 文件市场 |
| 腾讯元器 | 需智能体封装 | 不适配原包 | 官方定位为智能体创作与分发平台，可发布到微信生态；应分别做“交接助手”和“项目闭环助手” |
| Dify | 需 `.difypkg` 插件项目 | 不适配原包 | 官方 Marketplace 要完整插件、隐私文件、打包、PR 和人工审核；当前纯指令 Skill 不满足 |
| FastGPT | 需应用/工作流 | 不适配原包 | 应另做可导入工作流或应用，不是 Skill 商店直投 |
| n8n | 需工作流模板/节点 | 不适配原包 | 只有把流程实现成可运行 workflow 才能投稿模板 |
| Smithery | 仅 MCP | 不适配 | 官方发布接口要求 MCP server release、URL 或 MCPB；当前没有 MCP server |
| Glama | 仅 MCP/连接器 | 不适配 | 需要可运行的 MCP 服务、包或镜像；当前没有工具协议层 |
| CSDN / 掘金 / 博客园 | 内容分发 | 文案已准备 | 它们是文章社区，不是统一 Skill 应用商店；可发布教程和 GitHub 安装链接 |

## 官方依据

- Agent Skills 规范：https://agentskills.io/specification
- Anthropic Skills 示例仓库：https://github.com/anthropics/skills
- skills.sh FAQ：https://www.skills.sh/docs/faq
- skills.sh Packs：https://www.skills.sh/docs/packs
- Dify 发布总览：https://docs.dify.ai/en/develop-plugin/publishing/marketplace-listing/release-overview
- Dify Marketplace 流程：https://docs.dify.ai/en/develop-plugin/publishing/marketplace-listing/release-to-dify-marketplace
- Smithery 发布说明：https://smithery.ai/docs/build
- 腾讯元器官方产品概述：https://cloud.tencent.com/document/product/1729/104753

## 推荐发布顺序

1. 恢复 GitHub 登录，发布一个公开仓库作为唯一权威源。
2. 用 `npx skills add <owner/repo>` 做一次真实安装，触发 skills.sh 发现与安全审计。
3. 增加 Claude Code plugin 壳，提供 `/plugin install` 分发方式。
4. 向精选清单提交 PR，并同步发布 X、小红书、公众号、CSDN/掘金文章。
5. 只有在验证真实需求后，再把两个 Skill 分别产品化为元器/Coze 智能体；不要同时做 Dify、n8n、MCP 等五套重复封装。
