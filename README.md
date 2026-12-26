# Hyper-Net

My personal networking notebook. **When I open a website, what path does the connection take, who can see what, and how can I check my assumptions?**

[Local website lab](02-Hands-On/Local-site.md) · [Foundation checkpoint](01-Foundation/Checkpoint.md) · [Original folder map · 171 headings](Topics.md) · [First DNS experiment](02-Hands-On/) · [Original files](Archive/)

```mermaid
flowchart TD
 A["01 · Foundation"] --> B["02 · Hands-On"]
 A --> C["05 · Residential IP"]
 A --> D["06 · DNS and Shecan"]
 B --> E["03 · Hyper-VPN"]
 E --> F["04 · Testing"]
 C --> F
 D --> F
 F --> G["07 · Other tools"]
```

## Choose a question

| Branch | What I want to understand |
| --- | --- |
| [01 · Foundation](01-Foundation/) | How do layers, IPs, ports, DNS, proxies and CDNs fit together? |
| [02 · Hands-On](02-Hands-On/) | What do I control on a VPS, a domain and a managed service? |
| [03 · Hyper-VPN](03-Hyper-VPN/) | How do tunnels, filtering, protocols and privacy interact? |
| [04 · Testing](04-Testing/) | Can I reproduce a problem on a real service? |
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
