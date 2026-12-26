[Hyper-VPN](../05-Hyper-VPN/) · [Folder map](../Topics.md)

# 03 · Egress filtering

**Stage 1** · [Find the last working step](Evidence.md). If other sites work and only one service refuses a request, [switch to Stage 2](../04-Destination-Access/).

**Egress** means leaving a network. **Ingress** means entering one. The same request leaves my network and enters the destination’s network. Either side can apply rules. Censorship can also occur between them.

```mermaid
flowchart TD
 A["Device"] --> B["Local network and ISP"]
 B --> C["Transit networks"]
 C --> D["Destination edge or firewall"]
 D --> E["Website or app"]
```

| Clue | Mechanisms to study | Other possible cause |
| --- | --- | --- |
| Name lookup fails or changes | Domain rules, DNS tampering, hijacking a query, poisoning cached answers | Old cache or different CDN answers |
| No route or timeout | IP or subnet blocking, changing blacklists, routing blackholes that discard traffic | Outage |
| Only one transport fails | Port or protocol filtering, UDP throttling | Server listens on TCP only |
| Connection stops during TLS | SNI inspection, TLS fingerprinting | Certificate or compatibility error |
| Transfer slows after connecting | Stateful tracking, traffic shaping | Congestion |
| Website returns a denial | Geography, sanctions policies, IP or ASN reputation, datacenter rules, web application firewall (WAF), anti-bot checks | Account permissions or subscription |

## Use OSI as a checklist

1. **Physical** · Is there a signal?
2. **Data link** · Is the device connected to the local network?
3. **Network** · Which address is the next destination, a VPS, CDN edge or relay? A block can cover a whole address range.
4. **Transport** · TCP 443 and UDP 443 are separate. A rule for UDP 51820 alone cannot identify every WireGuard connection.
5. **Session** · Does the failure affect a new or existing conversation?
6. **Presentation** · What information is visible during encryption setup?
7. **Application** · Did DNS or the website actually reply?

The last three jobs often overlap in TCP/IP. A firewall might belong to an ISP, a national network or the destination. Timing alone cannot identify its operator.

**DPI** examines traffic beyond basic addressing. **SNI** is a server name often visible in the TLS greeting. **Active probing** means making a separate connection to learn about a service. A passive observer only watches existing traffic.

<details>
<summary>Does a 403 mean my ISP blocked the IP?</summary>

A server or intermediary returned an HTTP response. Check who answered and whether the resource requires authentication or payment. A 403 alone cannot identify the policy.

</details>

[Compare protocols](../05-Hyper-VPN/Protocols.md) · [Run a real test](../09-Testing/Real-tests.md)

[Practice locating a failure](Evidence.md)
