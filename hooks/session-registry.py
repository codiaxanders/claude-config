#!/usr/bin/env python3
"""Record session starts and ends in ~/.claude/session-registry.jsonl.

Run as a SessionStart and SessionEnd hook. cs-list reads the file to
tell sessions that were ended on purpose from sessions that died with a
reboot or a dropped connection. The file is local to each host.
"""

import json
import os
import socket
import sys
import time

REGISTRY = os.path.expanduser("~/.claude/session-registry.jsonl")


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    event = data.get("hook_event_name")
    if event not in ("SessionStart", "SessionEnd"):
        return
    cwd = data.get("cwd") or os.getcwd()
    host = socket.gethostname().split(".")[0]
    entry = {
        "ts": int(time.time()),
        "event": "start" if event == "SessionStart" else "end",
        "host": host,
        "cwd": cwd,
        "name": os.environ.get("CC_SESSION_NAME")
        or f"{host}_{os.path.basename(cwd.rstrip('/'))}",
        "session_id": data.get("session_id"),
        "transcript": data.get("transcript_path"),
        "why": data.get("source") or data.get("reason"),
    }
    with open(REGISTRY, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
