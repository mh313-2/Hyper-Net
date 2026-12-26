[Hyper-VPN](./) · [Folder map](../Topics.md)

# Read a configuration in pieces

Start with **VLESS + Vision + REALITY + TCP + 443**. Each label answers a different question. This example is vocabulary, not a compatibility guarantee.

| Question | Labels in the notes |
| --- | --- |
| Which proxy protocol? | VLESS or Trojan |
| How is the stream handled? | Vision is a flow option in certain VLESS configurations. |
| How is the connection secured? | TLS or a project-specific design such as [REALITY](https://github.com/XTLS/REALITY) |
| How are messages carried? | WebSocket keeps a two-way channel open. gRPC uses remote calls, commonly over HTTP/2. XHTTP is an HTTP-based transport. |
| Which underlying transport and port? | TCP or UDP, with a port number such as 443. A different port changes the endpoint. |
| Can streams share a connection? | Multiplexing (Mux) carries multiple logical streams together. |

## Questions behind the original combinations

- **TCP + REALITY, 443 or another port** · A port number alone cannot prove the traffic is HTTPS.
- **VLESS or Trojan, WebSocket or gRPC, CDN** · Which endpoint terminates TLS? Which application traffic does the CDN support?
- **XHTTP, REALITY and ECH** · Check support separately. [ECH](https://www.rfc-editor.org/rfc/rfc9849.html) encrypts the inner TLS greeting. A CDN changes where a connection goes. These solve different problems.
- **SNI spoofing, domain fronting and uTLS** · A claimed server name, routing by different names and the shape of a TLS greeting are separate concepts. uTLS is a library for generating different TLS client greetings. [Original notes](../Archive/Filtering/)

## Draw each leg separately

A device in Iran might use a TCP connection to a domestic relay. A second connection from that relay to a US server might use UDP. WireGuard uses UDP. Hysteria uses QUIC over UDP. “Historia” in the folder map may mean Hysteria. Verify the spelling against the original app.

| Term | What to draw |
| --- | --- |
| SSH tunnel | A selected connection carried inside SSH |
| VPN over VPN | One tunnel carried inside another, distinct from two consecutive relay connections |
| Cloudflare WARP | Check the [client mode](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/configure/modes/) before assuming which traffic is covered. |
| One port, multiple configs | Several profiles can point to one listener. Profiles may differ in user credentials or routing. |
| Subscription link | A way to retrieve profiles. Treat it like a password and keep it out of public notes. |

[Practice with three profiles](Profiles.md) · [Compare routes](../01-Foundation/05-Architectures.md) · [Check for leaks](../08-Privacy-and-Leaks/)
