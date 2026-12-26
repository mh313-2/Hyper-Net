[IP intelligence](./) · [Diagnostic toolkit](../10-Other-Tools/Diagnostics.md) · [Worked examples](Conflicts.md)

# Check one public IP in three minutes

**Keep the VPN connected.** Start with the first three free web checks. The fourth is an optional shortcut. You only need the basic results shown on the websites. Skip paid reports, API keys and downloads.

| Question | Open this tool | Read these fields |
| --- | --- | --- |
| Which address does this browser present? | [1 · IPinfo](https://ipinfo.io/what-is-my-ip) | IP, ASN, AS Type, then Anonymization |
| What kind of network is it? | [2 · IP2Location](https://www.ip2location.com/demo) | Usage Type for the exact address |
| Is there reported abuse? | [3 · AbuseIPDB](https://www.abuseipdb.com/) | Confidence score, latest report, categories and distinct reporters if shown |
| Want a dedicated proxy view? | [4 · IP2Proxy](https://www.ip2proxy.com/) | Proxy Type and its definition |

**Count the data source once.** IP2Location’s demo uses IP2Proxy for proxy data. Compare that field with IPinfo. Matching flags on the two IP2 pages are one observation.

## 1 · Start with the same address

Open IPinfo in the browser you normally use. Note the exact **public IP** privately and the time. Copy that address into the other lookups, replacing any automatically displayed address. Verify each result shows the same IP. Run IPv4 and IPv6 separately.

A lookup site sees your visit and the address you submit. If you prefer not to share either, use the [fictional reports](Conflicts.md). Never paste a profile, subscription URL or credentials.

## 2 · Read network type separately from proxy detection

| Field | Practical interpretation |
| --- | --- |
| IPinfo **AS Type** | Broad category of the network announcing the address range. One operator can serve several customer types. |
| IP2Location **ISP** | Internet provider range. Consistent with consumer broadband, but a household assignment remains unconfirmed. |
| IP2Location **MOB** | Mobile provider. Many subscribers may share a public address. |
| **DCH** | Datacenter, hosting or transit classification. An address in this category need not run a VPN. |
| IPinfo **VPN / Proxy / Hosting / Residential Proxy** | Read each flag independently. “Not detected” means this vendor did not identify that use. |
| IP2Proxy **RES** | The vendor suspects a residential proxy. This is different from identifying an ordinary home subscriber. |
| Missing field or locked result | Mark **unknown**. A blank field gives no negative result. |

**Common trap** · IPinfo’s summary can show a privacy flag while the specific VPN flag says “Not detected.” Expand the individual results to see whether hosting or another category was flagged.

## 3 · Interpret reputation in context

On AbuseIPDB, use the **lookup** box. Scroll past the score to see when and why reports were made.

- **0%** · The score gives no current positive abuse signal. Old reports may still appear. Other services can have different records.
- **Several recent reports from different sources** · There is stronger evidence of activity associated with the address. A shared exit may represent many people.
- **One old report** · Check its date before assuming it describes the current user or current assignment.

The percentage is not the chance that Amazon, Oracle or OpenRouter will refuse your visit. A listed abuse contact is just a mailbox for reporting problems.

## 4 · Write one useful conclusion

> Same IPv4 checked at 14:10. Hosting classification. VPN detection disputed. No recent reports visible. Oracle sign-in worked. Resource list returned a named permission error.

The next check is the account permission. Keep the IP observations as context.

[Resolve conflicting results →](Conflicts.md) · [Log the website outcome](../09-Testing/Dashboard.md)
