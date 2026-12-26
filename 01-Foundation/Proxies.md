[Foundation](./) · [HTTPS refresher](04-The-web.md)

# 4–5 · Who chose the proxy?

Imagine a school sets a web proxy in your browser. The website you visit also uses a reverse proxy. Both can be part of the same visit.

```mermaid
sequenceDiagram
 participant B as Browser
 participant F as School forward proxy
 participant R as Website reverse proxy
 participant O as Origin
 B->>F: Open a tunnel to the website on port 443
 F->>R: Open a connection
 F-->>B: Tunnel ready
 B->>R: HTTPS through the tunnel
 R->>O: Request page on a separate connection
 O-->>R: Page
 R-->>B: HTTPS response through the tunnel
```

The long arrows show the encrypted conversation. Its bytes still pass through the school proxy. This example uses HTTP CONNECT without TLS inspection, with TLS ending at the website’s reverse proxy.

| Question | Forward proxy | Reverse proxy |
| --- | --- | --- |
| Who selected it? | The client side, here the school | The website operator |
| Who does it connect to? | The requested destination | An origin selected by the operator |
| What can it read here? | Tunnel destination, port, timing and volume | The HTTP request, including its path |
| Why use it? | Apply a school network policy | Distribute requests across servers |

**Try changing one thing.** Remove the school proxy. The website’s reverse proxy is still there. Now remove only the website proxy instead. The school proxy still handles the browser’s tunnel.

<details>
<summary>Does the origin necessarily see the school’s public address as its network peer?</summary>

No. Its immediate peer in the diagram is the reverse proxy. A trusted reverse proxy may also pass along client information in HTTP headers. A network peer and a reported client address can differ.

</details>

<details>
<summary>Does setting a browser proxy automatically include a game or email app?</summary>

No. Each app may handle proxy settings differently. Check which traffic the setting actually covers.

</details>

[Next · CDN and shield](CDN.md) · [HTTP CONNECT reference](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.6)
