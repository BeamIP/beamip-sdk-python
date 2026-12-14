# BeamIP Python SDK

Python client for the [BeamIP](https://beamip.com) proxy API: static ISP (residential) proxies, Premium Static ISP, Static Datacenter, rotating residential, unlimited residential and relay traffic. All 59 API endpoints, no dependencies, Python 3.8+.

[中文说明见下方](#中文说明)

## Install

```bash
pip install "git+https://github.com/BeamIP/beamip-sdk-python.git"
```

## Get a token

Ask support ([Telegram @beamip](https://t.me/beamip)) to turn on API access for your account, then create a token in the console → **API**. Set an IP allow list there too, so a leaked token is useless to anyone else.

## Quick start

```python
from beamip import BeamIP, BeamIPError

client = BeamIP("bip_your_token")          # or set BEAMIP_API_TOKEN

print(client.balance())                     # 117.5

# Native Residential ISP lines in the US, with stock and price
lines = client.static.lines(country="US")["lines"]
la = next(l for l in lines if l["city"] == "洛杉矶" and l["available"] > 0)

# buy 2 IPs (spends balance; a request_id is made for you)
order = client.static.buy(line_key=la["line_key"], quantity=2, protocol="socks5")
print(order["order_id"], order["status"])   # delivered in about 1–2 minutes

# connection details
detail = client.static.get_order(order["order_id"])

# all my static IPs as host:port:user:pass lines
print(client.static.export_ips())

# 100 sticky rotating residential proxies in Germany, 30-minute sessions
proxies = client.rotating.generate_proxies(country="DE", session="sticky", ttl=30, count=100)
```

## What is in it

| Attribute | Product | Methods |
|---|---|---|
| `client.account` | Account | `get` |
| `client.static` | Static ISP proxies (Native Residential ISP, High-Speed ISP) and all your static IPs | `lines`, `cidrs`, `buy`, `fast_catalog`, `fast_carriers`, `buy_fast`, `list_orders`, `get_order`, `list_ips`, `get_ip`, `export_ips`, `renew`, `set_auto_renew`, `set_notes`, `login_info`, `set_login`, `set_client_refs` |
| `client.premium` (`client.hq`) | Premium Static ISP (AI & accounts) | `catalog`, `buy`, `get_order`, `list_lines`, `get_line`, `renew`, `set_auto_renew`, `set_notes`, `reset_password` |
| `client.datacenter` (`client.dc`) | Static Datacenter | `catalog`, `buy` |
| `client.rotating` (`client.dynamic`) | Rotating residential | `catalog`, `buy`, `list_orders`, `regions`, `generate_proxies`, `list_sub_accounts`, `create_sub_account`, `update_sub_account`, `delete_sub_account`, `traffic_moves`, `usage` |
| `client.unlimited` | Unlimited residential | `plans`, `buy`, `list_machines`, `renew`, `reboot`, `set_note`, `regions`, `generate_proxies` |
| `client.relay` (`client.transit`) | Relay traffic | `catalog`, `buy`, `list_subscriptions`, `get_subscription`, `list_exits`, `link`, `set_protocol`, `renew`, `list_bundles`, `create_bundle`, `delete_bundle` |

Every method has the same parameters as the [API reference](https://beamip.com/api-docs) (keyword arguments; `from` is written `from_`). Each method's docstring has the endpoint, its description and its parameters. Methods return the `data` part of the API answer; `export_ips` returns text.

## Money and retries

- `buy*` and `renew` spend your balance. They take an optional `request_id`; one is made for you when you leave it out. If a purchase times out, call it again **with the same `request_id`** and you will never be charged twice.
- The SDK does not retry on its own.
- Anything that cannot be delivered is refunded to your balance automatically.

## Errors

Every refusal raises `BeamIPError` with `status` (HTTP status, 0 if the server was not reached), `code` (for example `insufficient_balance`, `invalid_request`, `unauthorized`), `message` and `trace_id` (give it to support).

```python
try:
    client.static.buy(line_key="…", quantity=500, protocol="http")
except BeamIPError as e:
    print(e.code, e.message, e.trace_id)
```

## Use it from AI tools

For Claude, Cursor and other AI tools, see the MCP server: [github.com/BeamIP/beamip-mcp](https://github.com/BeamIP/beamip-mcp).

---

## 中文说明

BeamIP 代理 API 的 Python 客户端，覆盖全部 59 个接口，无第三方依赖，支持 Python 3.8 及以上。

**安装**：`pip install "git+https://github.com/BeamIP/beamip-sdk-python.git"`

**令牌**：联系客服（Telegram [@beamip](https://t.me/beamip)）开通 API，然后在控制台「API」页生成令牌；建议同时设置 IP 白名单。

**用法**：见上面的 Quick start。`client.static` 是静态ISP代理（原生住宅ISP、高速ISP）和你所有的静态 IP，`client.premium` 是高质量静态ISP，`client.datacenter` 是静态数据中心，`client.rotating` 是动态住宅，`client.unlimited` 是无限住宅代理，`client.relay` 是中转流量。参数和 [API 文档](https://beamip.com/api-docs) 一致。

**扣费与重试**：`buy*`、`renew` 会扣余额。不传 `request_id` 时会自动生成；超时后用**同一个 `request_id`** 重试，不会重复扣费。SDK 不会自动重试。没开通的部分会自动退回余额。

**出错**：所有失败都会抛出 `BeamIPError`，带 `status`、`code`、`message` 和 `trace_id`（联系客服时提供）。

## License

MIT
