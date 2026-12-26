[Hyper-VPN](../05-Hyper-VPN/) · [Folder map](../Topics.md)

# 08 · Privacy and leaks

**My VPN exit is in Germany. My phone still shows Tehran time. Did my connection leak?**

A time zone describes a device setting. To investigate a routing leak, identify which connection was supposed to use the VPN and what evidence you have about its path.

```mermaid
flowchart TD
 A["What did the report show?"] --> B["Public IP or WebRTC address"]
 A --> C["DNS provider"]
 A --> D["Time zone or familiar account"]
 B --> E["Check the app, address family and observer"]
 C --> F["Separate resolver choice from route"]
 D --> G["Check device settings and stored state"]
 E --> H["Compare with the intended policy"]
 F --> H
 G --> I["Investigate the website response separately"]
 H --> I
```

| Start with your symptom | Lesson |
| --- | --- |
| Several addresses appear during a call | [WebRTC and IPv6](WebRTC.md) |
| The browser lists a different DNS service | [Resolver versus route](DNS-path.md) |
| A site remembers me or shows a familiar region | [Browser and account clues](Browser.md) |
| Behavior changes after sleep or switching apps | [Android, split tunnels and interruptions](Android.md) |
| I want to practice without visiting a checker | [Five cases](Checkpoint.md) · [Sample report](Leak-lab.md) |

## Decide what should happen

Write the intended rule first. “All apps should use this tunnel” and “only my browser should use this proxy” predict different results.

| Check | What to observe |
| --- | --- |
| IPv4 and IPv6 | Does either address family take an unexpected route? |
| DNS provider | Which resolver answered? Browser DoH may override OS DNS. The resolver name alone cannot prove the route. |
| WebRTC | Does a call expose an unexpected public address? A private local address alone proves little. |
| OS and apps | Compare browser, other apps and system traffic. Check proxy scope and split tunneling. |
| Interruption | Review the interruption policy. A successful reconnection leaves the gap in between unknown. |
| Browser state | Cookies can retain a session. Cache can serve an old response. Search settings can affect localization. |
| Fingerprints | Browser metadata, time zone and TLS greeting patterns can distinguish clients. Fingerprint spoofing or app patchers can introduce inconsistencies and security risks. |
| Account and behavior | Email, Google sign-in, existing sessions and usage patterns can link visits. No login method proves a user is legitimate. |

**Example** · My exit IP changed but the site remembered my account. A session cookie can explain both observations. I need separate evidence before claiming a network leak.

[DNS over VPN, DoH and DoT](../07-DNS-and-Shecan/) · [Residential addresses and reputation](../06-IP-Intelligence/)

[Interpret a sample privacy report](Leak-lab.md)
