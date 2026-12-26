[Study map](../) · [Original headings](../Topics.md)

# 05 · Residential IP ⭐

[Stage 2 · What a website can infer](../03-Hyper-VPN/Website-access.md) · [Track real access](../04-Testing/Service-cases.md)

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

[Compare against a real task](../04-Testing/Real-tests.md)
