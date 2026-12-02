# Strength to Value MCP Server (`xz-strength-to-value`)

A local zero-dependency stdio MCP Server that structures work and learning experience logs into evidence-backed capability summaries and testable project hypotheses.

## Features

- Local deterministic Python 3.10+ standard-library execution (no external network requests).
- Structured JSON input validation with evidence state tracking (`observed`, `self_reported`, `hypothesis`, `unknown`).
- Exposes tool `run_xz_strength_to_value` and resource `skill://xz-strength-to-value/SKILL.md`.

## Quick Start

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

## License

Free for personal and internal organizational use. See `LICENSE` in this directory for full terms.
