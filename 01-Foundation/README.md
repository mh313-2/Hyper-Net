[← Study map](../)

## The eight original branches

| Topic | Study question |
| --- | --- |
| 1 · OSI layers | Which job belongs to each layer? See the expandable table below. |
| 2 · [IP](01-IP-and-routers.md) & [ports](03-Packets-and-ports.md) | Which destination and which service? |
| 3 · [DNS](02-DNS.md) | Where did this address come from? |
| 4 · [Forward proxy](05-Architectures.md) | Who sends the request for me? |
| 5 · [Forward vs reverse](05-Architectures.md) | Which side chose the intermediary? |
| 6 · [CDN, shield and reverse proxy](05-Architectures.md) | Which server receives the connection first? |
| 7 · [Clean IP, reputation and challenges](../05-Residential-IP/) | Reachable from where, trusted by whom? |
| 8 · [Architectures and trade-offs](05-Architectures.md) | What does each extra hop change? |


# 01 · Foundation

Start with the first two questions. Return for the others after trying a DNS lookup.

| Order | Question | Key idea |
| --- | --- | --- |
| 1 | [Where does my traffic go?](01-IP-and-routers.md) | Device → router → internet |
| 2 | [How do I find a website?](02-DNS.md) | Name → IP address |
| 3 | [How does data travel?](03-Packets-and-ports.md) | Packets, ports, TCP and UDP |
| 4 | [How does a page arrive?](04-The-web.md) | Browser, HTTPS and server |

<details>
<summary>Where does the OSI model fit?</summary>

Use it to sort questions as they come up. Read from the top down when sending data.

| OSI layer | Question |
| --- | --- |
| 7 · Application | What does the browser ask for? |
| 6 · Presentation | How is information represented? |
| 5 · Session | How is a conversation maintained? |
| 4 · Transport | How does data reach the right service? |
| 3 · Network | Which IP address are we heading for? |
| 2 · Data link | How do we reach the next device on this network? |
| 1 · Physical | How do signals travel over air, copper or fiber? |

The internet’s TCP/IP model groups several of these jobs together. Real protocols can span layers. [Original diagrams](../Archive/OSI/)

</details>

[Try a lookup →](../02-Hands-On/)
