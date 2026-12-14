"""Client for the BeamIP API (https://beamip.com/api-docs).

    from beamip import BeamIP

    client = BeamIP("bip_your_token")
    print(client.account.get())
    lines = client.static.lines(country="US")
"""

import json
import os
import uuid
from typing import Any, Dict, Optional
from urllib import error, request
from urllib.parse import urlencode

from . import _api

__all__ = ["BeamIP", "BeamIPError"]

VERSION = "1.0.0"
DEFAULT_BASE_URL = "https://beamip.com/api/v1"


class BeamIPError(Exception):
    """The API refused the request, or it could not be reached.

    status: HTTP status (0 when the server was not reached)
    code: API error code such as "insufficient_balance", "invalid_request", "unauthorized"
    message: the API's message
    trace_id: give this to support when asking about a request
    """

    def __init__(self, status: int, code: str, message: str, trace_id: str = "") -> None:
        super().__init__(f"{code or status}: {message}" + (f" (trace {trace_id})" if trace_id else ""))
        self.status, self.code, self.message, self.trace_id = status, code, message, trace_id


class BeamIP:
    """BeamIP API client.

    token: your API token (console → API), or the BEAMIP_API_TOKEN environment variable.
    base_url: the API address, https://beamip.com/api/v1 by default.
    timeout: seconds to wait for one request.

    Groups (each also available under the API's own name):
        client.account     your balance
        client.static      Static ISP proxies and your static IPs   (static)
        client.premium     Premium Static ISP                      (hq)
        client.datacenter  Static Datacenter                       (dc)
        client.rotating    Rotating residential                    (dynamic)
        client.unlimited   Unlimited residential                   (unlimited)
        client.relay       Relay traffic                           (transit)

    Methods that spend the balance (buy*, renew) take an optional request_id;
    one is made for you when you leave it out. To retry a purchase safely
    after a timeout, pass the same request_id again.
    """

    def __init__(self, token: Optional[str] = None, *, base_url: str = DEFAULT_BASE_URL, timeout: float = 60.0) -> None:
        token = (token or os.environ.get("BEAMIP_API_TOKEN") or "").strip()
        if not token:
            raise ValueError("an API token is required (console → API), or set BEAMIP_API_TOKEN")
        self._token = token
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.account = _api.Account(self)
        self.static = _api.Static(self)
        self.premium = self.hq = _api.PremiumISP(self)
        self.datacenter = self.dc = _api.Datacenter(self)
        self.rotating = self.dynamic = _api.Rotating(self)
        self.unlimited = _api.Unlimited(self)
        self.relay = self.transit = _api.Relay(self)

    def balance(self) -> float:
        """Your balance in USD."""
        return float(self.account.get().get("balance", 0))

    # ---- transport ----

    def _call(self, method: str, path: str, query: Optional[Dict[str, Any]], body: Optional[Dict[str, Any]],
              *, charges: bool = False, text: bool = False) -> Any:
        url = self.base_url + path
        if query:
            q = {k: _fmt(v) for k, v in query.items() if v is not None}
            if q:
                url += "?" + urlencode(q)
        data = None
        if body is not None:
            body = {k: v for k, v in body.items() if v is not None}
            if charges and not body.get("request_id"):
                body["request_id"] = uuid.uuid4().hex
            data = json.dumps(body).encode()
        req = request.Request(url, data=data, method=method, headers={
            "Authorization": "Bearer " + self._token,
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "beamip-python/" + VERSION,
        })
        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                raw, status = resp.read(), resp.status
        except error.HTTPError as e:
            raw, status = e.read(), e.code
        except (error.URLError, TimeoutError, OSError) as e:
            raise BeamIPError(0, "connection_error", str(getattr(e, "reason", e))) from e
        try:
            env = json.loads(raw.decode("utf-8"))
        except ValueError:
            if text and status < 400:
                return raw.decode("utf-8")
            raise BeamIPError(status, "bad_response", raw[:200].decode("utf-8", "replace"))
        if not isinstance(env, dict) or not env.get("ok"):
            env = env if isinstance(env, dict) else {}
            raise BeamIPError(status, env.get("code", ""), env.get("message", "request failed"), env.get("trace_id", ""))
        return env.get("data")


def _fmt(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)
