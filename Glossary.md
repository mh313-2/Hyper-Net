[Study map](./) · [Original syllabus](Topics.md)

# Networking glossary

Use **Find in page** for an abbreviation. Follow a term to its lesson.

| Term | Meaning in this notebook |
| --- | --- |
| [ASN](06-IP-Intelligence/Report.md) | Autonomous System Number. Identifies a routing network, which may serve many customers. |
| [Authentication](04-Destination-Access/Eligibility.md) | Establishing which identity is signing in. |
| [Authorization](04-Destination-Access/Eligibility.md) | Deciding whether that identity can perform a particular action. |
| [CDN](01-Foundation/CDN.md) | Content delivery network. Distributed servers that can deliver content on behalf of an origin. |
| [CGNAT](06-IP-Intelligence/Addresses.md) | Carrier-grade NAT. A provider shares a public IPv4 address across multiple subscribers. |
| [CNAME](07-DNS-and-Shecan/Cache.md) | A DNS record pointing an alias to another name. |
| [DNS](01-Foundation/DNS-lookup.md) | Domain Name System. Maps names to records, including IP addresses. |
| [DoH](07-DNS-and-Shecan/) | DNS over HTTPS. Protects DNS traffic between the client and resolver using HTTPS. |
| [DoT](07-DNS-and-Shecan/) | DNS over TLS. Uses a dedicated TLS connection to a resolver. |
| [DPI](03-Egress-Filtering/Evidence.md) | Deep packet inspection. Examines details of traffic beyond basic addressing. |
| [ECH](05-Hyper-VPN/Profiles.md) | Encrypted ClientHello. Protects the inner TLS greeting when negotiated. |
| [Egress](03-Egress-Filtering/) | Traffic leaving a particular network. |
| [Exit IP](05-Hyper-VPN/Routes.md) | The public source address a destination observes for a tunneled connection. |
| [Fingerprint](08-Privacy-and-Leaks/) | A pattern of browser or connection characteristics that can help distinguish clients. |
| [HTTP 403](04-Destination-Access/) | A responder refused the request. The code alone does not identify the rule. |
| [HTTP 429](04-Destination-Access/Request-trace.md) | A rate limit was reached. The response may specify when to retry. |
| [ICE candidate](08-Privacy-and-Leaks/WebRTC.md) | A possible address and port for connecting peers. |
| [Ingress](04-Destination-Access/) | Traffic entering a particular network. A later application refusal may happen after traffic enters. |
| [IP reputation](06-IP-Intelligence/Reputation.md) | An assessment of activity associated with an address or network. It can differ by service. |
| [ISP](01-Foundation/01-IP-and-routers.md) | Internet service provider. The organization supplying connectivity. |
| [Kill switch](08-Privacy-and-Leaks/Android.md) | A control intended to block traffic when the required VPN path is unavailable. |
| [NAT](01-Foundation/Two-devices.md) | Network address translation. Rewrites addresses and often ports as traffic crosses networks. |
| [Prefix](06-IP-Intelligence/Report.md) | A group of IP addresses sharing a specified number of leading bits. |
| [Proxy](01-Foundation/Proxies.md) | An intermediary that makes or receives requests for another party. |
| [RDAP](06-IP-Intelligence/Report.md) | Registration Data Access Protocol. A way to look up registration records for internet resources. |
| [Smart DNS](07-DNS-and-Shecan/Smart-DNS.md) | A service that can give selected names different DNS answers to steer those connections. |
| [SNI](03-Egress-Filtering/Evidence.md) | Server Name Indication. A hostname carried in a TLS greeting to help select a site. |
| [STUN](08-Privacy-and-Leaks/WebRTC.md) | A protocol that can help a client discover its address as seen by a server. |
| [TCP](01-Foundation/03-Packets-and-ports.md) | Transmission Control Protocol. Delivers an ordered byte stream or reports failure. |
| [TLS](02-Hands-On/HTTPS.md) | Transport Layer Security. Protects traffic between endpoints and usually authenticates a server. |
| [TTL](07-DNS-and-Shecan/Cache.md) | Time to live. In DNS, the normal lifetime of a cached record, in seconds. |
| [TUN](05-Hyper-VPN/Routes.md) | A virtual network interface that handles IP packets. VPN software can use it to receive routed traffic. |
| [TURN](08-Privacy-and-Leaks/WebRTC.md) | A protocol for relaying traffic through a server when peers need an intermediary. |
| [UDP](01-Foundation/03-Packets-and-ports.md) | User Datagram Protocol. Sends individual messages without built-in retransmission. |
| [VPN](05-Hyper-VPN/) | Virtual private network. Routes selected traffic through a tunnel to another network. |
| [VPS](02-Hands-On/Hosting.md) | Virtual private server. A rented virtual machine you can administer. |
| [WAF](04-Destination-Access/) | Web application firewall. Applies rules to incoming web requests. |
| [WebRTC](08-Privacy-and-Leaks/Leak-lab.md) | Web Real-Time Communication. Browser technology for media and data connections that can expose candidate network addresses. |
