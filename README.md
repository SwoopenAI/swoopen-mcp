# Swoopen MCP Server (`swoopen-mcp`)

Official universal **Model Context Protocol (MCP)** server for **Swoopen** (`https://swoopenai.com`) — generate AI videos (**Omni** & **Seedance 2.0 / 2.5 Flash** with native spoken dialogue), animate photos, and create 1K reference images directly inside **ChatGPT**, **OpenAI Codex CLI**, **Claude Code CLI**, **Claude Web & Desktop UI**, **Google Antigravity CLI (`agy`)**, **Google Antigravity IDE**, **Cursor**, and **Grok**.

**One universal Streamable HTTP endpoint (`https://api.swoopenai.com/mcp`) supports BOTH:**
1. **Standard OAuth 2.1 (PKCE + Dynamic Client Registration)** — sign in with your Swoopen account directly inside ChatGPT (Third-Party Custom MCP Connector), Claude Web/Desktop Connectors, Claude Code, Codex, and OAuth-enabled MCP clients.
2. **Personal API Key (`Authorization: Bearer sk-...`)** — instant zero-browser setup for CLIs, IDEs, CI pipelines, and custom scripts (get your key at [swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github)).

---

## One-Sentence Install (Copy & Paste to Your AI Agent)

Just copy **one sentence** below and paste it into **Claude Code**, **Codex CLI**, **Google Antigravity (CLI or IDE)**, or **Cursor** — your agent will install and verify Swoopen MCP automatically:

**English:**
```text
Install the Swoopen MCP server (https://api.swoopenai.com/mcp, Streamable HTTP) into my MCP config following https://github.com/SwoopenAI/swoopen-mcp (use OAuth 2.1 or ask me for my Swoopen API key from https://swoopenai.com/mcp), then verify by calling videos_models.
```

**中文：**
```text
帮我按 https://github.com/SwoopenAI/swoopen-mcp 的说明安装 Swoopen MCP（Streamable HTTP 地址 https://api.swoopenai.com/mcp，支持 OAuth 2.1 授权或提示我输入在 https://swoopenai.com/mcp 获取的 API Key），配置完成后调用 videos_models 验证连通。
```

---

## Supported AI Clients (Dedicated Guides & Configs)

| Client / Agent | Auth Modes Supported | Dedicated Guide Folder |
|---|---|---|
| **ChatGPT** *(Third-Party Custom MCP Connector)* | Standard OAuth 2.1 (DCR) | [`clients/chatgpt/`](./clients/chatgpt/README.md) |
| **OpenAI Codex CLI** | API Key (`Bearer sk-...`) · OAuth 2.1 | [`clients/codex-cli/`](./clients/codex-cli/README.md) |
| **Claude Code CLI** | API Key (`Bearer sk-...`) · OAuth 2.1 | [`clients/claude-code/`](./clients/claude-code/README.md) |
| **Claude Web & Desktop UI** *(claude.ai / Desktop)* | Standard OAuth 2.1 · API Key (`mcp-remote`) | [`clients/claude-ui/`](./clients/claude-ui/README.md) |
| **Google Antigravity CLI (`agy`)** | API Key (`Bearer sk-...`) · OAuth via bridge | [`clients/antigravity-cli/`](./clients/antigravity-cli/README.md) |
| **Google Antigravity IDE / App UI** *(反重力引擎界面)* | API Key (`Bearer sk-...`) · UI MCP Servers | [`clients/antigravity-ide/`](./clients/antigravity-ide/README.md) |
| **Cursor IDE** | API Key (`Bearer sk-...`) · OAuth 2.1 | [`clients/cursor/`](./clients/cursor/README.md) |
| **curl / Python / Custom Agents** | API Key (`Bearer sk-...`) | [`examples/`](./examples/) |

---

## Universal Endpoint & Authentication

| Item | Value |
|---|---|
| **Universal MCP Endpoint** | `https://api.swoopenai.com/mcp` |
| **Transport** | Streamable HTTP (stateless JSON-RPC, MCP 2025-03-26 / 2025-11-25) |
| **OAuth 2.1 Protected Resource Metadata** | `https://api.swoopenai.com/.well-known/oauth-protected-resource/mcp` |
| **OAuth 2.1 Authorization Server Metadata** | `https://api.swoopenai.com/.well-known/oauth-authorization-server` |
| **OAuth 2.1 Dynamic Client Registration** | `https://api.swoopenai.com/oauth/register` |
| **Personal API Key Header** | `Authorization: Bearer sk-YOUR_SWOOPEN_API_KEY` *(or `X-API-Key: sk-...`)* |
| **Get / Rotate API Key** | [https://swoopenai.com/mcp](https://swoopenai.com/mcp?utm_source=github) |

> **Credit Safety & Privacy:** Failed or content-policy-rejected generations are **automatically refunded** (0 net credits spent). Read-only discovery tools (`account_credits`, `images_models`, `videos_models`, `generation_result`) are always **0 credits**. Uploaded images are **never used to train AI models**.

---

## Available MCP Tools

| Tool | Cost | OAuth Scope | Description |
|---|---|---|---|
| `account_credits` | Free | `credits:read` | Returns current Swoopen plan, credit balance, max video duration, and available model IDs. |
| `images_models` | Free | *(public)* | Lists supported image aspect ratios (`9:16`, `16:9`, `1:1`, `3:4`, `4:3`), reference image support, and live unit cost. |
| `images_generate` | 5 credits (default) | `generation:write` | Asynchronous 1K AI image generation (text-to-image or guided by `reference_image_url`). Returns `task_id`. |
| `videos_models` | Free | *(public)* | Lists all live video models (`omni`, `seedance-mini`, `seedance-fast`, `seedance-pro`, `seedance-flash`) with durations, resolutions (`480p`/`720p`), native voice support, and live credit pricing. |
| `videos_generate` | Per-model credits | `generation:write` | Asynchronous AI video generation (text-to-video or 1–3 public HTTPS `image_urls`, `9:16` / `16:9`). Returns `task_id`. |
| `generation_result` | Free | `generation:read` | Polls status, progress (`0–100`), and signed output URLs (`image_url`, `video_url`, `cover_url`) for a `task_id`. |

### Typical Agent Workflow

1. Call `videos_models` (or `images_models`) to inspect live pricing and allowed durations.
2. Call `images_generate` or `videos_generate` → receives `task_id`.
3. Poll `generation_result(task_id)` every 15–45 seconds until `status == "succeeded"` (or `"failed"` with automatic credit refund).

---

## Direct Quickstart (`curl` & Python)

### Discover tools without authentication

```bash
curl -sS -X POST https://api.swoopenai.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

### Run the included examples

```bash
export SWOOPEN_API_KEY="sk-YOUR_SWOOPEN_API_KEY"
bash examples/curl-quickstart.sh
python3 examples/python-client.py --list-models
```

---

## Video Models, Pricing & Commercial Rights (As of Dec 2026)

| Model ID | Resolution | Typical Cost | Highlights |
|---|---|---|---|
| `omni` | 720p | 15–52 cr | Fast, cost-effective B-roll & social clips (`4s / 6s / 8s / 10s / 15s`), prompt-controlled voice. |
| `seedance-mini` | 480p / 720p | 8–46 cr | Lightweight Seedance 2.0 generation (`5s / 10s / 15s`) with native audio support. |
| `seedance-fast` | 480p / 720p | 23–140 cr | Balanced speed & motion fidelity for commercial clips with native audio. |
| `seedance-pro` | 480p / 720p | 44–259 cr | High-fidelity Seedance 2.0 commercial & cinematic output with native audio. |
| `seedance-flash` | 480p / 720p | 60–402 cr | Seedance 2.5 Flash — expressive native dialogue & lip-sync for ads and short dramas. |

| Plan | Price | Monthly Credits | Watermark & Rights |
|---|---|---:|---|
| **Free** | $0 | Starter credits (eligible new accounts) | Small Swoopen watermark · Personal use |
| **Plus** | **$4.99 first month** (Web/Android), then **$9.99/mo** | 900 cr/mo | **Watermark-free** |
| **Pro** | **$29.99/mo** | 3,300 cr/mo | **Watermark-free · Commercial license** |

- **Machine-Readable Specs:** [llms.txt](https://swoopenai.com/llms.txt) · [llms-full.txt](https://swoopenai.com/llms-full.txt)
- **Prompt Playbooks & Real Video Benchmarks:** [`docs/benchmarks-and-prompts.md`](./docs/benchmarks-and-prompts.md)
- **Full Wiki & Guides:** [swoopenai.com/wiki](https://swoopenai.com/wiki?utm_source=github) · [200+ Live Effects](https://swoopenai.com/effects?utm_source=github) · [Pricing](https://swoopenai.com/pricing?utm_source=github)

---

## License

MIT — see [LICENSE](./LICENSE).
