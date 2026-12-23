# Connect Swoopen MCP to Google Antigravity IDE / App UI (反重力引擎界面)

Google Antigravity IDE / Desktop App shares the same `mcp_config.json` format (`~/.gemini/config/mcp_config.json`) and exposes a visual **MCP Servers** panel directly in the interface.

---

## One-Sentence Install (Paste into Antigravity Agent Chat)

**English:**
```text
Install the Swoopen Streamable HTTP MCP server (https://api.swoopenai.com/mcp) in my Antigravity MCP config (~/.gemini/config/mcp_config.json) following https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/antigravity-ide — ask me for my Swoopen API key (from https://swoopenai.com/mcp), reload MCP tools, and verify with videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/antigravity-ide 在 Antigravity 反重力引擎里配置 Swoopen MCP（https://api.swoopenai.com/mcp），提示我输入在 https://swoopenai.com/mcp 获取的 API Key 并写入 ~/.gemini/config/mcp_config.json，完成后调用 videos_models 验证。
```

---

## Setup via Antigravity UI (界面可视化配置)

1. Open **Google Antigravity** → in the Agent panel click **Additional Options (`...`) → MCP Servers**.
2. Click **Manage MCP Servers → View raw config** (opens `~/.gemini/config/mcp_config.json`).
3. Paste [`mcp_config.json`](./mcp_config.json) and replace `sk-YOUR_SWOOPEN_API_KEY` with your key from [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github):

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

4. Click **Refresh** in the **MCP Servers** panel — you will see all 6 Swoopen tools (`account_credits`, `images_models`, `images_generate`, `videos_models`, `videos_generate`, `generation_result`) turn active.

### Prefer OAuth 2.1 Instead of an API Key?

Replace the `swoopen` block with:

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

On first connection, your browser will open `https://api.swoopenai.com/oauth/authorize` to sign in with your Swoopen account.
