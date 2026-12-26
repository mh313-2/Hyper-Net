[Testing](./) · [DNS refresher](../01-Foundation/DNS-lookup.md)

# Same name, different answers

Imagine checking a website after a move. Your phone still opens the old page. A friend sees the new one. Before changing settings, compare like with like.

| Time | Observer | Name | Type | Illustrative answer |
| --- | --- | --- | --- | --- |
| 10:00 | Home resolver | garden.example | A | 203.0.113.20, 180 seconds left |
| 10:01 | Another resolver | garden.example | A | 203.0.113.90 |
| 10:01 | Browser diagnostic | garden.example | AAAA | 2001:db8::20 |

<details>
<summary>Which two rows can I compare? When should I repeat?</summary>

Rows one and two both ask for IPv4. Row three asks for IPv6. The first answer could remain cached until 10:03, so try again after then. Different answers can persist legitimately when a CDN directs visitors to different servers. The two addresses alone cannot identify tampering.

</details>

## A real lookup without changing settings

1. Choose `example.com` and record the time. On a computer run `nslookup -type=A example.com`. On a phone use [Google’s A lookup](https://dns.google/resolve?name=example.com&type=A). Label it “Google” because that page does not establish what your phone normally uses.
2. Open [DNSChecker](https://dnschecker.org/), enter the same hostname and select **A**. Record two resolver locations and the answers. A remote result describes that observation point.
3. Repeat with **AAAA** separately. Do not count an absent IPv6 record as failure of an IPv4 lookup.
4. Visit [the website](https://example.com/) and record what happened. A valid address still leaves routing, TLS and HTTP to check.

| Result | Meaning | Next useful check |
| --- | --- | --- |
| NXDOMAIN | Resolver reports the name does not exist | Check spelling and compare another resolver |
| NOERROR with no requested record | The query succeeded but may have no data of this type | Check the other family and any aliases |
| SERVFAIL | Resolver could not complete the lookup | Repeat and compare the response elsewhere |
| Timeout | No reply in the allotted time | Check connectivity and repeat the same query |

**Back to the old page** · If both resolvers now agree, a browser cache, CDN cache or a different hostname such as www could still explain the difference. Record the complete hostname before comparing.

[DNS and Shecan](../07-DNS-and-Shecan/) · [Next · Read diagnostic sites](Tools.md)

[Compare a DNS timeout with an HTTP refusal](../07-DNS-and-Shecan/Lab.md)
