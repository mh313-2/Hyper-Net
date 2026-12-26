[Testing](./) · [Free toolkit](../10-Other-Tools/Diagnostics.md) · [Privacy lab](../08-Privacy-and-Leaks/Leak-lab.md)

# Read a fingerprint or reputation report

**Start with the [free diagnostic toolkit](../10-Other-Tools/Diagnostics.md)** for IP, DNS, WebRTC, connection speed and website errors. Use the checks below only when you need more detail.

| Question | How to use the free check | What it tells you |
| --- | --- | --- |
| How distinctive is my browser? | [EFF Cover Your Tracks](https://coveryourtracks.eff.org/) · Choose **Test Your Browser**. Read tracking protection and fingerprint results separately. | A unique fingerprint is relative to the comparison sample. It does not mean a site classified you as a bot. |
| What does the TLS endpoint see? | [BrowserLeaks TLS](https://browserleaks.com/tls) · Find **JA3** and **JA4** in the fingerprint section. | These summarize features of the TLS greeting. They are identifiers, not quality scores. A matching value cannot identify a person. |
| Which network announces the IP block? | [RIPEstat](https://stat.ripe.net/) · Look up your public exit address. Read its prefix and origin ASN. | The routing network may differ from the VPN brand. This alone says nothing about a user’s behavior. |

## Original bookmarks

- **IPLeak and BrowserLeaks** · Use the [field-by-field guide](../10-Other-Tools/Diagnostics.md) instead of repeating both full tests.
- [IPHey](https://iphey.com/) · Inspect the field behind a warning. A time-zone difference alone does not establish a leak.
- [PrivacyTests.org](https://privacytests.org/) · Compare browser versions on the same platform. The table covers those tested configurations.
- [Speedtest.net](https://www.speedtest.net/) · An alternative for throughput. Keep the server fixed when comparing runs.
- **fv.pro** · Original bookmark. Scoring remains unverified, so it is outside the recommended sequence.

## Read one fictional report

```mermaid
flowchart TD
 A["Request reached the test site"] --> B["Observed source IP"]
 B --> C["Database estimates a city and network type"]
 C --> D["Checker assigns a rating"]
 A --> E["Browser reports language and time zone"]
 E --> D
```

**Example** · The checker sees a new public IP, estimates a neighboring city, reports your old time zone and gives a warning.

<details>
<summary>Does this establish a VPN leak?</summary>

The test received a request from the new address. The city comes from a database estimate. The browser can keep its device time zone across a network change. The warning does not identify a packet that escaped the tunnel. Compare actual IPv4 and IPv6 observations with the expected route.

</details>

<details>
<summary>Two checkers disagree. Should I trust the higher score?</summary>

First compare the address family, source address, time and browser. If those match but the city differs, record a disagreement between estimates. A rating from one checker cannot predict another service’s decision.

</details>

**Keep the report private** · Tests can expose addresses, location estimates and browser identifiers. For public study notes, replace values with labels such as “same exit,” “different resolver” and “unknown.” Never paste login tokens or VPN subscription links into a diagnostic site.

[Next · Checkpoint](Checkpoint.md)
