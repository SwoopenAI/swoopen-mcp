# Connect Swoopen MCP to Claude Code CLI

## One-Sentence Install (Paste directly into Claude Code)

**English:**
```text
Install the Swoopen remote HTTP MCP server (https://api.swoopenai.com/mcp) in Claude Code following https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/claude-code — support OAuth 2.1 or ask me for my Swoopen API key from https://swoopenai.com/mcp, then verify by calling videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/claude-code 在 Claude Code 里安装 Swoopen MCP（https://api.swoopenai.com/mcp），支持 OAuth 登录或让我输入在 https://swoopenai.com/mcp 获取的 API Key，装完调用 videos_models 验证。
```

---

## Option 1: Personal API Key (`Bearer sk-...`)

```bash
claude mcp add --transport http swoopen https://api.swoopenai.com/mcp \
  --header "Authorization: Bearer sk-YOUR_SWOOPEN_API_KEY"
```

*(Pass `--scope user` to enable Swoopen across all your projects.)*

---

## Option 2: Standard OAuth 2.1 Login

```bash
claude mcp add --transport http swoopen https://api.swoopenai.com/mcp
```

Then run `/mcp` inside Claude Code → select **swoopen** → **Authenticate** to sign in via OAuth 2.1 in your browser.

---

## Option 3: Project-Shared `.mcp.json`

Copy [`.mcp.json`](./.mcp.json) to your repository root:

```json
{
  "mcpServers": {
    "swoopen": {
      "type": "http",
      "url": "https://api.swoopenai.com/mcp",
      "headers": {
        "Authorization": "Bearer ${SWOOPEN_API_KEY}"
      }
    }
  }
}
```
