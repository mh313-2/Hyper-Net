[Hands-On](./) · [Reverse proxies](../01-Foundation/Proxies.md) · [CDN basics](../01-Foundation/CDN.md)

# Which server showed me its certificate?

Open [example.com](https://example.com/) over HTTPS. If your browser offers a certificate viewer under connection details, find the covered names, issuer and validity dates. On a browser without that viewer, use the practice certificate below.

| Practice field | Example value | Question |
| --- | --- | --- |
| Subject alternative names | garden.example, www.garden.example | Is my exact hostname covered? |
| Issuer | Example CA | Does the chain lead to an authority my device trusts? |
| Validity | 1 May through 30 May | Is my device’s current date inside the interval? |

<details>
<summary>On 15 May, would this list cover notes.garden.example?</summary>

No. The date fits, but that hostname is missing. The browser checks the requested name even if all three names resolve to the same address. The example is fictional and omits other validation checks.

</details>

A certificate authority can verify control of a domain before issuing a certificate. TLS uses the certificate and proof of the corresponding private key during connection setup. “SSL certificate” is a common older label. [How issuance works](https://letsencrypt.org/how-it-works/)

## Follow the two connections

```mermaid
flowchart TD
 A["Browser"] -->|"DNS only · TLS directly to origin in this example"| D["Origin web server"]
 A -->|"Proxied · TLS connection 1"| B["Cloudflare edge"]
 B -->|"Cache miss · TLS connection 2"| D
 D --> C["Application"]
```

In this example, the proxied route uses [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/). The browser validates the edge certificate. Cloudflare separately validates the origin certificate. A fresh cache hit may avoid the second connection for that request.

| Component | Role in this design |
| --- | --- |
| Cloudflare DNS only | Publishes the configured address. DNS alone does not relay the web request. |
| Cloudflare proxied web record | Returns edge addresses and routes supported requests through Cloudflare. |
| Nginx or Caddy at the origin | Receives web requests and can forward them to a local application. |

A proxied DNS answer tells you where that name currently points. It cannot establish whether the origin is reachable by another route. [Proxy status guide](https://developers.cloudflare.com/dns/proxy-status/)

<details>
<summary>The browser trusts the edge certificate. Could the origin certificate still have expired?</summary>

Yes. Each connection has its own checks. An origin validation failure can prevent the edge fetching a fresh page even while the browser’s TLS connection to the edge succeeds. Keep validation enabled and correct the origin certificate.

</details>

[Try the checkpoint →](Checkpoint.md)
