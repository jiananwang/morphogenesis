#!/usr/bin/env python3
"""Minimal selectable DeepSeek chat client. Sending a prompt incurs API usage."""
import argparse
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
CONFIGS = HERE / "configs"

def load_config(name):
    allowed = {"deepseek-flash.json", "deepseek-v4-pro.json"}
    if name not in allowed:
        raise SystemExit(f"Unknown config {name!r}. Choose one of: {', '.join(sorted(allowed))}")
    config = json.loads((CONFIGS / name).read_text())
    if config.get("provider") != "deepseek":
        raise SystemExit("Unsupported provider")
    return config

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="deepseek-flash.json", help="Config file, defaults to DeepSeek Flash")
    parser.add_argument("--show-config", action="store_true", help="Show resolved non-secret configuration without calling the API")
    parser.add_argument("prompt", nargs="?", help="Prompt text; otherwise read from stdin")
    args = parser.parse_args()
    cfg = load_config(args.config)
    if args.show_config:
        print(json.dumps(cfg, indent=2))
        return
    prompt = args.prompt if args.prompt is not None else sys.stdin.read()
    if not prompt.strip():
        raise SystemExit("Provide a prompt argument or stdin text")
    key = os.environ.get(cfg["api_key_env"], "").strip()
    if not key:
        raise SystemExit(f"Missing environment variable {cfg['api_key_env']}")
    body = json.dumps({"model": cfg["model"], "messages": [{"role": "user", "content": prompt}]}).encode()
    req = Request(cfg["base_url"].rstrip("/") + cfg["endpoint"], data=body,
                  headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"}, method="POST")
    with urlopen(req, timeout=300) as response:
        raw = json.load(response)
    print(json.dumps({"config": cfg["name"], "model": raw.get("model"),
                      "usage": raw.get("usage"), "response_id": raw.get("id"),
                      "text": raw["choices"][0]["message"]["content"]}, ensure_ascii=False))

if __name__ == "__main__":
    main()
