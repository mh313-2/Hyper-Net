[DNS & Shecan](./) · [Proxy refresher](../01-Foundation/Proxies.md)

# 2 · How can DNS change the path?

The resolver gives the browser a destination. The browser then sends a separate connection to that destination. In one possible Smart DNS design, the resolver returns an intermediary’s address for selected names. The intermediary handles the onward connection.

**This is a teaching model.** It illustrates one design. It does not document Shecan’s internal servers or prove that any particular request used an intermediary.

```mermaid
flowchart TD
 A["Browser needs two names"] --> B["Resolve news.example"]
 A --> C["Resolve media.example"]
 B --> D["Usual answer · news endpoint"]
 C --> E["Selected answer · intermediary"]
 D --> F["Read news page"]
 E --> G["Intermediary contacts media service"]
```

The arrows describe logical destinations. Your VPN can still carry the device’s outgoing traffic on either branch.

**A public implementation** · [SniDust](https://github.com/Seji64/SniDust) pairs dnsdist for DNS handling with Nginx for proxying. This illustrates how two components can split the work. Shecan’s FAQ does not identify its internal software stack.

## Four controls that can coexist

| Mechanism | What it controls | What it leaves open |
| --- | --- | --- |
| Ordinary recursive DNS | Finding records for names | Which route reaches the resulting address |
| DoH or DoT | Encryption between client and resolver | Whether queries use the VPN |
| Smart DNS in this model | Which names receive a different destination | What happens to an unlisted name |
| VPN | Which traffic is carried through a tunnel | Whether the website accepts an account |

## Two addresses, opposite directions

Assume the VPN exit is **203.0.113.8**. A checker receives a request from that exit. Separately, the media name resolves to an intermediary at **192.0.2.50**.

<details>
<summary>Would the checker have to display 192.0.2.50?</summary>

No. The checker reports the source that contacted it. The second address was a destination for another request. If the intermediary makes an onward connection, the media service may see the intermediary’s outbound address, which can differ from its inbound address.

</details>

<details>
<summary>If the DNS answer changes, who checks the certificate?</summary>

The browser still checks the identity of the requested HTTPS hostname. A relay can carry encrypted bytes without terminating TLS. A component terminating TLS must present a certificate the browser accepts for that name. A DNS answer alone cannot identify where TLS ends. Stop if the browser reports a certificate error.

</details>

<details>
<summary>Does a different answer establish Smart DNS use?</summary>

No. A CDN can legitimately return several addresses for the same name. Cache age and IPv4 versus IPv6 can also change what appears. Verify the active resolver and compare like with like before interpreting a difference.

</details>

[HTTPS identity checks](https://www.rfc-editor.org/rfc/rfc9525.html) · [CDN example](../01-Foundation/CDN.md) · [Next · What Shecan says](Shecan.md)
