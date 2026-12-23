# Connect Swoopen MCP to Google Antigravity CLI (`agy`)

Google Antigravity CLI reads global MCP server configurations from `~/.gemini/config/mcp_config.json` and supports Streamable HTTP remote servers natively.

---

## One-Sentence Install (Paste directly into Antigravity CLI)

**English:**
```text
Add the Swoopen Streamable HTTP MCP server (https://api.swoopenai.com/mcp) to my ~/.gemini/config/mcp_config.json following https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/antigravity-cli — ask me for my Swoopen API key (from https://swoopenai.com/mcp) or configure OAuth via mcp-remote, then verify with videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/antigravity-cli 把 Swoopen MCP（https://api.swoopenai.com/mcp）写入 ~/.gemini/config/mcp_config.json，让我输入在 https://swoopenai.com/mcp 获取的 API Key（或配置 OAuth 桥接），装完后调用 videos_models 验证连通。
```

---

## Option 1: Personal API Key (`Bearer sk-...` — Recommended for CLI)

1. Get your personal API key (`sk-...`) at [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github).
2. Add the following to `~/.gemini/config/mcp_config.json` (see [`mcp_config.json`](./mcp_config.json)):

```json
{
  "mcpServers": {
    "swoopen": {
      "url": "https://api.swoopenai.com/mcp",
      "headers": {
        "Authorization": "Bearer sk-YOUR_SWOOPEN_API_KEY"
      }
    }
  }
}
```

---

## Option 2: OAuth 2.1 Login via `mcp-remote` (No API Key Needed)

If you prefer browser OAuth 2.1 sign-in instead of storing an API key, use `mcp-remote` as a stdio bridge in `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "swoopen": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://api.swoopenai.com/mcp"]
    }
  }
}
```

Restart `agy` and verify by asking: *"Call Swoopen `videos_models` and show me the current models and pricing."*
