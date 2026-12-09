#!/usr/bin/env bash
# Quickstart demo for the SwoopenAI MCP Streamable HTTP endpoint (https://api.swoopenai.com/mcp).
# Get your API key at https://swoopenai.com/mcp
set -euo pipefail

ENDPOINT="${SWOOPEN_MCP_ENDPOINT:-https://api.swoopenai.com/mcp}"
API_KEY="${SWOOPEN_API_KEY:-}"

echo "1) Listing available MCP tools (free, no key needed)..."
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 -m json.tool

echo
echo "2) Listing live video models & pricing (free)..."
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"videos_models","arguments":{}}}' | python3 -m json.tool

if [[ -n "$API_KEY" ]]; then
  echo
  echo "3) Checking account credit balance..."
  curl -sS -X POST "$ENDPOINT" \
    -H "Content-Type: application/json" \
    -H "Accept: application/json, text/event-stream" \
    -H "Authorization: Bearer ${API_KEY}" \
    -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"account_credits","arguments":{}}}' | python3 -m json.tool
else
  echo
  echo "Tip: export SWOOPEN_API_KEY='sk-...' (from https://swoopenai.com/mcp) to check credits and generate images/videos."
fi
