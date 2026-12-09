# Swoopen MCP Server (`swoopen-mcp`)

Official documentation, client configurations, and quickstart examples for connecting AI agents and coding assistants to the **SwoopenAI Model Context Protocol (MCP)** server.

Generate AI videos (**Omni** & **Seedance 2.0 / 2.5 Flash** with native spoken dialogue), animate photos, and create 1K reference images directly inside **Claude Code**, **Claude Desktop**, **Cursor**, **OpenAI Codex**, **Antigravity**, **Grok**, and **ChatGPT**.

- **Website**: [swoopenai.com](https://swoopenai.com)
- **Get Your MCP API Key**: [swoopenai.com/mcp](https://swoopenai.com/mcp)
- **Wiki & Workflow Guides**: [swoopenai.com/wiki](https://swoopenai.com/wiki)
- **200+ AI Video Effects**: [swoopenai.com/effects](https://swoopenai.com/effects)
- **Plans & Credits**: [swoopenai.com/pricing](https://swoopenai.com/pricing)

---

## Endpoints

| Endpoint | Transport | Auth | Best For |
|---|---|---|---|
| `https://api.swoopenai.com/mcp` | Streamable HTTP (stateless JSON-RPC) | `Authorization: Bearer sk-...` | **Claude Code, Claude Desktop, Cursor, OpenAI Codex, Antigravity, Grok, custom scripts** |
| `https://api.swoopenai.com/gptmcp` | Streamable HTTP | OAuth 2.1 (Dynamic Client Registration) | **ChatGPT Connector / Agent Plugins** |

> **Credit Safety**: Failed or content-policy-rejected generations are **automatically refunded** to your Swoopen account balance. Read-only discovery tools (`account_credits`, `images_models`, `videos_models`, `generation_result`) are always **0 credits**.

---

## Quick Start

### 1. Get Your API Key

1. Sign in at [swoopenai.com/mcp](https://swoopenai.com/mcp) (new accounts receive starter credits).
2. Copy your personal API key (`sk-...`). You can rotate your key at any time from the same page.

---

### 2. Connect Your AI Client

#### Claude Code

```bash
claude mcp add --transport http swoopen https://api.swoopenai.com/mcp \
  --header "Authorization: Bearer sk-YOUR_SWOOPEN_API_KEY"
```

#### OpenAI Codex

```bash
export SWOOPEN_API_KEY="sk-YOUR_SWOOPEN_API_KEY"
codex mcp add swoopen \
  --url https://api.swoopenai.com/mcp \
  --bearer-token-env-var SWOOPEN_API_KEY
```

#### Cursor (`~/.cursor/mcp.json` or `.cursor/mcp.json`)

See [`examples/cursor-mcp.json`](./examples/cursor-mcp.json):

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

#### Antigravity (`mcp_config.json`)

See [`examples/antigravity-mcp.json`](./examples/antigravity-mcp.json):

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

#### Claude Desktop

If your Claude Desktop version supports remote HTTP MCP servers directly in **Settings → Connectors**, add `https://api.swoopenai.com/mcp` with header `Authorization: Bearer sk-YOUR_SWOOPEN_API_KEY`. Alternatively, bridge via `mcp-remote` (see [`examples/claude-desktop.json`](./examples/claude-desktop.json)):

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

#### Grok CLI

```bash
grok mcp add --transport http swoopen https://api.swoopenai.com/mcp \
  --header "Authorization: Bearer sk-YOUR_SWOOPEN_API_KEY"
```

#### ChatGPT (OAuth 2.1 Connector)

Use the dedicated ChatGPT MCP endpoint (`https://api.swoopenai.com/gptmcp`) with OAuth 2.1 Dynamic Client Registration (`https://api.swoopenai.com/oauth/register`). See [`examples/chatgpt-connector-mcp.json`](./examples/chatgpt-connector-mcp.json) and our [ChatGPT MCP Setup Guide](https://swoopenai.com/wiki/how-do-i-connect-swoopen-to-chatgpt-using-the-mcp-server).

---

## Available MCP Tools (`/mcp`)

| Tool | Cost | Description |
|---|---|---|
| `account_credits` | Free | Returns current Swoopen plan, credit balance, max video duration, and available model IDs. |
| `images_models` | Free | Lists supported image aspect ratios (`9:16`, `16:9`, `1:1`, `3:4`, `4:3`), reference image support, and live unit cost. |
| `images_generate` | Credits (default 5) | Asynchronous 1K AI image generation (text-to-image or guided by `reference_image_url`). Returns `task_id`. |
| `videos_models` | Free | Lists all live video models (`omni`, `seedance-mini`, `seedance-fast`, `seedance-pro`, `seedance-flash`) with durations, resolutions (`480p`/`720p`), native audio support, and real-time credit pricing. |
| `videos_generate` | Per-model credits | Asynchronous AI video generation (text-to-video or 1–3 public HTTPS `image_urls`). Supports `9:16` and `16:9`. Returns `task_id`. |
| `generation_result` | Free | Polls status, progress (`0–100`), and signed output URLs (`image_url`, `video_url`, `cover_url`) for a `task_id`. |

### Typical Agent Workflow

1. Call `videos_models` (or `images_models`) to inspect live pricing and allowed durations.
2. Call `images_generate` or `videos_generate` → receives `task_id`.
3. Poll `generation_result(task_id)` every 15–45 seconds until `status == "succeeded"` (or `"failed"` with automatic credit refund).

---

## Direct Examples (`curl` & Python)

### List tools with `curl` (no API key required for discovery)

```bash
curl -sS -X POST https://api.swoopenai.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Run the full quickstart script:

```bash
export SWOOPEN_API_KEY="sk-YOUR_SWOOPEN_API_KEY"
bash examples/curl-quickstart.sh
```

Or run the zero-dependency Python client (`examples/python-client.py`):

```bash
export SWOOPEN_API_KEY="sk-YOUR_SWOOPEN_API_KEY"
python3 examples/python-client.py --list-models
python3 examples/python-client.py --image "Minimalist glass perfume bottle on dark volcanic stone, soft golden rim light"
```

---

## Video Models at a Glance

| Model ID | Resolution | Highlights |
|---|---|---|
| `omni` | 720p | Fast, cost-effective B-roll & social clips (`4s / 6s / 8s / 10s / 15s`). |
| `seedance-mini` | 480p / 720p | Lightweight Seedance 2.0 generation with native audio support. |
| `seedance-fast` | 480p / 720p | Balanced speed & motion fidelity for commercial clips. |
| `seedance-pro` | 480p / 720p | High-fidelity Seedance 2.0 commercial & cinematic output. |
| `seedance-flash` | 480p / 720p | Seedance 2.5 Flash — continuous `5s–30s` duration (billed per second) with expressive native dialogue & lip-sync. |

For multi-shot product commercials, character/scene asset locking, and 180-second short dramas with stitched MP4 & CapCut export, explore **Swoopen Film Studio** on [swoopenai.com](https://swoopenai.com).

---

## Helpful Guides on Swoopen Wiki

- [Swoopen Wiki Hub — All AI Video Guides & Playbooks](https://swoopenai.com/wiki)
- [How to Connect Swoopen to ChatGPT Using the MCP Server](https://swoopenai.com/wiki/how-do-i-connect-swoopen-to-chatgpt-using-the-mcp-server)
- [Seedance 2.0 Mini vs Fast vs Pro vs 2.5 Flash Model Guide](https://swoopenai.com/wiki/seedance-2-0-mini-vs-fast-vs-pro-vs-2-5-flash-what-is-the-difference)
- [How to Generate an AI Image and Animate It Into a Video](https://swoopenai.com/wiki/how-do-i-generate-an-ai-image-and-animate-it-into-a-video-in-one-workflow)
- [Browse 200+ Live AI Video Effects](https://swoopenai.com/effects)

---

## License

MIT — see [LICENSE](./LICENSE).
