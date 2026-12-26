[← Study map](../)

[Filtering in both directions](Filtering.md) · [Protocols and tunnels](Protocols.md) · [Privacy and leaks](Privacy.md) · [Proxy roles](../01-Foundation/05-Architectures.md) · [Inbound and outbound IPs](../05-Residential-IP/)

# 03 · Hyper-VPN

## What changes when I switch on a VPN?

Imagine opening the same HTTPS website twice. Follow the arrows for the outgoing traffic.

```mermaid
flowchart TD
  D["My device"] --> A["VPN off"]
  D --> B["VPN on · full tunnel"]
  A --> C["Router and internet provider"]
  B --> E["Router and internet provider"]
  E -->|"Encrypted tunnel from device"| V["VPN server"]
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

[Next · Testing →](../04-Testing/)
