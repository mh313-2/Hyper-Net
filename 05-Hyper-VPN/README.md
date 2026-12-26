[Study map](../) · [Original headings](../Topics.md) · [Diagnose a visit](../04-Destination-Access/Checkpoint.md)

# 05 · Hyper-VPN

**Start with the bottleneck** · [Stage 2 · The tunnel works but a website refuses me](../04-Destination-Access/) → [Real service cases](../09-Testing/Service-cases.md). For Stage 1, use the tunnel map below.

**My VPN says connected. What does that tell me about this particular request?**

```mermaid
flowchart TD
 A["Choose one app and one website"] --> B{"Does this app use the tunnel?"}
 B -->|Yes| C["Trace the tunnel and exit"]
 B -->|No| D["Trace the app’s own route"]
 C --> E["Did the website reply?"]
 D --> E
 E --> F["Separate network evidence from account clues"]
```

| Question | Start here | Then try |
| --- | --- | --- |
| Where do my packets go? | [One tunnel, two hops and nested VPNs](Routes.md) | [Compare CDN placements](../01-Foundation/05-Architectures.md) |
| What do the labels mean? | [Protocol vocabulary](Protocols.md) | [Read three profiles](Profiles.md) |
| Who might stop a request? | [Ingress and egress](../03-Egress-Filtering/) | [Find the last successful step](../03-Egress-Filtering/Evidence.md) |
| Did something leave the tunnel? | [Privacy checklist](../08-Privacy-and-Leaks/) | [Interpret a leak report](../08-Privacy-and-Leaks/Leak-lab.md) |

## What changes when I switch on a VPN?

Imagine opening the same HTTPS website twice. Follow the arrows for the outgoing traffic.

```mermaid
flowchart TD
  D["My device"] --> A["VPN off"]
  D --> B["VPN on · full tunnel"]
  A --> C["Router and internet provider"]
  B --> E["Router and internet provider"]
  E -->|"Carries encrypted packets"| V["VPN server"]
  C --> W["Website"]
  V --> W
```

| Question | VPN off | VPN on, traffic tunneled |
| --- | --- | --- |
| What source IP does the website see? | My network’s public IP | VPN exit IP |
| What can my provider usually see? | Destination IP and traffic timing | VPN server IP and traffic timing |
| What protects the page contents? | HTTPS | HTTPS, plus the VPN tunnel up to the VPN server |

A VPN shifts some trust to the VPN operator. A website can still recognize you when you sign in.

<details>
<summary>How is a proxy different?</summary>

A proxy forwards requests for apps configured to use it. A VPN can route traffic for the whole device. Some VPNs let you choose which apps use the tunnel. This is called split tunneling.

</details>

<details>
<summary>Where does filtering fit?</summary>

A network can interfere with a DNS answer or block connections to an IP address. A website can also reject a request after it arrives. A failed page alone cannot tell you which happened.

</details>

**Quick check** · Draw the route with the VPN on. Circle the point where the tunnel ends. Underline the part still protected by HTTPS.

<details>
<summary>Compare my drawing</summary>

The tunnel ends at the VPN server. The HTTPS connection continues from your browser to the website’s HTTPS endpoint.

</details>

[Next · Follow a packet →](Routes.md) · [Skip to the checkpoint](../04-Destination-Access/Checkpoint.md)
