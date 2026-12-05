"""Exercise the Unix HTTP handoff with synthetic credentials only."""
import base64
from contextlib import redirect_stderr
import importlib.util
import io
import json
from pathlib import Path
import socket
import tempfile
import threading
import unittest

MODULE = Path(__file__).resolve().parents[1] / "infra/nginx/navigation-credentials.py"
spec = importlib.util.spec_from_file_location("handoff", MODULE)
handoff = importlib.util.module_from_spec(spec)
spec.loader.exec_module(handoff)


def basic(value):
    return "Basic " + base64.b64encode(value.encode()).decode()


class HandoffTest(unittest.TestCase):
    def test_plain_mode_preserves_full_login_and_destination(self):
        data = handoff.mandatory_settings(basic('bench:long-private-password'), 'bench', 'plain')
        self.assertEqual(data.pop('username'), 'bench')
        self.assertEqual(data.pop('password'), 'long-private-password')
        self.assertEqual(data, {"host": "", "port": "", "encrypt": True,
                                "path": "websockify", "repeaterID": ""})
        with self.assertRaises(ValueError):
            handoff.mandatory_settings(basic('bench:password'), 'bench', 'invalid')

    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory(dir="/tmp")
        cls.path = str(Path(cls.directory.name) / "handoff.sock")
        cls.server = handoff.Server(cls.path, handoff.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        cls.directory.cleanup()

    def request(self, headers=(), path="/mandatory.json", method="GET"):
        packet = f"{method} {path} HTTP/1.0\r\n" + "\r\n".join(headers) + "\r\n\r\n"
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
            client.settimeout(5)
            client.connect(self.path)
            client.sendall(packet.encode())
            data = b""
            while chunk := client.recv(65536):
                data += chunk
        head, body = data.split(b"\r\n\r\n", 1)
        return int(head.split()[1]), head, body

    def test_verified_login_minimizes_secret_and_pins_destination(self):
        status, headers, body = self.request([
            "Authorization: " + basic('bench:ab"cd\\ef-private-tail'),
            "X-Navigation-User: bench",
        ])
        self.assertEqual(status, 200)
        data = json.loads(body)
        self.assertEqual(data.pop("password"), 'ab"cd\\ef')
        self.assertNotIn(b"private-tail", body)
        self.assertEqual(data, {"host": "", "port": "", "encrypt": True,
                                "path": "websockify", "repeaterID": ""})
        self.assertIn(b"Cache-Control: no-store", headers)
        self.assertNotIn(b"Access-Control-Allow-Origin", headers)

    def test_rejects_unverified_malformed_and_duplicate_headers(self):
        cases = [[], ["Authorization: " + basic("bench:password")],
                 ["Authorization: Basic !!!!", "X-Navigation-User: bench"],
                 ["Authorization: " + basic("other:password"), "X-Navigation-User: bench"],
                 ["Authorization: " + basic("bench:"), "X-Navigation-User: bench"],
                 ["Authorization: " + basic("bench:pass\x00word"), "X-Navigation-User: bench"],
                 ["Authorization: " + basic("bench:pässword"), "X-Navigation-User: bench"],
                 ["Authorization: " + basic("bench:password"), "X-Navigation-User: bench",
                  "X-Navigation-User: bench"],
                 ["Authorization: " + basic("bench:password")]*2 + ["X-Navigation-User: bench"]]
        for headers in cases:
            with self.subTest(header_count=len(headers)):
                status, _, body = self.request(headers)
                self.assertEqual(status, 403)
                self.assertEqual(body, b"")

    def test_does_not_echo_or_log_request_content(self):
        output = io.StringIO()
        with redirect_stderr(output):
            for method, path, expected in [("GET", "/private-marker", 404),
                                           ("GET", "/mandatory.json?private-marker", 404),
                                           ("POST", "/mandatory.json", 501),
                                           ("private-marker", "/mandatory.json", 501)]:
                status, headers, body = self.request(path=path, method=method)
                self.assertEqual(status, expected)
                self.assertEqual(body, b"")
                self.assertIn(b"Cache-Control: no-store", headers)
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
