#!/usr/bin/env python3
"""HussHuss Web launcher.

Serves the dab-tracker page (index.html) on localhost and opens it in your
browser. Camera access works on localhost (a secure context) in Chrome,
Edge and Firefox. No dependencies beyond the Python standard library.
"""

import argparse
import http.server
import os
import socketserver
import sys
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="husshuss",
        description="Run the HussHuss dab tracker locally and open it in your browser.",
    )
    parser.add_argument("--port", type=int, default=8000, help="port to serve on (default 8000)")
    parser.add_argument("--host", default="127.0.0.1", help="host to bind (default 127.0.0.1)")
    parser.add_argument("--no-open", action="store_true", help="do not open a browser window")
    args = parser.parse_args(argv)

    candidates = [
        HERE,
        os.path.join(sys.prefix, "share", "husshuss-web"),
        os.path.join(os.path.expanduser("~"), ".local", "share", "husshuss-web"),
        os.getcwd(),
    ]
    root = next((d for d in candidates if os.path.isfile(os.path.join(d, "index.html"))), None)
    if root is None:
        print("index.html not found — run from the repo folder, or reinstall.", file=sys.stderr)
        return 1

    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(*a, directory=root, **kw)
    socketserver.TCPServer.allow_reuse_address = True
    try:
        server = socketserver.TCPServer((args.host, args.port), handler)
    except OSError as exc:
        print(f"Could not bind {args.host}:{args.port} — {exc}", file=sys.stderr)
        print("Try another port, e.g. husshuss --port 8123", file=sys.stderr)
        return 1

    url = f"http://{args.host}:{args.port}/"
    print(f"HussHuss dab tracker running at {url}")
    print("Tap Start camera in the page, allow the front camera, and dab. Ctrl+C to stop.")
    if not args.no_open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. HUSS!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
