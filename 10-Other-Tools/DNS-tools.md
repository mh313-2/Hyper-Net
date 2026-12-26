[Chapter 10](./) · [DNS & Shecan](../07-DNS-and-Shecan/)

# Same word, different jobs

| Tool or mode | What DNS does | What to ask |
| --- | --- | --- |
| Ordinary DNS | Finds records for names | Did the exact hostname resolve? |
| DoH / DoT | Encrypts the query to the resolver | Which resolver received it? |
| Smart DNS | Can return a different destination for selected names | Which hostname is covered? |
| Shecan | Describes selective handling of covered domains through DNS | Did the homepage, sign-in and API each work? |
| WhiteDNS Android | Offers DNS tunneling and other engines through proxy or VPN modes | Which engine and app scope were active? |

```mermaid
flowchart TD
 A["What job does DNS do?"] --> B["Smart DNS · give an address"]
 A --> C["DNS tunneling · carry data"]
 B --> D["App connects to the returned destination"]
 C --> E["Tunnel peer receives the encoded data"]
```

**The useful distinction** · In the first design DNS supplies directions. In the second, DNS messages themselves can carry tunnel data. A multi-engine app can also offer other transports.

- [Shecan’s FAQ](https://shecan.ir/faq/) says domestic filtering remains in place and the country used for covered traffic may vary. [Read the provider claims](../07-DNS-and-Shecan/Shecan.md).
- [WhiteDNS Android](https://github.com/WhiteDNS/WhiteDNS-Android) documents local proxy and Android VPN modes. This is the public project used for this comparison. The original folder name alone cannot confirm the exact build you had in mind.

<details>
<summary>Does either name guarantee a residential exit?</summary>

No. The resolver, tunnel transport and exit network are separate properties. [Follow the address](../06-IP-Intelligence/Addresses.md).

</details>
