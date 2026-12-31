"""Runs in the release build (#4916) against a stand-in for the API on a local
port: nothing here reaches Check Networks. The standard library and the
package's own dependencies only: ``python -m unittest discover -s tests``."""

from __future__ import annotations

import json
import re
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx2

import checknetworks
from checknetworks.api.authentication import ping
from checknetworks.models import PingResponse200


class FakeApi(BaseHTTPRequestHandler):
    tokens = 0
    writes: dict[str, int] = {}

    def log_message(self, *args: object) -> None:
        pass

    def _send(self, status: int, body: dict, headers: dict[str, str] | None = None) -> None:
        raw = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(length) or b"{}")

    def do_POST(self) -> None:
        if self.path == "/v2/oauth/token":
            body = self._body()
            if (body.get("grant_type"), body.get("client_id"), body.get("client_secret")) != (
                "client_credentials",
                "test-client",
                "cn_test_secret",
            ):
                self._send(401, {"error": "invalid_client", "error_description": "Client authentication failed"})
                return
            FakeApi.tokens += 1
            self._send(
                200,
                {
                    "token_type": "Bearer",
                    "expires_in": 3600,
                    "access_token": f"tok-{FakeApi.tokens}",
                    "scope": body.get("scope", ""),
                },
            )
            return
        if not self._authorised():
            return
        if self.path == "/v2/test/write":
            self._body()
            key = self.headers.get("Idempotency-Key", "")
            seen = FakeApi.writes.get(key, 0)
            FakeApi.writes[key] = seen + 1
            if key and seen == 0:
                self._send(429, {"code": "rate_limited", "reason": "Too many requests.", "messageId": "m-2"}, {"Retry-After": "0"})
                return
            self._send(201, {"result": {"idempotencyKey": key, "attempts": seen + 1}})
            return
        self._send(404, {"code": "not_found", "reason": "No such path.", "messageId": "m-3"})

    def do_GET(self) -> None:
        if not self._authorised():
            return
        if self.path == "/v2/ping":
            self._send(
                200,
                {
                    "result": {
                        "keyId": "key-1",
                        "name": "Test key",
                        "scopes": ["account:read"],
                        "accountId": "acc-1",
                        "ip": "127.0.0.1",
                        "ipAllowlistActive": False,
                        "environment": "sandbox",
                        "tokenExpiresAt": "2030-01-01T00:00:00Z",
                        "build": {"version": "0.9.60", "committedAt": "2026-12-28T03:00:20Z"},
                    }
                },
            )
            return
        self._send(404, {"code": "not_found", "reason": "No such path.", "messageId": "m-3"})

    def _authorised(self) -> bool:
        if (self.headers.get("Authorization") or "").startswith("Bearer tok-"):
            return True
        self._send(401, {"code": "unauthenticated", "reason": "No valid access token.", "messageId": "m-1"})
        return False


class ClientTest(unittest.TestCase):
    server: ThreadingHTTPServer
    url: str

    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeApi)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}/v2"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def client(self, secret: str = "cn_test_secret") -> checknetworks.CheckNetworksClient:
        return checknetworks.create_client("test-client", secret, ["account:read"], base_url=self.url)

    def test_fetches_a_token_and_calls_ping(self) -> None:
        before = FakeApi.tokens
        cn = self.client()

        answer = ping.sync(client=cn)

        assert isinstance(answer, PingResponse200)
        self.assertEqual(answer.result.account_id, "acc-1")
        self.assertEqual(answer.result.environment, "sandbox")
        self.assertEqual(cn.tokens.scopes, ["account:read"])
        self.assertEqual(FakeApi.tokens, before + 1)

    def test_keeps_one_token_until_it_is_due(self) -> None:
        cn = self.client()
        ping.sync(client=cn)
        tokens = FakeApi.tokens

        ping.sync(client=cn)

        self.assertEqual(FakeApi.tokens, tokens)

    def test_keys_a_write_and_retries_it_after_retry_after_with_the_same_key(self) -> None:
        response = self.client().get_httpx_client().post("/test/write", json={"x": 1})

        result = response.json()["result"]
        self.assertEqual(response.status_code, 201)
        self.assertEqual(result["attempts"], 2)
        self.assertRegex(result["idempotencyKey"], re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"))

    def test_hands_the_generated_client_httpx2_clients_on_its_own_transports(self) -> None:
        # The generated client imports httpx2 from openapi-python-client 0.30
        # (#6875): a caller's own client for set_httpx_client is an httpx2 one.
        cn = self.client()

        self.assertIsInstance(cn.get_httpx_client(), httpx2.Client)
        self.assertIsInstance(cn.get_httpx_client()._transport, checknetworks.Transport)
        self.assertIsInstance(cn.get_async_httpx_client(), httpx2.AsyncClient)
        self.assertIsInstance(cn.get_async_httpx_client()._transport, checknetworks.AsyncTransport)

    def test_says_why_a_token_was_refused(self) -> None:
        with self.assertRaisesRegex(checknetworks.AuthError, "invalid_client"):
            self.client("cn_test_wrong").tokens.get()

    def test_picks_the_sandbox_from_a_cn_test_secret(self) -> None:
        self.assertEqual(checknetworks.create_client("id", "cn_test_x").tokens._token_url, checknetworks.SANDBOX_BASE_URL + "/oauth/token")
        self.assertEqual(checknetworks.create_client("id", "cn_live_x").tokens._token_url, checknetworks.PRODUCTION_BASE_URL + "/oauth/token")


if __name__ == "__main__":
    unittest.main()
