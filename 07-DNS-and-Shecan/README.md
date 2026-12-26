[Study map](../) · [Original headings](../Topics.md)

# 07 · DNS & Shecan ⭐

**How can changing DNS affect one website while an IP checker looks exactly the same?**

Your browser asks for an address for each hostname it needs. A selective DNS service can answer some names differently. Your IP checker may follow its usual path while a request to another name goes elsewhere.

```mermaid
flowchart TD
 A["I open a website"] --> B{"Do I need a fresh address?"}
 B -->|Yes| C["Ask the active resolver"]
 B -->|No| D["Use a saved answer or connection"]
 C --> E["Contact the selected endpoint"]
 D --> E
 E --> F["Check HTTPS and request the page"]
 F --> G{"Did my actual task finish?"}
 G -->|Yes| H["Record success for this task"]
 G -->|No| I["Find the first failed request"]
```

| My question | Lesson |
| --- | --- |
| Why am I getting an old answer? | [1 · Recursion and caching](Cache.md) |
| How can DNS affect a later connection? | [2 · Smart DNS, proxies and VPNs](Smart-DNS.md) |
| What does Shecan actually document? | [3 · Read the provider’s claims](Shecan.md) |
| Can I check my understanding while keeping the VPN on? | [4 · Follow a three-host visit](Lab.md) |

[Compare Shecan, Smart DNS and WhiteDNS](../10-Other-Tools/DNS-tools.md) · [WhiteDNS source walkthrough](WhiteDNS.md) · [Practical test](Compare.md)

## Where this fits in Hyper-Net

**Stage 1 · Local access.** Shecan says domestic filtering remains in place. Keep your required VPN active during these lessons.

**Stage 2 · Destination access.** A service may load its homepage, use a second hostname for login and request data from a third. Track the exact action that failed. A DNS answer cannot grant account permissions.

**Quick path** · [First DNS lookup](../01-Foundation/DNS-lookup.md) → [resolver versus route](../08-Privacy-and-Leaks/DNS-path.md) → [one failed button](../04-Destination-Access/Request-trace.md).

[Shecan FAQ in Persian](https://shecan.ir/faq/) · [Record a real visit](../09-Testing/Dashboard.md)
