[Foundation](./) · [All headings](../Topics.md)

# Who is the intermediary working for?

[Explore the Architecture Atlas](../Architecture-Atlas.html) · Download the raw HTML and open it locally. Compare forward proxy and reverse proxy to see who chooses the intermediary.

```mermaid
flowchart LR
 A["Browser"] --> B["Forward proxy"]
 B --> C["Reverse proxy"]
 C --> D["Origin server"]
```

The browser’s side chooses a **forward proxy** to send requests on its behalf. The website’s side chooses a **reverse proxy** to receive requests on behalf of its origin. Either can exist alone.

A **CDN** can run reverse proxies in many locations. An **edge** is a point where traffic enters that network. A cache can serve a saved copy without contacting the origin. A **shield** can mean another cache between edges and the origin. In my notes it also means putting a proxy in front of a VPS. Those are different jobs.

## Trace one request

Imagine a personal service hosted abroad. Read each row from left to right. A CDN must support the service’s traffic.

| Original design | Path from my device | Trade-off |
| --- | --- | --- |
| Direct | Foreign VPS | Fewest moving parts. The client learns the server address. |
| CDN | Edge → foreign VPS | Edge can serve cached content. Adds provider rules and trust. |
| Two-server bridge | Domestic relay → foreign VPS | Can change routing. Two servers to maintain. |
| A · CDN before foreign server | Domestic relay → edge → foreign VPS | Relay contacts the edge. Device still contacts the relay. |
| B · CDN before domestic server | Edge → domestic relay → foreign VPS | Device contacts the edge. The relay still needs a working onward route. |
| SSH tunnel | SSH server → selected service | Useful for a specific connection. Coverage depends on forwarding. |

**Domain fronting** involves different names at different stages of a request. Ordinary CDN proxying can use one consistent name. A diagram showing a CDN alone gives no evidence of fronting.

<details>
<summary>Do more hops always mean a slower connection?</summary>

Extra processing takes time, but routes can differ and a cache hit can remove an entire trip. Compare the same request several times. Separate first load from cached loads.

</details>

[Next · Domains and servers](../02-Hands-On/Infrastructure.md)
