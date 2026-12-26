[DNS & Shecan](./) · [Start with DNS basics](../01-Foundation/02-DNS.md)

# 1 · Why does my browser still use the old address?

A **recursive resolver** does the searching for you. An **authoritative server** publishes the records for a domain. Either your device or the resolver may already have a usable answer.

```mermaid
sequenceDiagram
 participant B as Browser or OS
 participant R as Recursive resolver
 participant A as Authoritative server
 B->>R: 10:00 · Find shop.example
 R->>A: Ask for the A record
 A-->>R: 192.0.2.10, TTL 300 seconds
 R-->>B: 192.0.2.10
 B->>R: 10:03 · Ask again after local cache clears
 R-->>B: 192.0.2.10, about 120 seconds left
```

This fictional lookup assumes the resolver already knows which authoritative server to ask. [See the root and top-level steps](../01-Foundation/DNS-lookup.md).

## Predict the next answer

The site owner changes the address to 192.0.2.80 at 10:02. The original **TTL** (time to live) was five minutes.

| Time | Observer | Expected result under ordinary caching |
| --- | --- | --- |
| 10:03 | Original resolver | Can reuse .10 for about two more minutes |
| 10:03 | Another resolver with an empty cache | Can learn .80 immediately |
| 10:06 | Original resolver, fresh lookup succeeds | Can now return .80 |

<details>
<summary>Would clearing my browser cache at 10:03 update the resolver?</summary>

No. Your browser cannot clear a remote resolver’s cache. An existing connection may also keep using its earlier destination. A page refresh need not trigger a DNS lookup.

</details>

<details>
<summary>Why might an address still appear after the TTL expires?</summary>

Check whether the app reused a connection, whether both observers asked the same resolver, and whether you compared the same record type. Some resolvers can serve stale answers during upstream failures. TTL is not a synchronized worldwide update deadline.

</details>

## Three more reasons reports differ

- **Negative caching.** An earlier response saying a name did not exist can be cached. Creating the name does not instantly erase that answer.
- **Aliases.** A CNAME points to another name. The alias and its final address can have different cache lifetimes.
- **Address families.** A records contain IPv4 addresses. AAAA records contain IPv6 addresses. A browser may try several candidates before choosing a working connection.

**Before comparing two answers**, record hostname, record type, time, resolver and available TTL. Leave missing fields unknown.

[DNS concepts](https://www.rfc-editor.org/rfc/rfc1034.html) · [Negative caching](https://www.rfc-editor.org/rfc/rfc2308.html) · [Stale answers](https://www.rfc-editor.org/rfc/rfc8767.html) · [Dual-stack connections](https://www.rfc-editor.org/rfc/rfc8305.html)

[Next · Smart DNS](Smart-DNS.md)
