[Hyper-VPN](../05-Hyper-VPN/) · [Filtering overview](./)

# Find the last successful step

A browser says “failed.” Start with the last thing you know happened. Here is one fresh HTTPS visit over TCP with no cached answer. HTTP/3 uses QUIC, so its connection steps differ.

```mermaid
flowchart TD
 A{"DNS returned an address?"} -->|No| B["Inspect the DNS response"]
 A -->|Yes| C{"TCP connected?"}
 C -->|No| D["Check route, listener and timeout"]
 C -->|Yes| E{"TLS completed?"}
 E -->|No| F["Read the certificate or handshake error"]
 E -->|Yes| G{"Fresh HTTP response?"}
 G -->|No| H["Check request delay and upstream service"]
 G -->|Yes| I["Read status and identify the responder"]
```

## Four observations from one fictional notebook

| Observation | What it supports | What remains possible |
| --- | --- | --- |
| A resolver returns NXDOMAIN | It reports that the name does not exist. | Typo, DNS policy, stale negative answer or a genuine missing name |
| An IP connection times out | No successful connection within the time limit. | A dropped packet, routing failure, firewall or unavailable host |
| A certificate has expired | The date check failed according to the device clock. | Incorrect clock or outdated certificate |
| HTTP 403 arrives from an edge | An HTTP responder refused this request. | Edge policy, account permissions or a denial relayed from the origin |

**Egress or ingress?** A rule on traffic leaving your network is egress filtering there. The same traffic is inbound to the destination. An ISP, another transit network, a CDN or the destination can enforce independent policies. Even a repeatable difference between Wi-Fi and mobile data does not identify who made a rule.

## What do the filtering terms actually describe?

| Mechanism | Mental picture |
| --- | --- |
| DNS hijacking or poisoning | Queries are redirected or false answers enter a cache. Different valid CDN answers can look surprising too. |
| IP block or blackhole | Traffic to an address or range is discarded. A changing blocklist can alter results over time. |
| Port or protocol rule | A rule can distinguish TCP from UDP even when both use the same port number. |
| Stateful tracking | A device remembers earlier packets to classify later ones as part of a conversation. |
| Traffic shaping | A network regulates traffic rates. Slow transfers alone also fit congestion or server limits. |
| Deep packet inspection (DPI) | A device examines protocol details beyond basic addressing. Encryption limits which fields it can read. |
| Active probing | A separate connection is initiated to learn about a service. A timeout in your own browser cannot establish that this happened. |

## Three names that are easy to confuse

1. **DNS name** · The name being looked up. DoH and DoT protect the exchange to the chosen resolver. The resolver still sees the question.
2. **TLS server name (SNI)** · A name normally sent during connection setup. Encrypted DNS alone does not conceal it. ECH can protect the inner name.
3. **HTTP authority** · The website named inside the HTTP request. HTTPS protects it on the way to the TLS endpoint.

A TLS fingerprint summarizes characteristics of the handshake. A browser fingerprint can include features visible to a page after it loads. [uTLS](https://github.com/refraction-networking/utls) is a library that can change the shape of a TLS client greeting. A matching pattern alone cannot prove which person or app generated it.

<details>
<summary>Why might a service deny a signed-in visitor after HTTPS succeeds?</summary>

A web application firewall (WAF) may apply anti-bot rules. A service might check source IP reputation, hosting-network classification, regional availability, sanctions restrictions, login status or paid access. Check the actual message and account entitlements. A 403 does not identify the rule.

</details>

[HTTP/3 reference](https://www.rfc-editor.org/rfc/rfc9114.html) · [Next · Diagnose a privacy report](../08-Privacy-and-Leaks/Leak-lab.md)
