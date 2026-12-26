[Study map](../) · [Original folder names](../Topics.md)

# 01 · Foundation

**One browser visit, eight ways to look at it.** Imagine opening `https://example.com/news` on your phone. Each lesson answers a different question about that trip.

```mermaid
flowchart TD
 L["1 · OSI layers"] --> I["2 · IP and ports"]
 I --> D["3 · DNS"]
 D --> W["Follow one HTTPS request"]
 W --> P["4 · Forward proxy"]
 P --> R["5 · Forward vs reverse"]
 R --> C["6 · CDN and shield"]
 R --> A["7 · IP reputation"]
 C --> T["8 · Architecture trade-offs"]
 A --> T
```

| Original topic | Can I explain this without looking? |
| --- | --- |
| 1 · [OSI and TCP/IP](Layers.md) | Why can Wi-Fi work while a website fails? |
| 2 · [IP and routers](01-IP-and-routers.md) · [Packets and ports](03-Packets-and-ports.md) | How can two devices share a public IP and both get the right replies? |
| 3 · [DNS](02-DNS.md) · [Trace a lookup](DNS-lookup.md) | Where does a resolver get the answer? |
| 4 · [Forward proxy](Proxies.md) | Which machine connects on my behalf? |
| 5 · [Forward vs reverse](Proxies.md) | Can both appear on the same trip? |
| 6 · [CDN and shield](CDN.md) | When does a request reach the origin? |
| 7 · [IP reputation and challenges](../06-IP-Intelligence/) | How can an address be reachable yet refused? |
| 8 · [Architecture trade-offs](05-Architectures.md) | What changes if the CDN moves to the other side of a relay? |

**Choose your starting point**

- If DNS still feels abstract, [trace a lookup](DNS-lookup.md) and [try one](../02-Hands-On/).
- To connect the first three topics, [follow an HTTPS request](04-The-web.md), then [trace two devices](Two-devices.md).
- To find gaps quickly, [take the checkpoint](Checkpoint.md) and follow only the links you need.
