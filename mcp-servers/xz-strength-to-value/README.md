# 优势变现地图 MCP Server (`xz-strength-to-value`)

由 **小朱AI养成 · SkillPublish** 提供的零依赖本地 stdio MCP Server，将真实工作与学习经历转化为有证据支撑的可迁移优势、目标受众假设与本周可低成本验证的小型服务/产品方案。

- 官方网站：https://skillpublish.com
- 开源仓库：https://github.com/BZ-AI/xiaozhu-ai-skills/tree/main/mcp-servers/xz-strength-to-value
- 运行方式：仅本地可用（Python 3.10+ 标准库，零外部依赖，纯确定性脚本，不采集私密数据）
- 许可协议：专有免费使用许可（个人及企业内部免费使用，详见同目录 `LICENSE`）

## Tools

- `run_xz_strength_to_value`：接收结构化经历 JSON（`payload`），校验事件完整度与支付/反馈证据，输出优势映射、受众假设与待补充证据项。

## Resources

- `skill://xz-strength-to-value/SKILL.md`：完整操作说明与规则手册。

## MCP Client Configuration

```json
{
  "mcpServers": {
    "xz-strength-to-value": {
      "command": "python",
      "args": ["-B", "mcp_server.py"],
      "cwd": "./mcp-servers/xz-strength-to-value"
    }
  }
}
```
