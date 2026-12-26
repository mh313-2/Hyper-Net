[Privacy](./) · [Which IP is this?](../06-IP-Intelligence/Addresses.md)

# Why does a call show three addresses?

**WebRTC** lets browsers and apps exchange real-time media or data. Before a call, they can gather possible routes called **ICE candidates**. A candidate is one option. The pair chosen for the call can be different from the first option listed.

```mermaid
flowchart TD
 B["Calling app"] --> H["Host · local interface"]
 B --> S["STUN · address seen from outside"]
 B --> R["TURN · address on a relay"]
 H --> C["Check possible paths with the other endpoint"]
 S --> C
 R --> C
 C --> D["Select a working candidate pair"]
```

## Read a fictional report

Assume the VPN should carry all browser traffic. The example addresses stand in for real ones.

| Label | Example | What it tells you |
| --- | --- | --- |
| Website source | 203.0.113.8 | This website received the web request from that address. |
| host | 192.168.1.23 | A private interface address. Some browsers show a local name instead. |
| srflx | 203.0.113.8 | An external server observed this mapped address during a connectivity check. |
| relay | 192.0.2.44 | A TURN server allocated a relay address. |

<details>
<summary>Does the relay address prove a second public address escaped the VPN?</summary>

No. It belongs to the relay. The host entry can reveal local network information, but the private address alone does not establish a direct public route. The web and server-reflexive results agree for these observations. We still do not know which candidate pair carried the call.

</details>

<details>
<summary>What if a server-reflexive address differs from the web address?</summary>

Check the address family, time, app and expected VPN exits. Different destinations may see different exits. A trusted observation of the original public ISP address on a connection that should be tunneled warrants investigation, even if the call eventually used a relay.

</details>

## IPv6 changes the question

A host candidate can also be a globally routable IPv6 address. That can reveal an address even if media never uses it. Distinguish **information exposed during discovery** from **traffic sent outside the tunnel**.

| IPv6 result | Reasonable conclusion |
| --- | --- |
| No result | This test did not establish IPv6 coverage. |
| A local address appears in a list | Check its scope and who received it. |
| An external server reports an unexpected public source | Investigate that specific route before relying on the VPN. |

[MDN candidate types](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/type) · [WebRTC IP handling](https://www.rfc-editor.org/rfc/rfc8828.html) · [Next · DNS](DNS-path.md)
