[Chapter 10](./) · [DNS basics](../07-DNS-and-Shecan/) · [Practical test](../07-DNS-and-Shecan/Compare.md)

# Shecan, Smart DNS and WhiteDNS

**Smart DNS is a design. Shecan describes a selective DNS service. WhiteDNS Android is a multi-engine tunneling app.** The word DNS describes different jobs here.

| | How it works | Main limitation |
| --- | --- | --- |
| [Smart DNS](../07-DNS-and-Shecan/Smart-DNS.md) | A resolver can return an intermediary’s address for selected names. The app then connects there. | Each required hostname matters. An app using another resolver or a saved address may take a different path. |
| [Shecan](../07-DNS-and-Shecan/Shecan.md) | The provider says DNS directs covered traffic through its servers while other traffic follows its usual route. | Domestic filtering remains. The country seen for covered visits can vary. The exact backend is unverified. |
| [WhiteDNS Android](../07-DNS-and-Shecan/WhiteDNS.md) | The client accepts local proxy traffic or captures selected Android traffic. A profile selects the engine. DNS tunneling can carry data in DNS messages. | Depends on the engine, compatible server and network. Android VPN mode can replace an existing VPN in that profile. |

```mermaid
flowchart TD
 A["Where does DNS enter the picture?"] --> B["Selective DNS answer"]
 A --> C["DNS tunnel mode"]
 B --> D["Browser gets an endpoint address"]
 D --> E["Separate HTTPS connection"]
 C --> F["Client carries data in DNS exchanges"]
 F --> G["Tunnel server forwards traffic"]
```

**For your two stages** · If the tunnel already works and one site refuses a task, identify the failing request first. A DNS timeout, a verification loop and a named account-permission error call for different checks. None of these tools guarantees residential egress or account eligibility.

[Run a VPN-on comparison →](../07-DNS-and-Shecan/Compare.md)
