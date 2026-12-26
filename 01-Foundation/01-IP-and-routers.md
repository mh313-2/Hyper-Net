[Study map](../) / [Foundation](./)

# Where does my traffic go?

An **IP address** is a network address used to deliver data. Your phone can have different addresses on home Wi-Fi and mobile data.

```mermaid
flowchart TD
  A["Phone · 192.168.1.23"] --> R["Home router · 192.168.1.1"]
  B["Laptop · 192.168.1.42"] --> R
  R --> I["Internet provider"]
  I --> S["Website server"]
```

Imagine both devices open the same website on a typical home IPv4 network.

| What you see | What it means |
| --- | --- |
| Phone IP · `192.168.1.23` | The phone’s private address on this Wi-Fi. |
| Gateway · `192.168.1.1` | The router’s local address. Devices send traffic here to reach other networks. |
| Public IP · e.g. `203.0.113.8` | An example of the shared address a website might see. |

The router uses **NAT** (network address translation) to rewrite addresses and keep track of replies. Your provider may also do this. The addresses above are illustrative.

**Try it.** Open your connected Wi-Fi network’s details. Look for *IP address* and *Router* or *Gateway*. Leave the settings unchanged.

<details>
<summary>Can a phone in another home also use 192.168.1.23?</summary>

Yes. Separate home networks can reuse private addresses. Two devices on the same local network need distinct addresses to communicate reliably.

</details>

<details>
<summary>Why do some addresses contain letters and colons?</summary>

You probably found IPv6, such as <code>2001:db8::23</code>. IPv4 uses dotted numbers. Both address formats can be active together. IPv6 devices often have their own globally routable addresses.

</details>

[Next · How DNS finds a website →](02-DNS.md)
