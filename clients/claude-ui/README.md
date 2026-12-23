# Connect Swoopen MCP to Claude Web & Claude Desktop UI (`claude.ai` / Desktop App)

Claude Web (`claude.ai`) and the **Claude Desktop** interface support connecting remote Streamable HTTP MCP servers with **Standard OAuth 2.1**, as well as API Key bridging via `mcp-remote`.

---

## Option 1: Claude Web & Claude Desktop UI Connectors (Standard OAuth 2.1 — Recommended)

1. Open **Claude** (`claude.ai` or the **Claude Desktop** app).
2. Go to **Settings → Connectors** → click **Add custom connector**.
3. Fill in:
   - **Name:** `Swoopen`
   - **Remote MCP Server URL:**
     ```text
     https://api.swoopenai.com/mcp
     ```
4. Click **Add** → **Connect** → complete the Swoopen OAuth 2.1 sign-in (email OTP or Google).
5. In any new chat, ask Claude:
   ```text
   Check my Swoopen credits and list available video models using the Swoopen connector.
   ```

---

## Option 2: Claude Desktop Local Config with Personal API Key (`mcp-remote`)

If you prefer using a personal API key (`sk-...` from [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github)) instead of OAuth, paste [`claude_desktop_config.json`](./claude_desktop_config.json) into:

- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "swoopen": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://api.swoopenai.com/mcp",
        "--header",
        "Authorization:Bearer sk-YOUR_SWOOPEN_API_KEY"
      ]
    }
  }
}
```

Restart Claude Desktop to load the Swoopen tools.
