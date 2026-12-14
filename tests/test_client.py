"""Offline tests: a local HTTP server stands in for the API."""

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from beamip import BeamIP, BeamIPError

SEEN = []


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, status, obj=None, raw=None, ctype="application/json"):
        b = raw if raw is not None else json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        SEEN.append(("GET", self.path, self.headers.get("Authorization"), None))
        if self.headers.get("Authorization") != "Bearer bip_test":
            return self._send(401, {"ok": False, "code": "unauthorized", "message": "bad token", "trace_id": "t_1"})
        if self.path.startswith("/api/v1/account"):
            return self._send(200, {"ok": True, "data": {"balance": 12.5}})
        if self.path.startswith("/api/v1/static/ips/export"):
            return self._send(200, raw=b"1.2.3.4:1:u:p\n", ctype="text/plain")
        return self._send(200, {"ok": True, "data": {"path": self.path}})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        SEEN.append(("POST", self.path, self.headers.get("Authorization"), body))
        if body.get("quantity", 0) > 100:
            return self._send(402, {"ok": False, "code": "insufficient_balance", "message": "余额不足", "trace_id": "t_2"})
        return self._send(202, {"ok": True, "data": {"order_id": "SR1", "echo": body}})


class SDKTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = "http://127.0.0.1:%d/api/v1" % cls.srv.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def client(self, tok="bip_test"):
        return BeamIP(tok, base_url=self.base)

    def test_get_and_query(self):
        c = self.client()
        self.assertEqual(c.balance(), 12.5)
        got = c.static.list_ips(country="US", page=2, expiring_within_days=None)
        self.assertIn("country=US", got["path"])
        self.assertIn("page=2", got["path"])
        self.assertNotIn("expiring", got["path"])
        self.assertEqual(c.rotating.usage(from_="2026-12-01")["path"], "/api/v1/dynamic/usage?from=2026-12-01")
        self.assertEqual(c.hq.get_line("hl/1")["path"], "/api/v1/hq/lines/hl%2F1")
        self.assertIs(c.premium, c.hq)

    def test_buy_fills_request_id(self):
        c = self.client()
        out = c.static.buy(line_key="k", quantity=2, protocol="socks5")
        rid = out["echo"]["request_id"]
        self.assertTrue(len(rid) >= 8)
        self.assertNotIn("note", out["echo"])  # None values are left out
        out = c.static.buy(line_key="k", quantity=2, protocol="socks5", request_id="same-id-123")
        self.assertEqual(out["echo"]["request_id"], "same-id-123")
        # free POSTs get no request_id
        self.assertNotIn("request_id", c.rotating.generate_proxies(count=5)["echo"])

    def test_errors(self):
        with self.assertRaises(BeamIPError) as e:
            self.client().static.buy(line_key="k", quantity=500, protocol="http")
        self.assertEqual((e.exception.status, e.exception.code, e.exception.trace_id), (402, "insufficient_balance", "t_2"))
        with self.assertRaises(BeamIPError) as e:
            self.client("bip_wrong").account.get()
        self.assertEqual(e.exception.code, "unauthorized")
        with self.assertRaises(BeamIPError) as e:
            BeamIP("bip_test", base_url="http://127.0.0.1:1/api/v1", timeout=2).account.get()
        self.assertEqual(e.exception.code, "connection_error")

    def test_text_export(self):
        self.assertEqual(self.client().static.export_ips(), "1.2.3.4:1:u:p\n")

    def test_token_required(self):
        import os
        old = os.environ.pop("BEAMIP_API_TOKEN", None)
        try:
            with self.assertRaises(ValueError):
                BeamIP()
        finally:
            if old is not None:
                os.environ["BEAMIP_API_TOKEN"] = old


if __name__ == "__main__":
    unittest.main()
