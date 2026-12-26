[IP intelligence](./) · [Free checks](Free-checks.md)

# When IP checkers disagree

**Compare one address, one property and one time window.** These are fictional examples. The reports describe a connection, not the character of its user.

```mermaid
flowchart TD
 A{"Exact same public IP?"} -->|No| B["Separate the results by address and family"]
 A -->|Yes| C{"Same question?"}
 C -->|No| D["Keep both labels in separate fields"]
 C -->|Yes| E{"Same result?"}
 E -->|Yes| F["Record agreement for this observation"]
 E -->|No| G["Record disputed and keep both sources"]
```

## Five common comparisons

| Report A | Report B | What I would write |
| --- | --- | --- |
| Hosting detected | VPN not detected | Compatible. One describes infrastructure and the other a possible use. |
| ISP | Residential proxy detected | Compatible. A proxy can operate through an ISP connection. Household status remains unknown. |
| AS Type Hosting | IP Usage Type ISP | Different scope. The broader network and the individual range may have different uses. |
| VPN detected | VPN not detected | Disputed for this address. Check timing and whether each service actually reported a VPN field. |
| Abuse score 0% | Website returned 403 | Different questions. Read the website’s message before attributing the refusal to reputation. |

## Read one case yourself

The browser is connected through a VPN. All three checks used the same fictional address, 203.0.113.8.

| Source | Result |
| --- | --- |
| IPinfo | Hosting detected, VPN not detected |
| IP2Proxy | VPN |
| AbuseIPDB | 0%, one old report |
| Amazon retail | Verification appeared once. The offer then loaded. |

<details>
<summary>Was this a residential address? Did Amazon block the visit?</summary>

Residential use is unconfirmed. Hosting was flagged. VPN detection differs between vendors even though you know your client was connected. The old report and a current zero score can coexist. Amazon completed the task after verification. Record **Finished** and **Verification Yes**. The trigger remains unknown.

</details>

<details>
<summary>Would adding more checkers settle it?</summary>

IP2Location’s demo uses the IP2Proxy database for proxy flags. Treat those two pages as one source for this question. If the dispute concerns the announcing network, [RIPEstat](https://stat.ripe.net/) can help verify the route. It cannot settle VPN detection or prove who uses an address. If the question is why an action failed, the service’s exact message is more useful.

</details>

## Private note template

| Time and family | Network type | VPN / proxy flags by source | Abuse history | Actual task |
| --- | --- | --- | --- | --- |
| | | | | |

Keep results private. For shared notes replace addresses with labels such as **Exit A · IPv4**. A separate checker cannot confirm which source address another website observed.

[Website diagnosis](../04-Destination-Access/) · [Privacy checks](../08-Privacy-and-Leaks/)
