# Hyper-Net

[**Read the lessons online**](https://mh313-2.github.io/Hyper-Net/) · [Interactive Atlas](https://mh313-2.github.io/Hyper-Net/atlas/)

I use a VPN because of local censorship. **Can I finish the task I came for, even when the tunnel is working?**

[Free diagnostic toolkit](10-Other-Tools/Diagnostics.md) · [Start with a website that refused me](04-Destination-Access/) · [Record a visit](09-Testing/Dashboard.md) · [Glossary](Glossary.md) · [Original 171 headings](Topics.md)

**Start here** · [What would a better connection actually fix?](04-Destination-Access/What-to-test.md) Check eligibility before comparing networks.

**[Open the interactive Architecture Atlas](https://mh313-2.github.io/Hyper-Net/atlas/)** · [Download the offline copy](https://github.com/mh313-2/Hyper-Net/raw/refs/heads/main/Architecture-Atlas.html). Trace a visit, select a component or compare any two of 11 designs.

[![Two-server relay with separate entry and exit, DNS and session branches](Atlas-preview.svg)](https://mh313-2.github.io/Hyper-Net/atlas/)

## Two stages of one visit

```mermaid
flowchart TD
 A["Keep my VPN connected"] --> B{"1 · Can I reach several unrelated sites?"}
 B -->|No| C["Check the local network, DNS and tunnel"]
 B -->|Yes| D{"2 · Did my target task finish?"}
 D -->|Yes| E["Record success and any verification"]
 D -->|No| F{"What was the last step?"}
 F --> G["No response · check the route to this host"]
 F --> H["Challenge · check the browser and connection"]
 F --> I["Denial · read the account or policy message"]
```

**Stage 2 is the priority.** A VPN can work while one destination still fails. Keep the connection you need and start with the actual symptom.

| What happened? | Go directly to |
| --- | --- |
| A verification page keeps coming back | [Challenge loops](04-Destination-Access/Verification.md) |
| A checker calls my IP risky or identifies a datacenter | [Free IP checks](06-IP-Intelligence/Free-checks.md) |
| My browser time zone and exit country differ | [Browser and account clues](08-Privacy-and-Leaks/Browser.md) |
| The homepage opens but one button fails | [Read a single request](04-Destination-Access/Request-trace.md) |
| Amazon, Oracle or OpenRouter opens but my task fails | [Four service cases](04-Destination-Access/Cases.md) |
| Several unrelated sites fail | [Find the last successful step](03-Egress-Filtering/Evidence.md) |

[Practice · Three websites, one VPN session](06-IP-Intelligence/Case-lab.md) · [Read a sample IP report](06-IP-Intelligence/Report.md)

[Shecan vs Smart DNS vs WhiteDNS](10-Other-Tools/DNS-tools.md) · [Practical comparison](07-DNS-and-Shecan/Compare.md)

[Free options without a device abroad](10-Other-Tools/No-remote-device.md) · [Residential connections](10-Other-Tools/Residential.md) · [Estimate the speed limit](10-Other-Tools/Residential-test.md)

## Ten chapters

The numbers organize the shelf. Follow any question across chapters.

| Chapter | Question |
| --- | --- |
| [01 · Foundation](01-Foundation/) | How do IP, ports, DNS and proxies fit together? |
| [02 · Hands-On](02-Hands-On/) | What do a domain, server and certificate each do? |
| [03 · Egress filtering](03-Egress-Filtering/) | Where can my connection stop on the way out? |
| [04 · Destination access](04-Destination-Access/) | Why can a website still refuse a legitimate visit? |
| [05 · Hyper-VPN](05-Hyper-VPN/) | What path does each app use? |
| [06 · IP intelligence](06-IP-Intelligence/) | What does a network label actually establish? |
| [07 · DNS & Shecan](07-DNS-and-Shecan/) | What changes when a resolver changes? |
| [08 · Privacy and leaks](08-Privacy-and-Leaks/) | Did traffic leave the route I intended? |
| [09 · Testing and diagnostics](09-Testing/) | How often can I finish a real task? |
| [10 · VPN & networking ecosystem](10-Other-Tools/) | Which diagnostic, DNS or residential connection option fits my problem? |

## Three ways to study

- **Understand** · [Trace a lookup](01-Foundation/DNS-lookup.md) → [read the packet path](05-Hyper-VPN/Routes.md) → [interpret the exit](06-IP-Intelligence/).
- **Practice** · [Run a local site](02-Hands-On/Local-site.md) → [inspect HTTPS](02-Hands-On/HTTPS.md) → [diagnose a visit](04-Destination-Access/Checkpoint.md).
- **Evaluate** · [Pick a task](09-Testing/Service-cases.md) → [record results privately](09-Testing/Dashboard.md) → [compare stability](09-Testing/Performance.md).

[Original materials](Archive/) · [Lesson template](Lesson-template.md) · [Previous seven-chapter layout](https://github.com/mh313-2/Hyper-Net/tree/f3bfef3d7dd867898659d9ac7a42b426285a790c)
