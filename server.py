#!/usr/bin/env python3
"""Serve the Protocols page (and save logs.json).

  python3 server.py          # port 8000
  python3 server.py 8080     # another port
  open http://127.0.0.1:8000

Whatever is already listening on the port is stopped first.
"""
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs.json"
PORT = 8000


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        path = self.path.split("?")[0].rstrip("/") or "/"
        if path not in ("/logs.json", "/api/logs"):
            self.send_error(404, "POST only allowed for /logs.json")
            return
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON")
            return
        if not isinstance(data, list):
            self.send_error(400, "logs.json must be a list of rows")
            return
        LOGS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        body = b'{"ok":true}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def free_port(port: int) -> None:
    """Stop any process listening on the port: SIGTERM, then SIGKILL after 2 s."""
    try:
        out = subprocess.run(
            ["lsof", "-ti", f"tcp:{port}", "-sTCP:LISTEN"],
            capture_output=True, text=True, check=False,
        ).stdout
    except FileNotFoundError:
        return  # no lsof; binding will fail loudly if the port is taken
    pids = {int(p) for p in out.split()} - {os.getpid()}
    if not pids:
        return
    print(f"Port {port} in use by PID {', '.join(map(str, sorted(pids)))}; stopping it", flush=True)
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    deadline = time.time() + 2
    while pids and time.time() < deadline:
        time.sleep(0.1)
        for pid in list(pids):
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                pids.discard(pid)
    for pid in pids:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    time.sleep(0.2)


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    if not LOGS.exists():
        LOGS.write_text("[]\n", encoding="utf-8")
    free_port(port)
    ThreadingHTTPServer.allow_reuse_address = True
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Open http://127.0.0.1:{port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
