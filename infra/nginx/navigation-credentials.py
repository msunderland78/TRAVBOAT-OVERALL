#!/usr/bin/env python3
"""Hand an NGINX-verified Basic login to noVNC over an owner-only Unix socket.

This is not an authentication server: NGINX must validate the full password and
overwrite X-Navigation-User with $remote_user before forwarding Authorization.
No password file is read or written. Legacy mode returns eight characters;
Plain mode returns the full login for the verified primary TLS bridge. Responses
are non-cacheable and settings remain in browser memory only.
"""

import base64
import binascii
from http.server import BaseHTTPRequestHandler
import json
import os
from pathlib import Path
import socket
from socketserver import UnixStreamServer
import sys


def mandatory_settings(authorization, verified_user, auth_mode="vnc"):
    """Reject malformed/unverified proxy requests without echoing their contents."""
    if not authorization or len(authorization) > 4096 or not verified_user:
        raise ValueError("Invalid proxy credentials")
    scheme, separator, encoded = authorization.partition(" ")
    if not separator or scheme.lower() != "basic":
        raise ValueError("Invalid proxy credentials")
    try:
        decoded = base64.b64decode(encoded, validate=True).decode("ascii")
    except (ValueError, UnicodeError, binascii.Error):
        raise ValueError("Invalid proxy credentials") from None
    username, separator, password = decoded.partition(":")
    if (not separator or not username or username != verified_user or not password
            or any(ord(char) < 32 or ord(char) == 127 for char in decoded)):
        raise ValueError("Invalid proxy credentials")
    # Pin the destination: URL/local-storage overrides must never send the
    # automatically supplied credential to another WebSocket server.
    settings = {"host": "", "port": "", "encrypt": True,
                "path": "websockify", "repeaterID": ""}
    if auth_mode == "plain":
        settings.update(username=username, password=password)
    elif auth_mode == "vnc":
        settings["password"] = password[:8]
    else:
        raise ValueError("Invalid authentication mode")
    return settings


class Handler(BaseHTTPRequestHandler):
    server_version = "Navigation"
    sys_version = ""

    def setup(self):
        self.request.settimeout(5)
        super().setup()

    def log_message(self, *_args):
        pass  # Never log request targets, headers or credentials.

    def respond(self, status, payload=None):
        body = b"" if payload is None else json.dumps(payload).encode("ascii")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Pragma", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        if self.path != "/mandatory.json":
            self.respond(404)
            return
        authorizations = self.headers.get_all("Authorization", [])
        users = self.headers.get_all("X-Navigation-User", [])
        if len(authorizations) != 1 or len(users) != 1:
            self.respond(403)
            return
        try:
            settings = mandatory_settings(authorizations[0], users[0],
                                          getattr(self.server, "auth_mode", "vnc"))
        except ValueError:
            self.respond(403)
            return
        self.respond(200, settings)

    def send_error(self, code, message=None, explain=None):
        # BaseHTTPRequestHandler otherwise embeds unsupported method text in HTML.
        self.respond(code)


class Server(UnixStreamServer):
    def handle_error(self, request, client_address):
        print("Navigation credential request failed", file=sys.stderr)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: navigation-credentials.py SOCKET")
    path = Path(sys.argv[1])
    auth_mode = os.environ.get("NAV_BROWSER_AUTH", "vnc")
    if auth_mode not in {"vnc", "plain"}:
        raise SystemExit("Invalid authentication mode")
    os.umask(0o077)
    # The systemd RuntimeDirectory is owner-only and contains no other files.
    path.unlink(missing_ok=True)
    with Server(str(path), Handler) as server:
        server.auth_mode = auth_mode
        path.chmod(0o600)
        address = os.environ.get("NOTIFY_SOCKET")
        if address:
            if address.startswith("@"):
                address = "\0" + address[1:]
            with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as notify:
                notify.connect(address)
                notify.sendall(b"READY=1")
        server.serve_forever()


if __name__ == "__main__":
    main()
