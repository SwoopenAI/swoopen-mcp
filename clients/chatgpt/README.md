# Connect Swoopen MCP to ChatGPT (Third-Party Custom MCP Connector)

ChatGPT supports adding **third-party remote MCP servers** directly in Settings via **Standard OAuth 2.1 (Dynamic Client Registration)**. No official store approval or local binary is required.

## One-Sentence Test Prompt (After Connecting)

```text
Use the Swoopen MCP connector to check my account credits, list live video models, and generate a 5s 9:16 720p Omni video of a golden sunset over calm ocean waves.
```

---

## Setup Steps (Standard OAuth 2.1 — Recommended)

1. Open **ChatGPT** (`chatgpt.com`) → **Settings** → **Apps & Connectors** (enable **Developer mode** under Advanced settings if you don't see custom connectors yet).
2. Click **Create** / **Add Custom MCP Server**.
3. Fill in:
   - **Name:** `Swoopen`
   - **MCP Server URL:**
     ```text
     https://api.swoopenai.com/mcp
     ```
   - **Authentication:** `OAuth` *(ChatGPT automatically discovers `/.well-known/oauth-protected-resource/mcp`, `/.well-known/oauth-authorization-server`, and registers via `/oauth/register` with PKCE S256)*
4. Click **Create** → sign in with your Swoopen email OTP or Google account on the OAuth consent page.
5. Start a new chat, enable the **Swoopen** connector, and ask ChatGPT to check `videos_models` or generate a video/image!

> **Note:** Legacy endpoint `https://api.swoopenai.com/gptmcp` also remains active for backwards compatibility, while `https://api.swoopenai.com/mcp` is the recommended universal endpoint with full image + Omni + Seedance 2.0/2.5 Flash support.

See [`connector.json`](./connector.json) for the full schema reference.
