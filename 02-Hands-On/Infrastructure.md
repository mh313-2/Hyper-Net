[Hands-On](./) · [Study map](../)

# What am I actually renting?

| Piece | What it gives me | Question to check |
| --- | --- | --- |
| Registered domain | Control of a name for a term | Who renews it and at what price? |
| Delegated subdomain | A name under someone else’s domain | Can the parent revoke it? Compare DigitalPlat with paid registration. |
| DNS hosting | A place to publish records | Who controls the records? |
| VPS | A virtual machine | Can I administer the OS? |
| Managed app platform | A place to run an app | Which ports, storage and runtime are available? |
| TLS certificate | A way for a server to prove its identity with its key | Does the name match? SSL is the older term. |

**Server shortlist from my notes** · DigitalOcean, Oracle, Railway, GCP, Azure for Students, AWS and intabox.sh. “Free” is a question to verify. Compare trial expiry, credit limits, payment requirements, network charges and whether the offer includes a VM. [Original comparison](../Archive/Hands-on/VPN_VPS_Comparison_Guide.pdf)

**Access** · SSH is a secure remote session. Root is a privileged account. An SSH login can be an ordinary user. X3-UI is a management panel. Google Apps Script runs hosted scripts. Each gives a different level of control.

## Trace a domain I own on paper

```mermaid
flowchart TD
 A["Domain name"] --> B{"DNS mode"}
 B -->|"DNS only"| C["Origin address"]
 B -->|"Proxied web record"| D["Cloudflare edge"]
 D --> E["Origin web server"]
 C --> E
 E --> F["Application"]
```

Nginx or Caddy can sit at the origin as a reverse proxy. A proxied record can return edge addresses while other records still reveal the origin. [Cloudflare’s diagrams](https://developers.cloudflare.com/dns/proxy-status/)

- [ ] Mark where the browser’s TLS connection ends.
- [ ] If an edge terminates TLS, mark the separate connection to the origin.
- [ ] Explain why buying a domain alone does not put a website online.
