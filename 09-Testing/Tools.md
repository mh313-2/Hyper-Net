[Testing](./) · [Privacy lab](../08-Privacy-and-Leaks/Leak-lab.md)

# Which test answers my question?

A diagnostic site sees requests from your browser. It can record an address, look up a classification and assign a score. Those three pieces of information carry different weight.

| Original tool | Read this first | What the result leaves open |
| --- | --- | --- |
| [IPLeak.net](https://ipleak.net/) ⭐ | Public addresses and DNS observations | Whether another app follows the same path |
| [BrowserLeaks](https://browserleaks.com/) | One specific test such as WebRTC | Whether a local address is reachable from outside |
| [IPHey](https://iphey.com/) ⭐ | The individual browser and IP signals behind its verdict | How a different website evaluates the same visit |
| [fv.pro](https://fv.pro/) | Original bookmark. Exact tests and scoring remain unverified | Keep any verdict separate from measured values |
| [PrivacyTests.org](https://privacytests.org/) | Browser version, platform and feature being compared | Your personal configuration and current VPN route |
| [DNSChecker](https://dnschecker.org/) | Hostname, record type and resolver location | The answer in your browser’s cache |
| [Speedtest.net](https://www.speedtest.net/) | Test server, download, upload and delay | Performance to a different destination |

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
