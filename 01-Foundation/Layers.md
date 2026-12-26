[Foundation](./) · [Original diagrams](../Archive/OSI/)

# 1 · Wi-Fi works. Why won’t the page open?

Your phone shows full Wi-Fi bars. Your browser says **server name could not be found**. Both observations can be true. They describe different parts of the same trip.

| OSI layer | Job during the visit | TCP/IP model |
| --- | --- | --- |
| 7 · Application | DNS asks for an address. HTTP asks for a page. | Application |
| 6 · Presentation | Represent the data, such as encoding text into bytes. | Application |
| 5 · Session | Manage an ongoing conversation between applications. | Application |
| 4 · Transport | Deliver data between endpoints using ports, for example over TCP. | Transport |
| 3 · Network | Use IP addresses to move packets across networks. | Internet |
| 2 · Data link | Move a frame over one link, such as the Wi-Fi hop. | Link |
| 1 · Physical | Carry bits using radio, light or electrical signals. | Link |

These are two ways to organize the jobs. In an actual browser, one protocol or library may do several jobs. You do not need to identify seven separate programs.

## Zoom in on one packet

Imagine an HTTPS visit using TCP. After encryption, a small piece of the data travels like this.

```mermaid
flowchart TD
 A["Part of the encrypted request"] --> B["TCP segment · adds ports and sequence information"]
 B --> C["IP packet · adds source and destination IPs"]
 C --> D["Wi-Fi frame · adds local delivery information"]
 D --> E["Radio signal"]
```

Adding these wrappers is **encapsulation**. At the router, the incoming link wrapper comes off. The router checks the IP destination and builds a new wrapper for the next link. The browser at the other end of a reply eventually gets the page data back.

<details>
<summary>Which address matters first when the website is far away?</summary>

Both matter at once. The IP packet names the remote destination. The local frame gets the packet toward the gateway. Knowing where the final destination is does not put it on your Wi-Fi network.

</details>

<details>
<summary>The browser received HTTP 404. Should I start by checking the Wi-Fi signal?</summary>

For a fresh network response, a server answered. Check the requested path first. A local cache can also supply an old response, so repeat with a fresh request if needed.

</details>

[Next · IP and routers →](01-IP-and-routers.md)
