[Hyper-VPN](./) · [IP and ports](../01-Foundation/Two-devices.md)

# Follow one packet through a VPN

Suppose a phone opens an HTTPS page. The site is at **203.0.113.20** and the VPN server is at **198.51.100.7**. These are example addresses. Imagine a full IP tunnel with one server and a typical shared IPv4 exit.

## Look at the packet twice

```mermaid
sequenceDiagram
 participant A as Browser
 participant V as Phone VPN
 participant S as VPN server
 participant W as Website
 A->>V: IP packet for the website
 V->>S: Encrypted packet addressed to the VPN server
 S->>W: Forward using the exit address
 W-->>S: Return the HTTPS response
 S-->>V: Encrypted return traffic
 V-->>A: Deliver the reply
```

| Where I look | Destination I see | Why |
| --- | --- | --- |
| Inside the phone before wrapping | 203.0.113.20 | The browser wants the website. |
| On the Wi-Fi link after wrapping | 198.51.100.7 | The outer packet carries the encrypted inner packet to the VPN. |
| After the VPN server unwraps it | 203.0.113.20 | The server forwards the traffic toward the website. |

The website sees the **exit** as the network source. The entry and exit addresses can differ. The VPN server removes its own encryption. Ordinary HTTPS remains protected until the website’s TLS endpoint.

<details>
<summary>Does my internet provider see nothing?</summary>

It sees traffic to the VPN server, including timing and volume. It can also see any traffic sent outside the tunnel. DNS deserves its own check. A VPN operator can see onward destinations and may handle DNS, even though HTTPS protects the page contents.

</details>

## Two servers can mean different things

Imagine a domestic server in Iran and a second server in the US. Geography alone tells us little about how they connect.

| Design | Where connections end | What to draw |
| --- | --- | --- |
| Two consecutive relay legs | The first leg ends at A. A starts another toward B. | Phone → A, then A → B |
| VPN over VPN | The phone’s inner tunnel reaches B inside an outer tunnel to A for the first part of the trip. | Outer tunnel ends at A. Inner tunnel continues to B. |
| SSH local forwarding | SSH connects to a remote host, which connects onward for a selected local port. | One app → local port → SSH host → service |

**Why distinguish them?** In the nested example, A can see the connection to B but cannot unwrap B’s inner tunnel. In the relay example, A handles the transition between legs. Neither design implies that A can decrypt the website’s HTTPS content.

<details>
<summary>Can one leg use TCP and another use UDP?</summary>

Yes. A relay can accept a TCP connection and carry its data over a different transport on the next leg. A tunnel can also carry inner TCP packets inside outer UDP packets. The first case changes connections at a relay. The second wraps one packet inside another.

</details>

## Which traffic enters?

- **Full tunnel** aims to cover all supported traffic. Check IPv4, IPv6 and DNS separately.
- **Split tunnel** deliberately includes or excludes selected apps or destinations.
- **Forward proxy** handles requests from apps configured to use it.
- **Cloudflare WARP** is a product name. A DNS-only mode changes DNS handling. A traffic-tunneling mode can carry application traffic too. Check the active mode and exclusions in the [client mode guide](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/modes/).

[Next · Protocol vocabulary](Protocols.md) · [Try the leak lab](../08-Privacy-and-Leaks/Leak-lab.md)
