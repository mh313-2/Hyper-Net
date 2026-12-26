# Hyper-Net

A personal map of how the internet works. Follow one question through the whole notebook.

**What happens when I open `https://example.com/`?**

```mermaid
flowchart TD
  A["I type example.com"] --> B{"Address already saved?"}
  B -->|No| C["Ask DNS for an IP address"]
  C --> D["Connect to the server"]
  B -->|Yes| D
  D --> E["Set up an encrypted connection"]
  E --> F["Request the page"]
  F --> G["Browser displays the response"]
```

This is a simplified first visit. Your router carries traffic along the way. DNS helps find the address, then the browser uses it.

## Study map

| Stop | One question | Try it |
| --- | --- | --- |
| **01** [Foundation](01-Foundation/) | How does my device reach a website? | Draw the path from memory. |
| **02** [Hands-On](02-Hands-On/) | What can I see on my own device? | Look up a real address. |
| **03** [Hyper-VPN](03-Hyper-VPN/) | What changes when I use a VPN? | Compare two routes. |
| **04** [Testing](04-Testing/) | Where might a connection be failing? | Change one thing and retest. |

### Start here · 10 minutes

- [ ] [IP and routers](01-Foundation/01-IP-and-routers.md) · Identify my device and its way out.
- [ ] [DNS](01-Foundation/02-DNS.md) · Explain how a name becomes an address.
- [ ] [First experiment](02-Hands-On/) · Find an address for `example.com`.

**Stop here for today** if you can explain why your browser still needs an IP address when you already know the website’s name.

<details>
<summary>Check my explanation</summary>

A name is convenient for people. IP addresses help networks deliver packets. DNS can supply one or more addresses for a name. The browser can then contact a server at one of those addresses.

</details>

---

[Archive](Archive/) holds my original notes, diagrams and screenshots for later. No prerequisites hiding in there.
