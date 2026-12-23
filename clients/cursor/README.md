# Connect Swoopen MCP to Cursor IDE

## One-Sentence Install (Paste into Cursor Agent)

**English:**
```text
Add the Swoopen Streamable HTTP MCP server (https://api.swoopenai.com/mcp) to ~/.cursor/mcp.json following https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/cursor — use OAuth 2.1 or ask me for my Swoopen API key from https://swoopenai.com/mcp, then verify with videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/cursor 把 Swoopen MCP（https://api.swoopenai.com/mcp）添加到 ~/.cursor/mcp.json，支持 OAuth 2.1 或让我提供在 https://swoopenai.com/mcp 获取的 API Key，完成后调用 videos_models 验证。
```

---

## Option 1: Personal API Key (`Bearer sk-...`)

Add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in your project) — see [`mcp.json`](./mcp.json):

```json
{
  "mcpServers": {
    "swoopen": {
      "type": "http",
      "url": "https://api.swoopenai.com/mcp",
      "headers": {
        "Authorization": "Bearer sk-YOUR_SWOOPEN_API_KEY"
      }
    }
  }
}
```

## Option 2: Standard OAuth 2.1 Login

```json
{
  "mcpServers": {
    "swoopen": {
      "type": "http",
      "url": "https://api.swoopenai.com/mcp"
    }
  }
}
```

Open **Cursor Settings → Tools & MCP** → click **Needs login** next to `swoopen` to sign in via OAuth 2.1 (`cursor://anysphere.cursor-mcp/oauth/callback`).
