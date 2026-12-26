[Hands-On](./) · [How DNS finds an answer](../01-Foundation/DNS-lookup.md)

# Give a site a name

Imagine moving the local page to a hosting service. It gives you a public address. You want readers to type **www.garden.example**. All names and addresses below are reserved examples for this paper exercise.

```mermaid
flowchart TD
 A["Registrar · manage garden.example"] --> B["Nameservers · who answers for this domain?"]
 B --> C["DNS zone · records for garden.example"]
 C --> D["www · website"]
 C --> E["notes · hosted elsewhere"]
```

The **registrar** handles registration and renewal. A **DNS host** publishes records. A **web host** serves the files. One company can perform all three jobs.

## Read the zone

| Name | Record | Answer |
| --- | --- | --- |
| garden.example | A | 203.0.113.20 |
| www.garden.example | CNAME | garden.example |
| notes.garden.example | A | 203.0.113.44 |

- [ ] Predict the final IPv4 address for each name.
- [ ] Move the main site and www to 203.0.113.90 by changing one record.
- [ ] Keep the notes site where it is.

<details>
<summary>Check the move</summary>

Change the first A record. The www alias follows it. The notes host keeps its independent address. Cached old answers can remain until expiry. The new server must also accept both hostnames and have appropriate certificates.

</details>

## Free name or paid registration?

[DigitalPlat](https://github.com/DigitalPlatDev/FreeDomain) is the free-name option in the original notebook. For any offer, record the exact name, who controls its parent, whether you can choose nameservers, and what happens if renewal is missed. A free first year and a renewable free allocation are different arrangements.

| If I have… | What should I check? |
| --- | --- |
| A name registered through a registrar | Renewal price, account recovery and transfer rights |
| A subdomain supplied by someone else | Parent operator’s rules, revocation and DNS delegation |
| An existing domain | Whether I can add a record under it without buying another name |

**Try a real read-only lookup** · Run `nslookup -type=NS example.com` or [view the NS answer](https://dns.google/resolve?name=example.com&type=NS). Compare it with [the A answer](https://dns.google/resolve?name=example.com&type=A). NS records name the DNS servers. A records supply IPv4 addresses. Neither lookup identifies your registrar account.

[Next · Compare hosts →](Hosting.md)
