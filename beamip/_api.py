"""Generated from the BeamIP API reference (https://beamip.com/api-docs). Do not edit by hand."""

from typing import Any, List, Optional


class Static:
    """Static ISP proxies (Native Residential ISP, High-Speed ISP) and the static IPs you own (Static Datacenter IPs too)."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def lines(self, *, country: Optional[str] = None) -> Any:
        """Native Residential ISP lines with stock and price per IP for 30 days.

        GET /api/v1/static/lines · 线路、库存和价格

        price_per_30_days 已含你的个人折扣。下单时用 line_key。kind：native 原生 IP / broadcast 广播 IP。tier
        是线路档位：premium 精品线路 / optimized 优化线路（同一城市每个档位一条线路）。每条线路的 protocols 是它能交付的协议，有的线路只支持
        socks5，下单时 protocol 要在其中。

        Args:
            country: 国家代码，只看这个国家 (optional)
        """
        path = "/static/lines"
        query = {"country": country}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def cidrs(self, *, line_key: str) -> Any:
        """/24 ranges in stock for one line (pass the id as cidr_id when buying).

        GET /api/v1/static/cidrs · 可选 IP 段

        某条线路有库存的 IP 段（缓存约 1 分钟）。id 是不透明编号，下单时原样作为 cidr_id 传入；cidr 是 IP 段本身，只用来展示。不指定就是随机分配。

        Args:
            line_key: 来自「线路、库存和价格」
        """
        path = "/static/cidrs"
        query = {"line_key": line_key}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, line_key: str, quantity: int, protocol: str, request_id: Optional[str] = None, cidr_id: Optional[str] = None, cidr: Optional[str] = None, auto_renew: Optional[bool] = None, note: Optional[str] = None, client_ref: Optional[str] = None, coupon: Optional[str] = None) -> Any:
        """Buy Native Residential ISP static IPs. Spends balance.

        POST /api/v1/static/orders · 下单

        扣余额并开通，返回 202，通常 1～2 分钟交付，用订单详情拿连接信息。没能开通的部分自动退回余额。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            line_key: 来自「线路、库存和价格」
            quantity: 1～200
            protocol: http 或 socks5
            cidr_id: 指定 IP 段：「可选 IP 段」返回的 id，不填随机 (optional)
            cidr: 旧参数：IP 段文本（如 203.0.113.0/24），会换成当前列表里对应的 id；同时传 cidr_id 时两者必须一致 (optional)
            auto_renew: 到期前自动从余额续费 (optional)
            note: 备注，最多 100 字 (optional)
            client_ref: 对接编号 (optional)
            coupon: 优惠码 (optional)
        """
        path = "/static/orders"
        query = None
        body = {"request_id": request_id, "line_key": line_key, "quantity": quantity, "protocol": protocol, "cidr_id": cidr_id, "cidr": cidr, "auto_renew": auto_renew, "note": note, "client_ref": client_ref, "coupon": coupon}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def fast_catalog(self, *, coupon: Optional[str] = None) -> Any:
        """High-Speed ISP countries, stock and prices.

        GET /api/v1/static/fast-isp/catalog · 高速ISP 国家和价格

        高速ISP 按国家卖，price_per_30_days 已含你的个人折扣，available 是现在能买的数量。下单用「高速ISP 下单」，运营商用「高速ISP
        运营商」查。带 coupon 时每个国家多一个 coupon_price（用这个优惠码后单个 IP 的价格）。

        Args:
            coupon: 优惠码，带上就多返回 coupon_price (optional)
        """
        path = "/static/fast-isp/catalog"
        query = {"coupon": coupon}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def fast_carriers(self, *, country: str) -> Any:
        """High-Speed ISP carriers (ASN) in one country.

        GET /api/v1/static/fast-isp/carriers · 高速ISP 运营商

        某个国家可以指定的运营商（缓存约 10 分钟）。下单时把 isp 原样传入；不指定就是随机运营商。

        Args:
            country: 国家代码，来自「高速ISP 国家和价格」
        """
        path = "/static/fast-isp/carriers"
        query = {"country": country}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy_fast(self, *, kind: str, cc: str, protocol: str, count: int, request_id: Optional[str] = None, isp: Optional[str] = None, auto_renew: Optional[bool] = None, note: Optional[str] = None, coupon: Optional[str] = None, client_ref: Optional[str] = None) -> Any:
        """Buy High-Speed ISP static IPs. Spends balance.

        POST /api/v1/static/fast/orders · 高速ISP 下单

        扣余额并开通，返回 202，通常 1～2 分钟交付；用「订单详情和连接信息」查进度，开通好的 IP 在「我的静态 IP」（kind =
        fast_isp）。没能开通的部分自动退回余额。kind 也可以是 fast_dc（静态数据中心，等同 POST /static/dc/orders）。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            kind: fast_isp（高速ISP）或 fast_dc（静态数据中心）
            cc: 国家代码，来自国家和价格接口
            isp: 只用于 fast_isp：「高速ISP 运营商」返回的 isp，不填随机 (optional)
            protocol: http 或 socks5
            count: 1～200
            auto_renew: 到期前自动从余额续费 (optional)
            note: 备注，最多 100 字 (optional)
            coupon: 优惠码（只用于这次购买，续费按原价） (optional)
            client_ref: 对接编号，最多 64 位字母、数字和 - _ . : (optional)
        """
        path = "/static/fast/orders"
        query = None
        body = {"request_id": request_id, "kind": kind, "cc": cc, "isp": isp, "protocol": protocol, "count": count, "auto_renew": auto_renew, "note": note, "coupon": coupon, "client_ref": client_ref}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def list_orders(self, *, page: Optional[int] = None, page_size: Optional[int] = None, status: Optional[str] = None, client_ref: Optional[str] = None, from_: Optional[str] = None, to: Optional[str] = None) -> Any:
        """Static IP orders.

        GET /api/v1/static/orders · 订单列表

        status：queued 排队中 / delivering 开通中 / done 完成 / failed 失败（已退款）。

        Args:
            page: 页码，从 1 开始 (optional)
            page_size: 每页条数，默认 50，最多 500 (optional)
            status: 按状态筛选 (optional)
            client_ref: 精确匹配 (optional)
            from_: RFC 3339 (optional)
            to: RFC 3339 (optional)
        """
        path = "/static/orders"
        query = {"page": page, "page_size": page_size, "status": status, "client_ref": client_ref, "from": from_, "to": to}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def get_order(self, id: str) -> Any:
        """One static IP order with its connection details.

        GET /api/v1/static/orders/{id} · 订单详情和连接信息

        ips 是已交付的 IP。

        Args:
            id: 编号
        """
        path = "/static/orders/" + _q(id) + ""
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def list_ips(self, *, page: Optional[int] = None, page_size: Optional[int] = None, product: Optional[str] = None, kind: Optional[str] = None, status: Optional[str] = None, country: Optional[str] = None, expiring_within_days: Optional[int] = None, note: Optional[str] = None, q: Optional[str] = None, order_id: Optional[str] = None, client_ref: Optional[str] = None) -> Any:
        """My static IPs (Static ISP and Static Datacenter).

        GET /api/v1/static/ips · 我的静态 IP

        静态ISP代理和静态数据中心的 IP 都在这里。kind：native 原生住宅 / broadcast 广播 / fast_isp 高速ISP / fast_dc
        静态数据中心。用 product 只看一个产品：static = 静态ISP代理（native、broadcast、fast_isp），dc =
        静态数据中心（fast_dc）。

        Args:
            page: 页码，从 1 开始 (optional)
            page_size: 每页条数，默认 50，最多 500 (optional)
            product: static（静态ISP代理）或 dc（静态数据中心），不填是全部 (optional)
            kind: native / broadcast / fast_isp / fast_dc (optional)
            status: active / expired / canceled / all（默认） (optional)
            country: 国家代码 (optional)
            expiring_within_days: 例如 7 (optional)
            note: 按备注模糊搜索 (optional)
            q: 搜索 IP、IP 段、城市、线路、备注、对接编号 (optional)
            order_id: 精确匹配 (optional)
            client_ref: 精确匹配 (optional)
        """
        path = "/static/ips"
        query = {"page": page, "page_size": page_size, "product": product, "kind": kind, "status": status, "country": country, "expiring_within_days": expiring_within_days, "note": note, "q": q, "order_id": order_id, "client_ref": client_ref}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def export_ips(self, *, format: Optional[str] = None, include_expired: Optional[bool] = None, product: Optional[str] = None, kind: Optional[str] = None, country: Optional[str] = None, q: Optional[str] = None, client_ref: Optional[str] = None) -> str:
        """Export my static IPs as text (returns a str).

        GET /api/v1/static/ips/export · 导出静态 IP

        返回纯文本（每行一个）或 CSV，最多 10000 条，条数在响应头 X-Total-Count。默认只导出使用中的。

        Args:
            format: host:port:user:pass（默认）、user:pass@host:port、http、socks5、socks5h、user:pass:host:port、csv (optional)
            include_expired: true 时包含已过期的 (optional)
            product: static 或 dc，同「我的静态 IP」 (optional)
            kind: native / broadcast / fast_isp / fast_dc (optional)
            country: 国家代码 (optional)
            q: 搜索 (optional)
            client_ref: 精确匹配 (optional)
        """
        path = "/static/ips/export"
        query = {"format": format, "include_expired": include_expired, "product": product, "kind": kind, "country": country, "q": q, "client_ref": client_ref}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=True)

    def get_ip(self, id: str) -> Any:
        """One static IP.

        GET /api/v1/static/ips/{id} · 单个静态 IP

        字段同「我的静态 IP」。

        Args:
            id: 编号
        """
        path = "/static/ips/" + _q(id) + ""
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def renew(self, *, ip_ids: list, request_id: Optional[str] = None) -> Any:
        """Renew static IPs for 30 days. Spends balance.

        POST /api/v1/static/ips/renew · 批量续费

        每个 IP 续 30 天，扣当前续费价。续费异步完成：renewing 为 true 表示处理中，通常几分钟内完成，失败会自动退款。距离到期不足 1
        小时不能续费。一次最多 100 个。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            ip_ids: 要续费的静态 IP，最多 100 个
        """
        path = "/static/ips/renew"
        query = None
        body = {"request_id": request_id, "ip_ids": ip_ids}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def set_auto_renew(self, *, ip_ids: list, enabled: bool) -> Any:
        """Turn auto-renew on or off for static IPs.

        POST /api/v1/static/ips/auto-renew · 批量开关自动续费

        一次最多 500 个。

        Args:
            ip_ids: 静态 IP 编号
            enabled: true 开启 / false 关闭
        """
        path = "/static/ips/auto-renew"
        query = None
        body = {"ip_ids": ip_ids, "enabled": enabled}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def set_notes(self, *, ip_ids: list, note: str) -> Any:
        """Set the note of static IPs.

        POST /api/v1/static/ips/notes · 批量改备注

        空字符串表示清除。

        Args:
            ip_ids: 最多 5000 个
            note: 最多 100 字
        """
        path = "/static/ips/notes"
        query = None
        body = {"ip_ids": ip_ids, "note": note}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def login_info(self, id: str) -> Any:
        """Whether the login of a static IP can be changed.

        GET /api/v1/static/ips/{id}/login · 能否修改账密

        改之前先查：mode 为 custom 可以自己指定用户名和密码；random_password 只能换成随机新密码；none 不能改（reason
        说明原因，备注仍可改）。同一个 IP 24 小时内最多改 3 次，changes_left_24h 是还剩几次。

        Args:
            id: 编号
        """
        path = "/static/ips/" + _q(id) + "/login"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def set_login(self, id: str, *, username: Optional[str] = None, password: Optional[str] = None, random_password: Optional[bool] = None, note: Optional[str] = None) -> Any:
        """Change the login (username / password) of a static IP.

        POST /api/v1/static/ips/{id}/login · 修改账密

        修改单个使用中 IP 的用户名 / 密码（可同时改备注）。mode 为 random_password 的 IP 只能传 random_password:
        true，新密码在返回的 password 里。改完旧账号密码立即失效，返回字段同「单个静态 IP」。错误：422 login_not_changeable（不能改）/
        random_password_only / ip_not_active，429 login_change_limited（24 小时内已改 3 次）。

        Args:
            id: 编号
            username: 新用户名，8-12 个字符（字母 + 数字），不填不改 (optional)
            password: 新密码，6-32 个字符（字母 + 数字），不填不改 (optional)
            random_password: true 时换成随机新密码，不能和 username / password 同时用 (optional)
            note: 同时改备注（最多 100 字），不填不改 (optional)
        """
        path = "/static/ips/" + _q(id) + "/login"
        query = None
        body = {"username": username, "password": password, "random_password": random_password, "note": note}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def set_client_refs(self, *, items: list) -> Any:
        """Set your own reference on static IPs.

        POST /api/v1/static/ips/client-ref · 批量设置对接编号

        一次最多 500 个，空字符串表示清除。

        Args:
            items: [{ip_id, client_ref}]
        """
        path = "/static/ips/client-ref"
        query = None
        body = {"items": items}
        return self._c._call("POST", path, query, body, charges=False, text=False)


class PremiumISP:
    """Premium Static ISP (AI & accounts)."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def catalog(self, *, coupon: Optional[str] = None) -> Any:
        """Premium Static ISP carriers and prices (single IPs and /24 blocks).

        GET /api/v1/hq/catalog · 运营商和价格

        price 是按个买每 IP 30 天的价格，block_price 是整段里每 IP 30 天的价格，都已含你的个人折扣；0 表示这种方式暂不销售。available
        / block_available 表示现在能不能买。下单时用 key。带 coupon 时返回用这个优惠码后的价格（full_price /
        full_block_price 是优惠前的价格；优惠后低于该线路最低价时按最低价算）。

        Args:
            coupon: 优惠码，带上就按优惠后的价格返回 (optional)
        """
        path = "/hq/catalog"
        query = {"coupon": coupon}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, carrier: str, kind: str, count: int, request_id: Optional[str] = None, auto_renew: Optional[bool] = None, note: Optional[str] = None, coupon: Optional[str] = None) -> Any:
        """Buy Premium Static ISP IPs. Spends balance.

        POST /api/v1/hq/orders · 购买

        先扣款再开通，通常几秒到几分钟完成；用「查询订单」看进度，开通好的 IP 在「我的高质量静态ISP」。没能开通的部分自动退回余额。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            carrier: 运营商 key，来自 /hq/catalog
            kind: single 按个买 / block 整段 /24
            count: 按个买 1～1000；整段只能是 255、510 或 1020
            auto_renew: 到期前自动从余额续费，默认 false (optional)
            note: 备注，最多 100 字 (optional)
            coupon: 优惠码（只用于这次购买，续费按原价；优惠后低于该线路最低价时按最低价收） (optional)
        """
        path = "/hq/orders"
        query = None
        body = {"request_id": request_id, "carrier": carrier, "kind": kind, "count": count, "auto_renew": auto_renew, "note": note, "coupon": coupon}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def get_order(self, id: str) -> Any:
        """One Premium Static ISP order.

        GET /api/v1/hq/orders/{id} · 查询订单

        status：delivering 开通中 / done 全部开通 / partial 部分开通（其余已退款）/ failed 未能开通（已全额退款）。

        Args:
            id: 编号
        """
        path = "/hq/orders/" + _q(id) + ""
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def list_lines(self, *, order_id: Optional[str] = None, status: Optional[str] = None) -> Any:
        """My Premium Static ISP IPs.

        GET /api/v1/hq/lines · 我的高质量静态ISP

        每条是一次开通：按个买是 1 个 IP，整段是整段的全部 IP。status：active 使用中 / grace 已到期暂停（grace_until
        前续费可恢复，期间不返回连接信息）/ expired 已过期 / canceled 已停用。price 是续费 30 天的价格。

        Args:
            order_id: 只看这个订单开通的 (optional)
            status: 只看这个状态 (optional)
        """
        path = "/hq/lines"
        query = {"order_id": order_id, "status": status}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def get_line(self, id: str) -> Any:
        """One Premium Static ISP IP.

        GET /api/v1/hq/lines/{id} · 单条

        字段同列表。

        Args:
            id: 编号
        """
        path = "/hq/lines/" + _q(id) + ""
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def renew(self, id: str, *, request_id: Optional[str] = None) -> Any:
        """Renew one Premium Static ISP IP. Spends balance.

        POST /api/v1/hq/lines/{id}/renew · 续费

        续 30 天，按 price 扣款。必须在到期前 1 小时以前续费（暂停期间在 grace_until 前 1 小时以前）；暂停期间续费会换新密码。

        Args:
            id: 编号
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
        """
        path = "/hq/lines/" + _q(id) + "/renew"
        query = None
        body = {"request_id": request_id}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def set_auto_renew(self, id: str, *, on: bool) -> Any:
        """Turn auto-renew on or off for one Premium Static ISP IP.

        POST /api/v1/hq/lines/{id}/auto-renew · 自动续费开关

        开启后到期前 2 天起从余额自动续费。

        Args:
            id: 编号
            on: true 开启 / false 关闭
        """
        path = "/hq/lines/" + _q(id) + "/auto-renew"
        query = None
        body = {"on": on}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def set_notes(self, *, line_ids: list, note: str) -> Any:
        """Set the note of Premium Static ISP IPs.

        POST /api/v1/hq/lines/notes · 批量改备注

        给多条设置同一个备注，空字符串表示清除。

        Args:
            line_ids: 最多 5000 个
            note: 最多 100 字
        """
        path = "/hq/lines/notes"
        query = None
        body = {"line_ids": line_ids, "note": note}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def reset_password(self, id: str) -> Any:
        """Give one Premium Static ISP IP a new password.

        POST /api/v1/hq/lines/{id}/password · 修改密码

        换一组新的账号密码，旧的立即失效。每个周期只能改 1 次（续费后可以再改），本期已改过返回 409 password_used。

        Args:
            id: 编号
        """
        path = "/hq/lines/" + _q(id) + "/password"
        query = None
        body = {}
        return self._c._call("POST", path, query, body, charges=False, text=False)


class Datacenter:
    """Static Datacenter."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def catalog(self, *, coupon: Optional[str] = None) -> Any:
        """Static Datacenter countries, stock and prices.

        GET /api/v1/static/dc/catalog · 国家和价格

        price_per_30_days 是每个 IP 30 天的价格，已含你的个人折扣；available 是现在能买的数量。带 coupon 时每个国家多一个
        coupon_price。

        Args:
            coupon: 优惠码，带上就多返回 coupon_price (optional)
        """
        path = "/static/dc/catalog"
        query = {"coupon": coupon}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, cc: str, protocol: str, count: int, request_id: Optional[str] = None, kind: Optional[str] = None, auto_renew: Optional[bool] = None, note: Optional[str] = None, coupon: Optional[str] = None, client_ref: Optional[str] = None) -> Any:
        """Buy Static Datacenter IPs. Spends balance.

        POST /api/v1/static/dc/orders · 下单

        扣余额并开通，返回 202，通常 1～2 分钟交付；用 GET /static/orders/{id} 查进度和连接信息。没能开通的部分自动退回余额。kind
        可以不填（只能是 fast_dc）。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            cc: 国家代码，来自「国家和价格」
            protocol: http 或 socks5
            count: 1～200
            kind: 可不填，填就必须是 fast_dc (optional)
            auto_renew: 到期前自动从余额续费 (optional)
            note: 备注，最多 100 字 (optional)
            coupon: 优惠码（只用于这次购买，续费按原价） (optional)
            client_ref: 对接编号 (optional)
        """
        path = "/static/dc/orders"
        query = None
        body = {"request_id": request_id, "cc": cc, "protocol": protocol, "count": count, "kind": kind, "auto_renew": auto_renew, "note": note, "coupon": coupon, "client_ref": client_ref}
        return self._c._call("POST", path, query, body, charges=True, text=False)


class Relay:
    """Relay traffic: use your own IP from mainland China."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def catalog(self) -> Any:
        """Relay traffic countries, servers, plans and prices.

        GET /api/v1/transit/catalog · 国家、服务器和价格

        price 是每月价格；买 N 个月 = 每月价 × N × rates[N]%。servers[].avail
        是这台服务器还能放下的档位（GB），servers[].udp 表示这台服务器支持 UDP（Hysteria2）。
        """
        path = "/transit/catalog"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, country: str, gb: int, request_id: Optional[str] = None, server_id: Optional[str] = None, months: Optional[int] = None, coupon: Optional[str] = None, protocol: Optional[str] = None) -> Any:
        """Buy relay traffic. Spends balance.

        POST /api/v1/transit/subscriptions · 购买

        买完要「关联出口」才能用。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            country: 国家代码
            server_id: 指定服务器；不填按负载自动分配（已用比例最低的服务器） (optional)
            gb: 每月流量档位，例如 100
            months: 月数，默认 1 (optional)
            coupon: 优惠码（只用于这次购买，续费按原价） (optional)
            protocol: tcp（VLESS + Reality，默认）或 udp（Hysteria2，只能选 servers[].udp 为 true 的服务器） (optional)
        """
        path = "/transit/subscriptions"
        query = None
        body = {"request_id": request_id, "country": country, "server_id": server_id, "gb": gb, "months": months, "coupon": coupon, "protocol": protocol}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def list_subscriptions(self) -> Any:
        """My relay traffic subscriptions.

        GET /api/v1/transit/subscriptions · 我的中转流量

        status：unlinked 未关联 / active 使用中 / used_up 本月流量用完 / expired 已到期（24 小时内续费可恢复）/
        reclaimed 已回收 / refunded 已退款。link 是当前协议的链接（vless:// 或 hysteria2://），导入
        v2rayN、小火箭等客户端；subscription_url 是订阅地址，Clash Verge Rev、Clash Meta、FlClash
        等只认订阅地址（返回配好的 Clash 配置），v2rayN、小火箭也能用它添加订阅，切换协议或关联后客户端更新订阅即可。订阅里的节点名是「国家-流量-出口IP」（如
        HK-200G-72.57.239.158），另有一个只用来显示「剩余 xx GB · 到期 日期」的节点（连不上，不用选），响应头 Subscription-
        Userinfo 也带用量和到期；vless_link 只在 TCP 时有值（兼容旧对接）。protocol：tcp / udp；udp_available
        表示所在服务器可以切到 UDP。
        """
        path = "/transit/subscriptions"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def get_subscription(self, id: str) -> Any:
        """One relay traffic subscription with its links.

        GET /api/v1/transit/subscriptions/{id} · 单个中转流量

        字段同列表。

        Args:
            id: 编号
        """
        path = "/transit/subscriptions/" + _q(id) + ""
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def list_exits(self) -> Any:
        """Proxies you can link to a relay subscription.

        GET /api/v1/transit/exits · 可关联的出口

        你在用的代理 IP（静态ISP代理（含高速ISP）、静态数据中心、高质量静态ISP，product 是产品名），以及可选的服务器（free 是剩余位置）。
        """
        path = "/transit/exits"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def link(self, id: str, *, kind: str, ref: str, server_id: Optional[str] = None) -> Any:
        """Link a relay subscription to an exit proxy.

        POST /api/v1/transit/subscriptions/{id}/link · 关联出口

        也用来换出口或换服务器。换服务器后 vless_link 里的地址会变；约 15 秒生效。

        Args:
            id: 编号
            kind: static（静态ISP代理（含高速ISP）或静态数据中心的 IP）或 hq（高质量静态ISP）
            ref: 出口编号，来自「可关联的出口」；整段高质量静态ISP 的每个 IP 各有一个编号
            server_id: 换到这台服务器，不填不变 (optional)
        """
        path = "/transit/subscriptions/" + _q(id) + "/link"
        query = None
        body = {"kind": kind, "ref": ref, "server_id": server_id}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def set_protocol(self, id: str, *, protocol: str) -> Any:
        """Switch a relay subscription between TCP and UDP.

        POST /api/v1/transit/subscriptions/{id}/protocol · 切换协议

        TCP（VLESS + Reality）和 UDP（Hysteria2）之间切换，流量、到期和出口不变，只是链接变了，约 15 秒生效。所在服务器不支持 UDP 时返回
        400。

        Args:
            id: 编号
            protocol: tcp 或 udp
        """
        path = "/transit/subscriptions/" + _q(id) + "/protocol"
        query = None
        body = {"protocol": protocol}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def renew(self, id: str, *, months: int, request_id: Optional[str] = None) -> Any:
        """Renew relay traffic. Spends balance.

        POST /api/v1/transit/subscriptions/{id}/renew · 续费

        到期前续费从到期日顺延；到期后 24 小时内续费从现在算并重置流量。链接不变。

        Args:
            id: 编号
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            months: /transit/catalog 里的 months 之一
        """
        path = "/transit/subscriptions/" + _q(id) + "/renew"
        query = None
        body = {"request_id": request_id, "months": months}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def list_bundles(self) -> Any:
        """Merged subscription links.

        GET /api/v1/transit/bundles · 合并订阅列表

        合并订阅是把几条中转放进一个订阅地址：客户端导入一次、一起更新，每条中转都带一个显示剩余流量和到期时间的节点；响应头里的用量是合计，到期取最早的。
        """
        path = "/transit/bundles"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def create_bundle(self, *, subscription_ids: list) -> Any:
        """Create a merged subscription link.

        POST /api/v1/transit/bundles · 生成合并订阅

        subscription_ids 是你自己的中转流量（1～50 条），每人最多 20 个合并订阅。地址相当于密码。

        Args:
            subscription_ids: 中转流量编号列表
        """
        path = "/transit/bundles"
        query = None
        body = {"subscription_ids": subscription_ids}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def delete_bundle(self, id: str) -> Any:
        """Delete a merged subscription link.

        POST /api/v1/transit/bundles/{id}/delete · 删除合并订阅

        {id} 是 bundle_id。删除后这个订阅地址立即失效（里面的中转流量不受影响）。

        Args:
            id: 编号
        """
        path = "/transit/bundles/" + _q(id) + "/delete"
        query = None
        body = {}
        return self._c._call("POST", path, query, body, charges=False, text=False)


class Rotating:
    """Rotating residential (pay per GB)."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def catalog(self, *, fresh: Optional[str] = None) -> Any:
        """Rotating residential pools, packages, prices and accounts.

        GET /api/v1/dynamic/catalog · 线路池、流量包和账号

        每个线路池的流量包（price 已含个人折扣，full_price 是折扣前）、可用的入口（host + 端口，每个端口都支持 HTTP 和
        SOCKS5）和你的主账号。account 为 null 表示这个池还没买过；total_gb / used_gb / left_gb 暂时读不到时不返回。

        Args:
            fresh: 1 = 重新读取剩余流量（默认缓存 30 秒） (optional)
        """
        path = "/dynamic/catalog"
        query = {"fresh": fresh}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, gb: int, request_id: Optional[str] = None, pool: Optional[str] = None) -> Any:
        """Buy a rotating residential traffic package. Spends balance.

        POST /api/v1/dynamic/orders · 购买流量包

        扣余额并把流量加到这个池的主账号（第一次购买时创建主账号）。status：done 已到账 / queued 处理中 / failed 失败（已退款）。queued
        时用「流量包订单」或同一个 request_id 再发一次查看结果。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            pool: pro（可不填，默认 pro） (optional)
            gb: 流量包大小，必须是 /dynamic/catalog 里的 gb 之一
        """
        path = "/dynamic/orders"
        query = None
        body = {"request_id": request_id, "pool": pool, "gb": gb}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def list_orders(self, *, page: Optional[int] = None, page_size: Optional[int] = None, pool: Optional[str] = None, status: Optional[str] = None) -> Any:
        """Rotating residential package orders.

        GET /api/v1/dynamic/orders · 流量包订单

        最近 200 张，新的在前。

        Args:
            page: 页码，从 1 开始 (optional)
            page_size: 每页条数，默认 50，最多 500 (optional)
            pool: pro（可不填，默认 pro） (optional)
            status: queued / done / failed (optional)
        """
        path = "/dynamic/orders"
        query = {"page": page, "page_size": page_size, "pool": pool, "status": status}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def regions(self, *, pool: Optional[str] = None, country: Optional[str] = None, state: Optional[str] = None) -> Any:
        """Countries, states and cities you can target.

        GET /api/v1/dynamic/regions · 国家、州和城市

        逐级查询：不带 country 返回 countries；带 country 返回这个国家的 states；再带 state 返回这个州的
        cities。生成代理时原样传入。

        Args:
            pool: pro（可不填，默认 pro） (optional)
            country: 国家代码 (optional)
            state: 州 / 省，来自上一级 (optional)
        """
        path = "/dynamic/regions"
        query = {"pool": pool, "country": country, "state": state}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def generate_proxies(self, *, count: int, pool: Optional[str] = None, country: Optional[str] = None, state: Optional[str] = None, city: Optional[str] = None, asn: Optional[str] = None, session: Optional[str] = None, ttl: Optional[int] = None, protocol: Optional[str] = None, entry: Optional[str] = None, port: Optional[int] = None, sub: Optional[str] = None) -> Any:
        """Generate rotating residential proxy lines (up to 1000).

        POST /api/v1/dynamic/proxies · 生成代理

        生成连接信息，不扣钱，用掉的流量从主账号（或指定的子账号）扣。一次最多 1000 条。rotating 每个请求换 IP，所有行相同（同一条连接信息重复 count
        次）；sticky 在 ttl 分钟内保持同一个 IP，每行用户名里的 -sid- 会话编号不同，对应不同的 IP。按 ASN 定位时只看国家，忽略 state 和
        city。

        Args:
            pool: pro（可不填，默认 pro） (optional)
            country: 国家代码，不填 = 全球随机 (optional)
            state: 州 / 省 (optional)
            city: 城市 (optional)
            asn: 运营商 ASN，例如 7922（要同时给 country） (optional)
            session: rotating（默认）或 sticky (optional)
            ttl: sticky 时 1～120 分钟 (optional)
            count: 1～1000（sticky 时每条是不同的会话）
            protocol: http（默认）或 socks5 (optional)
            entry: 入口 host，来自 /dynamic/catalog，不填用第一个 (optional)
            port: 入口的端口之一，不填按协议选 (optional)
            sub: 子账号用户名，不填用主账号 (optional)
        """
        path = "/dynamic/proxies"
        query = None
        body = {"pool": pool, "country": country, "state": state, "city": city, "asn": asn, "session": session, "ttl": ttl, "count": count, "protocol": protocol, "entry": entry, "port": port, "sub": sub}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def list_sub_accounts(self, *, pool: Optional[str] = None) -> Any:
        """Rotating residential sub-accounts.

        GET /api/v1/dynamic/sub-accounts · 子账号列表

        第一行是主账号（main = true）。limit_gb 是分给它的流量，left_gb 是剩余；暂时读不到时为 null。max 是你能建的子账号上限（默认 100
        个；代理商需要更多可以联系客服提高）。

        Args:
            pool: pro（可不填，默认 pro） (optional)
        """
        path = "/dynamic/sub-accounts"
        query = {"pool": pool}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def create_sub_account(self, *, username: str, password: str, limit_gb: float, pool: Optional[str] = None, note: Optional[str] = None) -> Any:
        """Create a sub-account with its own traffic limit.

        POST /api/v1/dynamic/sub-accounts · 创建子账号

        从主账号划出 limit_gb 流量给新的子账号。用户名被占用时返回 409 conflict（包括超时后重发同一个请求：先查子账号列表确认）。

        Args:
            pool: pro（可不填，默认 pro） (optional)
            username: 8 位字母和数字，同时包含字母和数字
            password: 6～20 位字母和数字，同时包含字母和数字
            limit_gb: 分给它的流量，至少 1 GB，不能超过主账号剩余；主账号要留 0.01 GB，转出全部时实际给 剩余-0.01，以返回的 limit_gb 为准
            note: 备注 (optional)
        """
        path = "/dynamic/sub-accounts"
        query = None
        body = {"pool": pool, "username": username, "password": password, "limit_gb": limit_gb, "note": note}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def update_sub_account(self, id: str, *, pool: Optional[str] = None, limit_gb: Optional[float] = None, password: Optional[str] = None, note: Optional[str] = None, disabled: Optional[bool] = None) -> Any:
        """Change a sub-account.

        POST /api/v1/dynamic/sub-accounts/{id} · 修改子账号

        {id} 是子账号用户名。只改传了的字段：limit_gb 调整流量（多出的从主账号扣，减少的还给主账号，不能低于已用；主账号和子账号都至少留 0.01 GB，设为 0
        时实际留 0.01 GB），password 改密码，note 改备注，disabled 停用 / 启用。

        Args:
            id: 编号
            pool: pro（可不填，默认 pro） (optional)
            limit_gb: 新的流量限制（GB） (optional)
            password: 新密码 (optional)
            note: 备注 (optional)
            disabled: true 停用 / false 启用 (optional)
        """
        path = "/dynamic/sub-accounts/" + _q(id) + ""
        query = None
        body = {"pool": pool, "limit_gb": limit_gb, "password": password, "note": note, "disabled": disabled}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def delete_sub_account(self, id: str, *, pool: Optional[str] = None) -> Any:
        """Delete a sub-account (its traffic goes back to the main account).

        POST /api/v1/dynamic/sub-accounts/{id}/delete · 删除子账号

        删除后它剩余的流量（returned_gb）还给主账号，这个子账号立刻失效。

        Args:
            id: 编号
            pool: pro（可不填，默认 pro） (optional)
        """
        path = "/dynamic/sub-accounts/" + _q(id) + "/delete"
        query = None
        body = {"pool": pool}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def traffic_moves(self, *, page: Optional[int] = None, page_size: Optional[int] = None, pool: Optional[str] = None) -> Any:
        """Traffic moved between the main account and sub-accounts.

        GET /api/v1/dynamic/traffic-moves · 流量变动记录

        主账号和子账号之间的流量划转，最近 200 条。kind：create 创建 / add 加量 / take 减量 / delete 删除 / disable 停用 /
        enable 启用 / password 改密码 / adjust 客服调整。status：ok 完成 / checking 结果核对中。

        Args:
            page: 页码，从 1 开始 (optional)
            page_size: 每页条数，默认 50，最多 500 (optional)
            pool: pro（可不填，默认 pro） (optional)
        """
        path = "/dynamic/traffic-moves"
        query = {"page": page, "page_size": page_size, "pool": pool}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def usage(self, *, pool: Optional[str] = None, who: Optional[str] = None, from_: Optional[str] = None, to: Optional[str] = None) -> Any:
        """Daily traffic usage.

        GET /api/v1/dynamic/usage · 每日用量

        每天一条（北京时间），used_gb 是当天用掉的流量，left_gb 是当天结束时的剩余，known 为 false 表示那天没有读数。from / to
        都不给是最近 7 天，最多 3 个月。

        Args:
            pool: pro（可不填，默认 pro） (optional)
            who: main（默认，主账号）/ subs（全部子账号合计）/ 某个子账号用户名 (optional)
            from_: 开始日期 YYYY-MM-DD (optional)
            to: 结束日期 YYYY-MM-DD (optional)
        """
        path = "/dynamic/usage"
        query = {"pool": pool, "who": who, "from": from_, "to": to}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)


class Unlimited:
    """Unlimited residential (by time and bandwidth)."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def plans(self) -> Any:
        """Unlimited residential plans and prices.

        GET /api/v1/unlimited/plans · 套餐和价格

        每个套餐是一个时长（hours），options 是可选带宽（mbps）和价格，price 已含个人折扣，original_price 为 0
        表示没有划线价。trial 为 true 的体验套餐可以一次买多份（时长相加，最多 8 份）。
        """
        path = "/unlimited/plans"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def buy(self, *, plan_id: int, option_id: int, request_id: Optional[str] = None, quantity: Optional[int] = None) -> Any:
        """Buy an unlimited residential plan. Spends balance.

        POST /api/v1/unlimited/orders · 购买

        扣余额并开通一台机器，通常几秒内完成，机器装好约需 3 分钟（stage 从 opening / installing 变成 ready）。status：done
        已开通（machine_id 是机器编号）/ queued 处理中 / failed 失败（已退款）。

        Args:
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
            plan_id: 来自 /unlimited/plans
            option_id: 这个套餐的带宽选项
            quantity: 份数，默认 1；只有体验套餐能大于 1（最多 8） (optional)
        """
        path = "/unlimited/orders"
        query = None
        body = {"request_id": request_id, "plan_id": plan_id, "option_id": option_id, "quantity": quantity}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def list_machines(self, *, status: Optional[str] = None) -> Any:
        """My unlimited residential machines.

        GET /api/v1/unlimited/machines · 我的机器

        stage：opening 开通中 / installing 安装中 / ready 可用 / restarting 重启中 / failed 异常 / expired
        已到期。host、port 只在 ready / restarting 时有值。renew_price 是续费一个周期（hours）的价格，0
        表示不能在线续费。pending_orders 是还在处理的购买。

        Args:
            status: active（有效）/ expired（已到期），不填是全部 (optional)
        """
        path = "/unlimited/machines"
        query = {"status": status}
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def renew(self, id: str, *, request_id: Optional[str] = None) -> Any:
        """Renew an unlimited residential machine. Spends balance.

        POST /api/v1/unlimited/machines/{id}/renew · 续费

        按原套餐续一个周期（hours），从当前到期时间顺延，扣 renew_price。已到期的机器不能续费，请重新购买。

        Args:
            id: 编号
            request_id: 8～64 位字母、数字、- 或 _，建议用 UUID。超时重试用同一个，见「request_id」 Filled in automatically when omitted; reuse the same value to retry safely.
        """
        path = "/unlimited/machines/" + _q(id) + "/renew"
        query = None
        body = {"request_id": request_id}
        return self._c._call("POST", path, query, body, charges=True, text=False)

    def reboot(self, id: str) -> Any:
        """Restart an unlimited residential machine.

        POST /api/v1/unlimited/machines/{id}/reboot · 重启

        重启机器，约 1～3 分钟恢复，期间 stage 为 restarting。同一台机器 3 分钟内只能重启一次（否则 429）。

        Args:
            id: 编号
        """
        path = "/unlimited/machines/" + _q(id) + "/reboot"
        query = None
        body = {}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def set_note(self, id: str, *, note: str) -> Any:
        """Set the note of an unlimited residential machine.

        POST /api/v1/unlimited/machines/{id}/note · 改备注

        空字符串表示清除。

        Args:
            id: 编号
            note: 最多 100 字
        """
        path = "/unlimited/machines/" + _q(id) + "/note"
        query = None
        body = {"note": note}
        return self._c._call("POST", path, query, body, charges=False, text=False)

    def regions(self) -> Any:
        """Countries you can target with unlimited residential.

        GET /api/v1/unlimited/regions · 可选国家

        生成代理时 region 可以用的国家代码。
        """
        path = "/unlimited/regions"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)

    def generate_proxies(self, *, machine_id: str, count: int, region: Optional[str] = None, session: Optional[str] = None, ttl: Optional[int] = None, protocol: Optional[str] = None) -> Any:
        """Generate unlimited residential proxy lines.

        POST /api/v1/unlimited/proxies · 生成代理

        用一台机器生成连接信息，不扣钱。rotating 每个请求换 IP；sticky 在 ttl 分钟内保持同一个 IP。机器还在开通时返回 400，稍后再试。

        Args:
            machine_id: 来自「我的机器」
            region: 国家代码，来自「可选国家」，不填 = 随机 (optional)
            session: rotating（默认）或 sticky (optional)
            ttl: sticky 时 1～60 分钟 (optional)
            count: 1～900
            protocol: http（默认）或 socks5 (optional)
        """
        path = "/unlimited/proxies"
        query = None
        body = {"machine_id": machine_id, "region": region, "session": session, "ttl": ttl, "count": count, "protocol": protocol}
        return self._c._call("POST", path, query, body, charges=False, text=False)


class Account:
    """Your account."""

    def __init__(self, client: Any) -> None:
        self._c = client

    def get(self) -> Any:
        """Account balance and API status.

        GET /api/v1/account · 账户和余额

        balance 是可用余额（美元）。discount 是你的个人折扣（百分比，100 = 无折扣，90 = 按标价 9 折），各产品价格接口返回的价格已经按它算好。
        """
        path = "/account"
        query = None
        body = None
        return self._c._call("GET", path, query, body, charges=False, text=False)


def _q(s: str) -> str:
    from urllib.parse import quote
    return quote(str(s), safe="")
