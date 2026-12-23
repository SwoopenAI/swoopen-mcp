# Swoopen AI Video Prompt Playbooks & Production Benchmarks (Dec 2026)

This reference documents reproducible prompt structures, model trade-offs, and verified production outputs built with **Swoopen** (`https://swoopenai.com`) and the **Swoopen MCP Server** (`https://api.swoopenai.com/mcp`).

All pricing, resolution, and credit figures are verified as of **December 2026** against [`https://swoopenai.com/llms-full.txt`](https://swoopenai.com/llms-full.txt).

---

## 1. Benchmark A — 1 Product Photo → 16s 9:16 E-Commerce Commercial

- **Use Case:** Amazon / Shopify / TikTok Shop sellers turning a single white-background or studio product photo into a watermark-free vertical commercial without distorting product geometry.
- **Workflow:** Swoopen Film Studio (Product Ad Mode) — 1 reference photo → 4 conversion beats → keyframe approval (5 cr/frame) → Omni 720p video shots → stitched MP4 with burned promo subtitles.
- **Verified Output (Playable MP4):** [`studio_ffdef2c7-e746-4811-b90b-c2c0c3caec14_59f422e2.mp4`](https://cdn.swoopenai.com/admin/wiki-showcase/studio_ffdef2c7-e746-4811-b90b-c2c0c3caec14_59f422e2.mp4)
- **Specs:** `9:16` Vertical · `720p` · `16s` (4 × 4s beats) · Omni Video Engine · 1-Photo Product Lock.

### Reproducible 4-Beat Prompt Structure

| Beat | Duration | Shot Goal | Prompt Recipe Pattern |
|---|---:|---|---|
| **1. Pain-Point Hook** | 4s | Establish the "before" frustration | *Dusk wide shot of a dim suburban driveway with an aging, flickering pillar lamp, moody cool shadows, slow handheld push-in, photorealistic commercial cinematography.* |
| **2. Hero Reveal** | 4s | Showcase exact product geometry & finish | *Slow 25-degree macro arc around the matte-black modern pillar lamp from the reference photo, warm 3000K glow turning on softly, crisp aluminum bevels preserved exactly, shallow depth of field.* |
| **3. Durability Proof** | 4s | Demonstrate key feature in action | *Tight close-up of rain droplets beading and sliding off the lit matte-black outdoor lamp housing at night, warm light refracting through raindrops, exact lamp silhouette locked.* |
| **4. Lifestyle CTA** | 4s | Payoff & conversion frame | *Wide architectural pull-back revealing an illuminated luxury villa patio lined with matching warm pillar lamps at twilight, clean space in lower third for CTA caption.* |

> **Practical Tip:** Generate and approve keyframes first (`images_generate`, 5 credits each) before submitting video jobs. Catching framing issues at the keyframe stage avoids wasting 15–52 credits on video rerolls.

---

## 2. Benchmark B — Script → 60s 16:9 Multi-Shot AI Short Drama

- **Use Case:** Faceless YouTube storytellers and AI short-drama creators needing consistent protagonists, wardrobe, and environments across multiple shots with native spoken dialogue.
- **Workflow:** Swoopen Film Studio (Short Drama Mode) — script auto-split into episodes → Character & Scene Asset sheets locked → Seedance 2.5 Flash shots with dialogue cues → stitched 60s MP4 with cinema subtitles.
- **Verified Output (Playable MP4):** [`studio_2a929aab-224a-459e-9aca-f290554634dc_a5b024f6.mp4`](https://cdn.swoopenai.com/admin/wiki-showcase/studio_2a929aab-224a-459e-9aca-f290554634dc_a5b024f6.mp4)
- **Specs:** `16:9` Cinema · `720p` · `9 shots / 60s` episode · Seedance 2.5 Flash · Character & Scene Asset Lock · Native Dialogue & Subtitles.

---

## 3. Model Selection Matrix (Live as of Dec 2026)

| Model | Best For | Resolution | Duration | Native Voice | Credit Range |
|---|---|---|---:|---|---:|
| **`omni`** | Fast social B-roll, product reveals, budget iteration | 720p | 4 / 6 / 8 / 10 / 15s | Prompt-controlled | 15–52 cr |
| **`seedance-mini`** | Lowest-cost drafts & rapid motion tests | 480p / 720p | 5 / 10 / 15s | Native audio | 8–46 cr |
| **`seedance-fast`** | Everyday Reels/TikTok clips & commercial beats | 480p / 720p | 5 / 10 / 15s | Native audio | 23–140 cr |
| **`seedance-pro`** | Hero shots requiring stronger physics & lighting | 480p / 720p | 5 / 10 / 15s | Native audio | 44–259 cr |
| **`seedance-flash`** | Dialogue scenes, lip-sync, expressive characters | 480p / 720p | 5–30s | Native dialogue & lip-sync | 60–402 cr |

- **Watermark Policy:** Free tier includes a small Swoopen watermark (personal use). Both **Plus** ($4.99 first month on Web/Android, then $9.99/mo, 900 cr) and **Pro** ($29.99/mo, 3,300 cr, commercial license) export **watermark-free**.
- **Failure Protection:** Any failed or policy-rejected generation automatically refunds credits (`0` net credits charged).

---

## 4. Copy-Paste MCP Agent Prompts

Once connected to `https://api.swoopenai.com/mcp` (Claude Code / Cursor / Codex / Antigravity) or `https://api.swoopenai.com/gptmcp` (ChatGPT), use prompts like these:

### Recipe 1 — Cost-Checked Product Keyframe + Video Pipeline
> "Check my Swoopen credits (`account_credits`) and list live video models (`videos_models`). Then generate a 9:16 1K studio hero image of a frosted glass vitamin-C serum bottle on wet travertine stone (`images_generate`). Wait for it to finish, show me the image URL, and wait for my approval before animating it into a 5s 720p `omni` clip."

### Recipe 2 — Image-to-Video Animation from an Existing Public Product URL
> "Use Swoopen `videos_generate` with `omni` (720p, 9:16, 6s) and image URL `<YOUR_PUBLIC_IMAGE_URL>`. Prompt: slow 20-degree orbit around the product under soft golden-hour studio lighting, subtle natural steam rising in the background, keep product label sharp and undistorted. Poll `generation_result` until done and return the final video URL."

### Recipe 3 — Native-Voice Dialogue Clip (`seedance-flash`)
> "Check `videos_models` pricing for `seedance-flash` at 720p, 10s, 16:9. Generate a cinematic medium close-up of a young founder sitting in a warmly lit workshop, looking at the camera and saying calmly: 'We built this from one sketch and three failed prototypes.' Poll until complete."

---

## Further Reading

- Full Wiki Knowledge Base: [https://swoopenai.com/wiki?utm_source=github](https://swoopenai.com/wiki?utm_source=github)
- Live Pricing & Credits: [https://swoopenai.com/pricing?utm_source=github](https://swoopenai.com/pricing?utm_source=github)
- Plain-Text LLM Digest: [https://swoopenai.com/llms-full.txt](https://swoopenai.com/llms-full.txt)
