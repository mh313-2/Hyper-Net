[IP intelligence](./) · [Study map](../)

# 1 · Which IP is this?

**My phone shows one address, the VPN shows another, and a website shows a third. Is that a leak?** First label where each address was observed.

```mermaid
flowchart TD
 A["Phone on Wi-Fi · 192.168.1.23"] --> B["Home router"]
 B -->|"Tunnel to 198.51.100.7"| C["VPN entry"]
 C --> D["VPN exit · 203.0.113.8"]
 D -->|"HTTPS request"| E["Website edge · 192.0.2.44"]
```

These are fictional addresses. The diagram shows one tunneled IPv4 request. Entry and exit can be on the same machine.

| Observer | Address in this example | Question it answers |
| --- | --- | --- |
| Phone Wi-Fi settings | 192.168.1.23 | Which local address did my phone get? |
| VPN connection details | 198.51.100.7 | Which server did the tunnel contact? |
| Website edge receiving the request | 203.0.113.8 | Which address connected to the website? |
| Browser connecting to the site | 192.0.2.44 | Which destination handled my request? |

A separate IP-check website can report the source it saw on **its own visit**. A different app, address family or route may produce another result. A list of CDN destinations tells you little about your public source address.

## How many people can share one address?

- **Home NAT** · Your phone and laptop can use one public IPv4 through your router.
- **Carrier-grade NAT (CGNAT)** · A provider can share a public IPv4 across different homes or phones. The range 100.64.0.0 through 100.127.255.255 is reserved for shared address space. Seeing one such address is a clue that needs context.
- **Shared VPN exit** · Customers on different home networks can appear under one exit IP. A destination counting requests per address can group unrelated people together.

These arrangements can coexist. If the phone uses a VPN over a mobile connection, the carrier’s shared address can appear at the VPN entrance while the website sees the VPN exit.

<details>
<summary>Two people share one IP. Could the website still distinguish their accounts?</summary>

Yes. Independent logins, session cookies and separate connections can distinguish visits. An address-level limit can still affect both. [How ports keep replies separate](../01-Foundation/Two-devices.md)

</details>

<details>
<summary>IPv4 shows the VPN exit. IPv6 shows the original public address. What changed?</summary>

Two different address families were tested. If both requests were meant to use a full tunnel, this difference deserves a route check. A public IPv6 address observed remotely is different evidence from a local address merely listed by a browser. [Try the privacy lab](../08-Privacy-and-Leaks/Leak-lab.md)

</details>

[Shared address space](https://www.rfc-editor.org/rfc/rfc6598.html) · [Effects of sharing](https://www.rfc-editor.org/rfc/rfc6269.html) · [Next · Read a report](Report.md)
