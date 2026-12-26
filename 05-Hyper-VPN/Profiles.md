[Hyper-VPN](./) · [Vocabulary](Protocols.md)

# Read three profiles without importing them

Treat a profile name as a claim. These fictional labels are reading exercises. A working connection depends on what both endpoints implement.

## A · VLESS + Vision + REALITY + TCP + 443

| Part | What it describes |
| --- | --- |
| VLESS | The proxy protocol used between the client and server |
| Vision | A flow option that affects how supported traffic is handled |
| REALITY | A TLS-related security design in the Xray project |
| TCP | The transport for this connection |
| 443 | The server’s destination port |

<details>
<summary>What changes if the label ends in 8443 instead?</summary>

The described destination port changes. The server must accept traffic there. The number by itself proves nothing about encryption, compatibility or performance. TCP 443 and UDP 443 can also belong to different services.

</details>

## B · VLESS or Trojan / WebSocket or gRPC / CDN

Read each “or” as a choice. VLESS and Trojan describe proxy protocols. WebSocket allows two-way messaging over a persistent connection. gRPC organizes conversations as remote calls and streams, commonly over HTTP/2. A CDN describes infrastructure.

**Draw a boundary** wherever a component must understand the conversation. If a CDN terminates HTTPS, it needs to support the web traffic used on that leg. Its connection to the origin is a separate question.

<details>
<summary>Is multiplexing another server?</summary>

No. Multiplexing means sharing one connection among independent logical streams. Imagine pages A and B using separate streams on one HTTP/2 connection. The number of streams tells you nothing about the number of physical servers.

</details>

## C · XHTTP + REALITY ± ECH

This original heading raises a compatibility question. [XHTTP](https://github.com/XTLS/Xray-core/discussions/4113) concerns how data travels over HTTP. [REALITY](https://github.com/XTLS/REALITY) concerns connection security. [ECH](https://www.rfc-editor.org/rfc/rfc9849.html) protects the inner TLS ClientHello, including its server name when successfully negotiated. A CDN changes where a request is handled. The label alone cannot establish that a given combination works.

## Compare two UDP-based designs

[WireGuard](https://www.wireguard.com/) carries IP packets in an encrypted tunnel over UDP. [Hysteria 2](https://v2.hysteria.network/docs/developers/Protocol/) is a proxy based on QUIC over UDP and can carry TCP and UDP traffic. The original “Historia” spelling remains unconfirmed. Compare **what goes inside** and **how it travels outside**.

## One port, many profiles

Imagine three saved profiles. A and B point to the same host and port but use different accounts. C uses the same port number at another host.

- [ ] Count the distinct host and port pairs.
- [ ] Decide whether the labels prove there are three physical servers.
- [ ] Explain what a subscription refresh does.

<details>
<summary>Reveal the answer</summary>

There are two pairs. A single listener may serve many users. Several names may lead to the same machine, and one name can lead to several machines. A subscription link retrieves profile information. Refreshing the list does not test whether each profile works. Keep links, QR codes, credentials and raw profile exports private.

</details>

[WebSocket reference](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) · [gRPC introduction](https://grpc.io/docs/what-is-grpc/introduction/) · [Next · Filtering](../03-Egress-Filtering/)
