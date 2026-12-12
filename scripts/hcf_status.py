#!/usr/bin/env python3
"""Thin stdlib-only CLI client for hcf-status-service.

Environment variables (read from OS env first, then fallback to local `.env` or `~/.config/hcf/status.env`):
  HCF_STATUS_URL    Base URL (default: https://hcf-status-service.evenstar.workers.dev)
  HCF_STATUS_TOKEN  Shared Bearer token (required for claim/renew/release/event)

Examples:
  python scripts/hcf_status.py status
  python scripts/hcf_status.py claim --scope repo:lean-formalizations/issue:2 --repo lean-formalizations --agent codex-1 --issue 2 --branch agent/lean/2-cofinality --summary "Quillen A"
  python scripts/hcf_status.py renew --id <lease-id> --agent codex-1 --summary "lake build green"
  python scripts/hcf_status.py release --id <lease-id>
  python scripts/hcf_status.py event --actor codex-1 --repo lean-formalizations --message "Opened PR #2"
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

DEFAULT_URL = "https://hcf-status-service.evenstar.workers.dev"
REPO_ROOT = Path(__file__).resolve().parent.parent


def _parse_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    try:
        for raw_line in path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export "):].strip()
            if "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
                val = val[1:-1]
            if key:
                values[key] = val
    except OSError:
        return values
    return values


def load_setting(name: str, default: str = "") -> str:
    direct = os.environ.get(name, "").strip()
    if direct:
        return direct
    candidates = [
        Path.cwd() / ".env",
        REPO_ROOT / ".env",
        Path.home() / ".config" / "hcf" / "status.env",
    ]
    seen: set[Path] = set()
    for path in candidates:
        try:
            resolved = path.resolve()
        except OSError:
            resolved = path
        if resolved in seen:
            continue
        seen.add(resolved)
        val = _parse_env_file(path).get(name, "").strip()
        if val:
            return val
    return default


def request_json(method: str, path: str, body: dict | None = None, auth: bool = False) -> tuple[int, dict]:
    base = load_setting("HCF_STATUS_URL", DEFAULT_URL).rstrip("/")
    url = f"{base}{path}"
    headers = {
        "Accept": "application/json",
        "User-Agent": "hcf-status-cli/0.1",
    }
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if auth:
        token = load_setting("HCF_STATUS_TOKEN")
        if not token:
            print(
                "ERROR: HCF_STATUS_TOKEN is required for write calls "
                "(set env var or place HCF_STATUS_TOKEN=... in .env or ~/.config/hcf/status.env).",
                file=sys.stderr,
            )
            raise SystemExit(2)
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = {"raw": raw}
        return err.code, parsed


def main() -> int:
    parser = argparse.ArgumentParser(description="CLI for hcf-status-service")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Fetch live Organization status, active leases, and recent events")

    p_claim = sub.add_parser("claim", help="Atomically acquire or renew a work lease")
    p_claim.add_argument("--scope", required=True, help="Unique lock key, e.g. repo:lean-formalizations/issue:2")
    p_claim.add_argument("--repo", required=True, help="Target Org repository name")
    p_claim.add_argument("--agent", required=True, help="Agent/session identifier")
    p_claim.add_argument("--issue", type=int, default=None)
    p_claim.add_argument("--branch", default=None)
    p_claim.add_argument("--summary", default=None)
    p_claim.add_argument("--ttl", type=int, default=14400, help="Lease TTL in seconds (default 14400)")

    p_renew = sub.add_parser("renew", help="Heartbeat/extend an active lease")
    p_renew.add_argument("--id", required=True)
    p_renew.add_argument("--agent", required=True)
    p_renew.add_argument("--branch", default=None)
    p_renew.add_argument("--summary", default=None)
    p_renew.add_argument("--ttl", type=int, default=14400)

    p_rel = sub.add_parser("release", help="Release an active lease")
    p_rel.add_argument("--id", required=True)

    p_ev = sub.add_parser("event", help="Post a short handover/status event")
    p_ev.add_argument("--actor", required=True)
    p_ev.add_argument("--message", required=True)
    p_ev.add_argument("--repo", default=None)
    p_ev.add_argument("--kind", default="agent.note")
    p_ev.add_argument("--sha", default=None)
    p_ev.add_argument("--url", default=None)

    args = parser.parse_args()

    if args.cmd == "status":
        code, payload = request_json("GET", "/status")
    elif args.cmd == "claim":
        body = {
            "scope": args.scope,
            "repo": args.repo,
            "agentId": args.agent,
            "ttlSeconds": args.ttl,
        }
        if args.issue is not None:
            body["issue"] = args.issue
        if args.branch:
            body["branch"] = args.branch
        if args.summary:
            body["summary"] = args.summary
        code, payload = request_json("POST", "/lease", body=body, auth=True)
    elif args.cmd == "renew":
        body = {"agentId": args.agent, "ttlSeconds": args.ttl}
        if args.branch:
            body["branch"] = args.branch
        if args.summary:
            body["summary"] = args.summary
        code, payload = request_json("PATCH", f"/lease/{args.id}", body=body, auth=True)
    elif args.cmd == "release":
        code, payload = request_json("DELETE", f"/lease/{args.id}", auth=True)
    elif args.cmd == "event":
        body = {"actor": args.actor, "message": args.message, "kind": args.kind}
        if args.repo:
            body["repo"] = args.repo
        if args.sha:
            body["sha"] = args.sha
        if args.url:
            body["url"] = args.url
        code, payload = request_json("POST", "/event", body=body, auth=True)
    else:
        return 2

    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if 200 <= code < 300 else 1


if __name__ == "__main__":
    raise SystemExit(main())
