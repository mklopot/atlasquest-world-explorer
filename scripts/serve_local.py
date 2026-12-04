"""Local development server for AtlasQuest World Explorer."""

from __future__ import annotations

import argparse
import functools
import http.server
import socketserver
from pathlib import Path

WEB_DIR = Path(__file__).resolve().parent.parent / "web"


class CleanHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


class ReusableThreadingServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve AtlasQuest locally.")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--host", default="127.0.0.1")
    args = parser.parse_args()

    handler = functools.partial(CleanHandler, directory=str(WEB_DIR))
    with ReusableThreadingServer((args.host, args.port), handler) as httpd:
        print(f"AtlasQuest running at http://{args.host}:{args.port}/")
        print(f"Serving static files from: {WEB_DIR}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
