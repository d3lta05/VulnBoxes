#!/usr/bin/env python3
"""
dnsadmin - tiny HTTP helper for reloading/flushing BIND zones.
Installed "temporarily" by a contractor in 2019. Still running. As root.
Only listens on localhost, so it's safe, right?

INTENTIONALLY VULNERABLE: the zone parameter is passed to a shell.
"""
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

HOST, PORT = "127.0.0.1", 8053


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

    def do_GET(self):
        url = urlparse(self.path)
        qs = parse_qs(url.query)
        if url.path == "/":
            self._send(200, "dnsadmin v0.3\nendpoints: /status  /reload?zone=<zone>\n")
        elif url.path == "/status":
            out = subprocess.run("rndc status", shell=True, capture_output=True, text=True)
            self._send(200, out.stdout + out.stderr)
        elif url.path == "/reload":
            zone = qs.get("zone", ["pinecrest.local"])[0]
            out = subprocess.run(f"rndc reload {zone}", shell=True,
                                 capture_output=True, text=True, timeout=15)
            self._send(200, out.stdout + out.stderr)
        else:
            self._send(404, "not found\n")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer((HOST, PORT), Handler).serve_forever()
