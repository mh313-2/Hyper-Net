[IP intelligence](./) · [Glossary](../Glossary.md)

# 2 · One address, several descriptions

Imagine the following report for a VPN visit. Everything in the table is invented, including the company names. The example prefix and ASN are reserved for documentation.

| Field | Example | How to read it |
| --- | --- | --- |
| Observed source | 203.0.113.8 | The address that contacted this checker |
| Routed prefix | 203.0.113.0/24 | The block containing this address in our fictional routing table |
| Origin ASN | AS64496 | The network announcing a route to that block |
| Registered organization | Example Networks | Organization associated with the registry record |
| Connection category | Hosting | A vendor’s classification |
| Estimated city | Frankfurt | A location estimate for the address |
| Accuracy radius | 100 km | The estimate covers a broad area |
| VPN flag | Yes | The vendor associates this address with VPN use |

## Who supplies each answer?

```mermaid
flowchart TD
 I["One observed IP"] --> R["Registry · registration record"]
 I --> B["Routing data · prefix and ASN"]
 I --> G["Commercial database · category and location"]
 I --> W["Target website · decision on this request"]
```

A company may hold an address block, another network may announce it, and a customer may rent the server. The website may use a different vendor or its own records. Several organization names can all be accurate.

**Prefix in plain English** · In a /24 IPv4 example the first 24 bits are fixed. The last eight bits allow 256 address values. Sharing a prefix does not establish that two visits came from one person.

## Geography has three meanings

| Field | What it might locate |
| --- | --- |
| Registry country | Administrative information associated with an address block |
| IP geolocation | A database estimate for the network endpoint |
| Browser time zone | A device preference that can stay on home time while traveling |

If the exit is estimated in Germany and the device clock uses Tehran time, the two fields can both be accurate. A time zone alone cannot establish why a challenge occurred. An accuracy radius is an uncertainty estimate, not a guarantee that a person is inside a circle.

## Try a lookup without entering your own IP

1. Open [RIPEstat Network Info](https://stat.ripe.net/docs/data-api/api-endpoints/network-info.html) and choose **Try it** for its example address, 140.78.90.50. The site can see the source of your visit.
2. Find **data → prefix** and **data → asns**. Write down what each describes. Routing observations can change.
3. Compare with the **Data Output** table on that page. If the page is unavailable, use the fictional report above.

<details>
<summary>Can I determine whether a person is a bot from these two fields?</summary>

No. They describe a routed address block and its announcing network or networks. They contain no observation of the person’s actions. A missing route in one data source also does not prove abuse.

</details>

[Registration data explained by ARIN](https://www.arin.net/resources/registry/whois/rdap/) · [MaxMind on location accuracy](https://support.maxmind.com/knowledge-base/articles/maxmind-geolocation-accuracy) · [Next · Reputation](Reputation.md)

[Check a public IP for free](../06-IP-Intelligence/Free-checks.md) · [Interpret conflicting labels](../06-IP-Intelligence/Conflicts.md)
