# Hyper-Net

**I need a VPN because of local censorship. Can I still use the websites I depend on?**

[Start with a failed visit](03-Hyper-VPN/Website-access.md) · [Amazon, Oracle and OpenRouter cases](04-Testing/Service-cases.md) · [All 171 headings](Topics.md)

## Two stages, one outcome

```mermaid
flowchart TD
 A["1 · Get through local restrictions"] --> B{"Can I reach the wider web through my VPN?"}
 B -->|No| C["Check DNS, routing and tunnel stability"]
 B -->|Yes| D["2 · Use the target website"]
 D --> E{"Can I finish my usual task?"}
 E -->|No| F["Find the first failed step"]
 F --> G["Connection or browser problem"]
 F --> H["Challenge or network reputation"]
 F --> I["Account, policy or service error"]
 E -->|Yes| J["Check reliability across normal visits"]
```

**Stage 2 is my priority.** A shared exit may carry the history of strangers. A website may classify the entire network as hosting infrastructure or ask for extra verification. A successful connection still leaves the question of whether I can use my account.

| What happened? | Where to start |
| --- | --- |
| Many unrelated sites fail too | [Stage 1 · Trace the tunnel](03-Hyper-VPN/Routes.md) and [find the last successful step](03-Hyper-VPN/Evidence.md) |
| One site challenges me repeatedly | [Stage 2 · Website access](03-Hyper-VPN/Website-access.md) |
| A checker labels my address as hosting or risky | [IP classification and reputation](05-Residential-IP/) |
| My time zone, public IP and WebRTC results disagree | [Interpret the signals](03-Hyper-VPN/Leak-lab.md) |
| The homepage opens but my task fails | [Real service cases and scorecard](04-Testing/Service-cases.md) |

**Measure progress per service.** Count completed tasks, record how often verification appears and note where failures happen. Keep the VPN on when it is necessary. A blocked direct connection is not a useful baseline.

## Learning library

| Branch | What I want to understand |
| --- | --- |
| [01 · Foundation](01-Foundation/) | How do layers, IPs, ports, DNS, proxies and CDNs fit together? |
| [02 · Hands-On](02-Hands-On/) | What do I control on a VPS, a domain and a managed service? |
| [03 · Hyper-VPN](03-Hyper-VPN/) | Why can a site still refuse my visit after the tunnel works? |
| [04 · Testing](04-Testing/) | Which tasks actually work on Amazon, Oracle and OpenRouter? |
| [05 · Residential IP ⭐](05-Residential-IP/) | How do network ownership, reputation and location differ? |
| [06 · DNS & Shecan ⭐](06-DNS-and-Shecan/) | What changes when I change my resolver? |
| [07 · Other tools](07-Other-Tools/) | How can I tell what a tool actually changes? |

[VPN says connected but a site fails? Choose a symptom](03-Hyper-VPN/Checkpoint.md)

[Compare two connections in the offline lab](04-Testing/Compare.html) · [How to use it](04-Testing/)

## Pick a route through the map

- **Fill a gap** · [DNS](01-Foundation/02-DNS.md) → [lookup](02-Hands-On/) → [Shecan](06-DNS-and-Shecan/).
- **Compare designs** · [Proxy roles and routes](01-Foundation/05-Architectures.md) → [protocols](03-Hyper-VPN/Protocols.md) → [tests](04-Testing/).
- **Explain a failed visit** · [Filtering](03-Hyper-VPN/Filtering.md) → [privacy checks](03-Hyper-VPN/Privacy.md) → [IP reputation](05-Residential-IP/).

Use the [folder map](Topics.md) as a syllabus. A heading can be a question, a hypothesis or a reminder. Follow its study link for context. When adding a new empty topic, write its question in the map so Git keeps it.
