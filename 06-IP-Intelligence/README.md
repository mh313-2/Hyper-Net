[Study map](../) · [Original headings](../Topics.md)

# 06 · IP intelligence

[Stage 2 · What a website can infer](../04-Destination-Access/) · [Track real access](../09-Testing/Service-cases.md)

[Free IP checks · 3 minutes](Free-checks.md) · [When tools disagree](Conflicts.md)

**Start here** · A checker labels my VPN exit “hosting.” Amazon shows a challenge. Oracle opens normally. What connects those facts?

```mermaid
flowchart TD
 A["What did I observe?"] --> B["An address on a report"]
 A --> C["A decision on a website"]
 B --> D["Identify entry, exit or destination"]
 D --> E["Read the network and location fields"]
 C --> F["Record the exact message and task"]
 E --> G["Which explanation fits both?"]
 F --> G
```

| Question | Lesson |
| --- | --- |
| Which IP is this? Can multiple people share it? | [1 · Follow the address](Addresses.md) |
| Why do the organization, ASN and city disagree? | [2 · Read an IP report](Report.md) |
| Did the website block my IP? | [3 · Evaluate the evidence](Reputation.md) |
| How do I practice without sharing an IP? | [4 · Three-service case lab](Case-lab.md) |

## Quick reference

**Can an IP work perfectly for one website and fail on another?** Yes. Separate network reachability from how a service classifies the source.

| Term | What it tells me | What it leaves open |
| --- | --- | --- |
| Residential | Address associated with a consumer access network | Who is using it or whether it is shared |
| Datacenter | Address associated with hosted infrastructure | Whether the visitor is trustworthy |
| ASN | Number identifying a network that participates in internet routing | Exact physical location or identity |
| Static or dynamic | Whether the assignment tends to stay fixed or change | Residential or hosting classification |
| Reputation | A service’s assessment based on its own data | What another service will decide |

## Two meanings of “clean IP”

```mermaid
flowchart LR
 A["My device"] -->|"Can I reach it?"| B["Entry IP"]
 B --> C["Exit IP"]
 C -->|"How is it classified?"| D["Website"]
```

**Inbound** · An address checker or “clean IP scanner” can report reachability from one network at one time. Test only endpoints you own or have permission to check.

**Outbound** · The website evaluates the source address it sees. Shared addresses can carry history from other users. Entry and exit may be the same on a single VPS.

<details>
<summary>My IP checker says residential. Why did a website show a challenge?</summary>

The website may use a different database or consider account, browser and request information. A challenge does not reveal which signal mattered.

</details>

[Compare against a real task](../09-Testing/Real-tests.md)

## Describe an address along five dimensions

Imagine two neighbors using a mobile carrier. Both appear to a website under one public IPv4 address. A week later their addresses differ.

| Dimension | Question | What this example tells us |
| --- | --- | --- |
| Network type | Home broadband, mobile or hosting? | Mobile access. An ISP can run several kinds of networks. |
| Sharing | Dedicated or shared? | Shared during the first observation. Carrier-grade NAT (CGNAT) can produce this result. |
| Assignment | Static or dynamic? | A change was observed. The contract and future behavior are unknown. |
| Location | What does a database estimate? | The carrier gateway may be far from both phones. |
| Reputation | How does a particular service evaluate it? | Unknown until there is evidence from that service. |

**One person, two address families** · The same phone may use shared IPv4 for one connection and globally routable IPv6 for another. Compare like with like before interpreting two reports.

<details>
<summary>Can a dedicated address be classified as a datacenter address?</summary>

Yes. Dedicated describes who uses it. Datacenter describes the network category. Neither predicts whether a service will accept the visit.

</details>

[What did the website actually say?](../04-Destination-Access/) · [Compare diagnostic reports](../09-Testing/Tools.md)

[What can a free residential connection actually provide?](../10-Other-Tools/Residential.md) · [Speed test](../10-Other-Tools/Residential-test.md)
