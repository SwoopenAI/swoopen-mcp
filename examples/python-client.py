#!/usr/bin/env python3
"""Zero-dependency Python client example for the SwoopenAI MCP Server.

Docs: https://swoopenai.com/mcp
Wiki: https://swoopenai.com/wiki

Usage:
  python3 examples/python-client.py --list-models
  SWOOPEN_API_KEY=sk-... python3 examples/python-client.py --credits
  SWOOPEN_API_KEY=sk-... python3 examples/python-client.py --image "Cyberpunk ramen stall in Tokyo rain, 35mm film"
  SWOOPEN_API_KEY=sk-... python3 examples/python-client.py --video "Slow push-in on steaming espresso crema" --model omni --duration 4
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any

ENDPOINT = os.environ.get("SWOOPEN_MCP_ENDPOINT", "https://api.swoopenai.com/mcp")


def mcp_call(method: str, params: dict[str, Any] | None = None, api_key: str = "") -> dict[str, Any]:
    payload: dict[str, Any] = {"jsonrpc": "2.0", "id": int(time.time() * 1000), "method": method}
    if params is not None:
        payload["params"] = params

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "swoopen-mcp-client/1.0",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        sys.exit(f"HTTP {exc.code}: {body}")


def call_tool(name: str, arguments: dict[str, Any], api_key: str = "") -> dict[str, Any]:
    res = mcp_call("tools/call", {"name": name, "arguments": arguments}, api_key=api_key)
    content = (res.get("result") or {}).get("content") or []
    for item in content:
        if item.get("type") == "text":
            try:
                return json.loads(item["text"])
            except json.JSONDecodeError:
                return {"raw": item["text"]}
    return res


def poll_result(task_id: str, api_key: str, interval: int = 15, timeout_sec: int = 300) -> dict[str, Any]:
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        data = call_tool("generation_result", {"task_id": task_id}, api_key=api_key)
        status = data.get("status")
        progress = data.get("progress")
        print(f"  status={status} progress={progress}%", flush=True)
        if status in ("succeeded", "failed", "rejected", "cancelled"):
            return data
        time.sleep(interval)
    sys.exit(f"Timed out waiting for task {task_id}")


def main() -> None:
    parser = argparse.ArgumentParser(description="SwoopenAI MCP Python quickstart client")
    parser.add_argument("--list-models", action="store_true", help="List available video & image models (free)")
    parser.add_argument("--credits", action="store_true", help="Check account credit balance (free)")
    parser.add_argument("--image", help="Generate a 1K AI image from prompt")
    parser.add_argument("--video", help="Generate an AI video from prompt")
    parser.add_argument("--model", default="omni", help="Video model (omni, seedance-mini, seedance-fast, seedance-pro, seedance-flash)")
    parser.add_argument("--duration", type=int, default=None, help="Video duration in seconds")
    parser.add_argument("--aspect-ratio", default="9:16", help="Aspect ratio (e.g. 9:16, 16:9)")
    parser.add_argument("--image-url", action="append", default=[], help="Optional public HTTPS reference image URL")
    args = parser.parse_args()

    api_key = os.environ.get("SWOOPEN_API_KEY", "").strip()

    if args.list_models:
        print("=== Image Models ===")
        print(json.dumps(call_tool("images_models", {}, api_key=api_key), indent=2))
        print("\n=== Video Models ===")
        print(json.dumps(call_tool("videos_models", {}, api_key=api_key), indent=2))
        return

    if not api_key:
        sys.exit("Please set SWOOPEN_API_KEY (copy your key at https://swoopenai.com/mcp)")

    if args.credits:
        print(json.dumps(call_tool("account_credits", {}, api_key=api_key), indent=2))
        return

    if args.image:
        payload: dict[str, Any] = {"prompt": args.image, "aspect_ratio": args.aspect_ratio}
        if args.image_url:
            payload["reference_image_url"] = args.image_url[0]
        submitted = call_tool("images_generate", payload, api_key=api_key)
        print("Submitted:", json.dumps(submitted, indent=2))
        if submitted.get("task_id"):
            final = poll_result(submitted["task_id"], api_key=api_key, interval=10, timeout_sec=180)
            print("Final:", json.dumps(final, indent=2))
        return

    if args.video:
        payload = {
            "prompt": args.video,
            "model": args.model,
            "aspect_ratio": args.aspect_ratio,
        }
        if args.duration is not None:
            payload["duration"] = args.duration
        if args.image_url:
            payload["image_urls"] = args.image_url[:3]
        submitted = call_tool("videos_generate", payload, api_key=api_key)
        print("Submitted:", json.dumps(submitted, indent=2))
        if submitted.get("task_id"):
            final = poll_result(submitted["task_id"], api_key=api_key, interval=20, timeout_sec=360)
            print("Final:", json.dumps(final, indent=2))
        return

    parser.print_help()


if __name__ == "__main__":
    main()
