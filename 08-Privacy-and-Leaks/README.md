[Hyper-VPN](../05-Hyper-VPN/) · [Folder map](../Topics.md)

# 08 · Privacy and leaks

[Interpret a sample leak report](Leak-lab.md) · [Separate a privacy issue from a site refusal](../04-Destination-Access/)

Write the intended rule first. “All apps should use this tunnel” and “only my browser should use this proxy” predict different results.

| Check | What to observe |
| --- | --- |
| IPv4 and IPv6 | Does either address family take an unexpected route? |
| DNS provider | Which resolver answered? Browser DoH may override OS DNS. The resolver name alone cannot prove the route. |
| WebRTC | Does a call expose an unexpected public address? A private local address alone proves little. |
| OS and apps | Compare browser, other apps and system traffic. Check proxy scope and split tunneling. |
| Interruption | With harmless test traffic, check whether a kill switch stops traffic if the tunnel drops. Check sleep and battery saver separately. |
| Browser state | Cookies can retain a session. Cache can serve an old response. Search settings can affect localization. |
| Fingerprints | Browser metadata, time zone and TLS greeting patterns can distinguish clients. Fingerprint spoofing or app patchers can introduce inconsistencies and security risks. |
| Account and behavior | Email, Google sign-in, existing sessions and usage patterns can link visits. No login method proves a user is legitimate. |

**Example** · My exit IP changed but the site remembered my account. A session cookie can explain both observations. I need separate evidence before claiming a network leak.

[DNS over VPN, DoH and DoT](../07-DNS-and-Shecan/) · [Residential addresses and reputation](../06-IP-Intelligence/)

[Interpret a sample privacy report](Leak-lab.md)
