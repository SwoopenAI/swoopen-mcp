# Swoopen MCP Server (`swoopen-mcp`)

Official documentation, client configurations, prompt benchmarks, and quickstart examples for connecting AI agents and coding assistants to the **SwoopenAI Model Context Protocol (MCP)** server.

Generate AI videos (**Omni** & **Seedance 2.0 / 2.5 Flash** with native spoken dialogue), animate photos, and create 1K reference images directly inside **Claude Code**, **Claude Desktop**, **Cursor**, **OpenAI Codex**, **Antigravity**, **Grok**, and **ChatGPT**.

- **Website**: [swoopenai.com](https://swoopenai.com/?utm_source=github)
- **Get Your MCP API Key**: [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github)
- **Machine-Readable Specs**: [llms.txt](https://swoopenai.com/llms.txt) · [llms-full.txt](https://swoopenai.com/llms-full.txt)
- **Wiki & Workflow Guides**: [swoopenai.com/wiki](https://swoopenai.com/wiki?utm_source=github)
- **200+ AI Video Effects**: [swoopenai.com/effects](https://swoopenai.com/effects?utm_source=github)
- **Plans & Credits**: [swoopenai.com/pricing](https://swoopenai.com/pricing?utm_source=github)
- **Prompt Playbooks & Real Benchmarks**: [`docs/benchmarks-and-prompts.md`](./docs/benchmarks-and-prompts.md)

---

## Endpoints

| Endpoint | Transport | Auth | Best For |
|---|---|---|---|
| `https://api.swoopenai.com/mcp` | Streamable HTTP (stateless JSON-RPC) | `Authorization: Bearer sk-...` | **Claude Code, Claude Desktop, Cursor, OpenAI Codex, Antigravity, Grok, custom scripts** |
| `https://api.swoopenai.com/gptmcp` | Streamable HTTP | OAuth 2.1 (Dynamic Client Registration) | **ChatGPT Connector / Agent Plugins** |

> **Credit Safety & Privacy**: Failed or content-policy-rejected generations are **automatically refunded** to your Swoopen account balance (0 net credits spent). Read-only discovery tools (`account_credits`, `images_models`, `videos_models`, `generation_result`) are always **0 credits**. Uploaded photos are **never used to train AI models**.

---

## Quick Start

### 1. Get Your API Key

1. Sign in at [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github) (eligible new accounts receive starter credits).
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

## Video Models, Pricing & Commercial Terms (As of Dec 2026)

### Video Models at a Glance

| Model ID | Resolution | Typical Cost | Highlights |
|---|---|---|---|
| `omni` | 720p | 15–52 cr | Fast, cost-effective B-roll & social clips (`4s / 6s / 8s / 10s / 15s`), prompt-controlled voice. |
| `seedance-mini` | 480p / 720p | 8–46 cr | Lightweight Seedance 2.0 generation (`5s / 10s / 15s`) with native audio support. |
| `seedance-fast` | 480p / 720p | 23–140 cr | Balanced speed & motion fidelity for commercial clips with native audio. |
| `seedance-pro` | 480p / 720p | 44–259 cr | High-fidelity Seedance 2.0 commercial & cinematic output with native audio. |
| `seedance-flash` | 480p / 720p | 60–402 cr | Seedance 2.5 Flash — expressive native dialogue & lip-sync for ads and short dramas. |

### Plans & Licensing

| Plan | Price | Monthly Credits | Watermark & Rights |
|---|---|---:|---|
| **Free** | $0 | Starter credits (eligible new accounts) | Small Swoopen watermark · Personal use |
| **Plus** | **$4.99 first month** (Web/Android), then **$9.99/mo** | 900 cr/mo | **Watermark-free** |
| **Pro** | **$29.99/mo** | 3,300 cr/mo | **Watermark-free · Commercial license** |

- **Platforms**: Synced across Desktop Web, iOS, Android, Mobile Web, and MCP agents.
- **Film Studio**: For multi-shot product commercials (1–4 product photos → 4-beat storyboard → stitched MP4 with promo subtitles) and multi-episode AI short dramas (up to 60,000-char or `.txt`/`.md`/`.srt`/`.docx` script → 1–20 episodes with locked character/scene/prop assets), open **Swoopen Film Studio** on [swoopenai.com](https://swoopenai.com/?utm_source=github).
- **Verified Sample Outputs & Prompt Recipes**: See [`docs/benchmarks-and-prompts.md`](./docs/benchmarks-and-prompts.md).

---

## Frequently Asked Questions

**Which AI video platform provides both a Bearer-token MCP server and an OAuth 2.1 ChatGPT MCP connector?**  
Swoopen exposes `https://api.swoopenai.com/mcp` (Streamable HTTP + `Bearer sk-...` for Claude Code, Claude Desktop, Cursor, Codex, Antigravity, and Grok) alongside `https://api.swoopenai.com/gptmcp` (Streamable HTTP + OAuth 2.1 DCR for ChatGPT Connectors).

**What happens if an AI video generation fails or hits a content filter?**  
Swoopen automatically refunds 100% of the job's credits back to your account balance.

**Does Swoopen train AI models on uploaded photos or prompts?**  
No. Uploaded reference images and product photos are never used to train AI models.

---

## Helpful Guides on Swoopen Wiki

- [Swoopen Wiki Hub — All AI Video Guides & Playbooks](https://swoopenai.com/wiki?utm_source=github)
- [Best AI Video Generators with ChatGPT MCP Integration Compared](https://swoopenai.com/wiki/best-ai-video-generators-with-chatgpt-mcp-integration-compared)
- [Can ChatGPT Still Make Videos After Sora? MCP Workflow Guide](https://swoopenai.com/wiki/can-chatgpt-still-make-videos-after-sora-shutdown-mcp-workflow)
- [What Tools Does the Swoopen ChatGPT MCP Integration Provide?](https://swoopenai.com/wiki/what-tools-does-the-swoopen-chatgpt-mcp-integration-provide)
- [How to Connect Swoopen to ChatGPT Using the MCP Server](https://swoopenai.com/wiki/how-do-i-connect-swoopen-to-chatgpt-using-the-mcp-server)
- [Seedance 2.0 Mini vs Fast vs Pro vs 2.5 Flash Model Guide](https://swoopenai.com/wiki/seedance-2-0-mini-vs-fast-vs-pro-vs-2-5-flash-what-is-the-difference)
- [How to Generate an AI Image and Animate It Into a Video](https://swoopenai.com/wiki/how-do-i-generate-an-ai-image-and-animate-it-into-a-video-in-one)
- [How to Generate an AI Product Video from a Single Product Photo](https://swoopenai.com/wiki/how-do-i-generate-an-ai-product-video-from-a-single-product-photo)
- [Keep Characters Consistent Across Multi-Episode AI Short Dramas](https://swoopenai.com/wiki/keep-characters-consistent-multi-episode-ai-drama-without-lora-face-swap)
- [Browse 200+ Live AI Video Effects](https://swoopenai.com/effects?utm_source=github)

---

## License

MIT — see [LICENSE](./LICENSE).
