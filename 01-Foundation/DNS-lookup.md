[Foundation](./) · [DNS basics](02-DNS.md)

# 3 · Who tells DNS the answer?

Imagine typing `https://www.example.com/news`. The browser needs an address for **www.example.com**. The path **/news** stays with the browser until it asks the website for the page.

Read the name from right to left. **com** is the top-level domain. **example.com** is the domain beneath it. **www** is a name chosen under that domain.

## First visit with empty caches

```mermaid
sequenceDiagram
  participant B as Browser or OS
  participant R as Resolver
  participant T as Root
  participant C as .com
  participant A as Authoritative DNS
  B->>R: Find www.example.com
  R->>T: Who handles .com?
  T-->>R: Ask these .com servers
  R->>C: Who handles example.com?
  C-->>R: Ask these authoritative servers
  R->>A: Address for www.example.com?
  A-->>R: Address and cache lifetime
  R-->>B: Here is the address
```

The **recursive resolver** does the searching. The **authoritative server** publishes records for its part of the namespace. The root and .com servers point the resolver toward the answer. This simplified example assumes a direct address record. A real lookup can include aliases.

## What might the answer look like?

Illustrative records for a fictional site. These are examples for reading, not expected live results.

| Name | Type | Value | Meaning |
| --- | --- | --- | --- |
| www.demo.example | CNAME | shop.demo.example | Continue at this other name |
| shop.demo.example | A | 203.0.113.20 | IPv4 address |
| shop.demo.example | AAAA | 2001:db8::20 | IPv6 address |

**TTL** is the cache lifetime in seconds. Suppose a resolver saves an A record at 10:00 with a TTL of 300 seconds. The owner changes the record at 10:02.

<details>
<summary>At 10:03, can my friend see the new IP while I still see the old one?</summary>

Yes. Your resolver can still use the earlier answer until 10:05 under normal caching. Your friend’s resolver might have asked after the change. An empty browser cache does not empty the resolver’s cache.

</details>

## Read one real result

On Windows, open Command Prompt and run these read-only queries. On a phone, tap [IPv4](https://dns.google/resolve?name=example.com&type=A) and [IPv6](https://dns.google/resolve?name=example.com&type=AAAA) to use Google’s resolver.

```text
nslookup -type=A example.com
nslookup -type=AAAA example.com
```

- [ ] Separate the resolver address at the top from the answer below.
- [ ] Identify the address family in each result. A site may publish only one family.
- [ ] If you see “Non-authoritative answer,” explain why that can be normal.

<details>
<summary>Check my interpretation</summary>

A recursive resolver can answer on behalf of a client without being the authority for that domain. The label alone tells you neither that the data is wrong nor that it came from cache.

</details>

[What happens after DNS?](04-The-web.md) · [Shecan and encrypted DNS](../07-DNS-and-Shecan/) · [DNS reference](https://www.rfc-editor.org/rfc/rfc1034.html)

[Follow a cached answer across two resolvers](../07-DNS-and-Shecan/Cache.md)
