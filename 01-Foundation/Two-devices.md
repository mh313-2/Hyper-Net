[Foundation](./) · [IP basics](01-IP-and-routers.md) · [Ports](03-Packets-and-ports.md)

# 2 · Two devices, one public IP

A phone and a laptop open the same website at the same moment. Both happen to choose TCP source port **51000**. The website listens on **443**. How will the router recognize each reply?

```mermaid
flowchart TD
 P["Phone · 192.168.1.23"] -->|"51000"| R["Home router · 203.0.113.8"]
 L["Laptop · 192.168.1.42"] -->|"51000"| R
 R -->|"40001"| W["Web server · 203.0.113.20 port 443"]
 R -->|"40002"| W
```

The arrow labels are **source ports** for outgoing traffic. All addresses and port choices are illustrative. Each row is a separate TCP connection to the same server.

| Device | Before translation | What the server sees |
| --- | --- | --- |
| Phone | `192.168.1.23:51000` | `203.0.113.8:40001` |
| Laptop | `192.168.1.42:51000` | `203.0.113.8:40002` |

The router keeps a temporary mapping. This common form of NAT translates ports as well as addresses. A router may keep an original port when it is available.

<details>
<summary>A reply arrives for 203.0.113.8:40002. Who gets it and on which port?</summary>

The laptop at <code>192.168.1.42:51000</code>. The reply came **from** server port 443. The router matches the return traffic against its mapping and restores the local destination.

</details>

<details>
<summary>Can two browser tabs share one connection?</summary>

Yes. HTTP/2 can carry multiple streams over a single TCP connection. The browser can match each response to its stream. A tab does not need its own public port.

</details>

**Draw it once** · Cover the table, swap the two public ports, then trace a reply for 40002 again. Now it goes to the phone. The stored mapping decides.

[Next · DNS](02-DNS.md) · [TCP reference](https://www.rfc-editor.org/rfc/rfc9293.html)
