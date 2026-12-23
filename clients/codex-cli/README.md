# Connect Swoopen MCP to OpenAI Codex CLI

## One-Sentence Install (Paste directly into Codex CLI)

**English:**
```text
Add the Swoopen Streamable HTTP MCP server at https://api.swoopenai.com/mcp to my Codex config (~/.codex/config.toml) following https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/codex-cli — ask me whether to use OAuth login or SWOOPEN_API_KEY (from https://swoopenai.com/mcp), then verify with videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp/tree/main/clients/codex-cli 把 Swoopen MCP（https://api.swoopenai.com/mcp）添加到我的 Codex 配置（~/.codex/config.toml），支持 OAuth 登录或让我提供 SWOOPEN_API_KEY（获取地址 https://swoopenai.com/mcp），装完后调用 videos_models 验证。
```

---

## Option 1: Personal API Key (Fastest, Zero Browser Pop-up)

1. Get your personal API key (`sk-...`) at [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github).
2. Run:

```bash
export SWOOPEN_API_KEY="sk-YOUR_SWOOPEN_API_KEY"
codex mcp add swoopen \
  --url https://api.swoopenai.com/mcp \
  --bearer-token-env-var SWOOPEN_API_KEY
```

Or add directly to `~/.codex/config.toml` (see [`config.toml`](./config.toml)):

```toml
[mcp_servers.swoopen]
url = "https://api.swoopenai.com/mcp"
bearer_token_env_var = "SWOOPEN_API_KEY"
```

---

## Option 2: Standard OAuth 2.1 Login (No API Key Needed)

```bash
codex mcp add swoopen --url https://api.swoopenai.com/mcp
codex mcp login swoopen
```

Codex opens your browser to `https://api.swoopenai.com/oauth/authorize` via a localhost loopback callback and stores the OAuth 2.1 token automatically.
