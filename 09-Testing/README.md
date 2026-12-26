[Study map](../) · [Original topics](../Topics.md)

# 09 · Testing & diagnostics

[Free toolkit · Choose by symptom](../10-Other-Tools/Diagnostics.md) · [Offline dashboard · Record a real visit](Dashboard.md) · [Practice with the scorecard](Service-cases.md)

**Primary test** · [Can I finish my task on Amazon, Oracle or OpenRouter?](Service-cases.md) Record completion and verification separately. Use the diagnostics below to investigate a failure.

**The VPN is green. The speed test looks great. Why does my call keep freezing?**

Each test checks one part of a connection. Start with the task you care about and write down what success looks like.

| My question | Try this | Evidence to keep |
| --- | --- | --- |
| What did the app actually test? | [Automatic checks and real tasks](Real-tests.md) | Target, task and result |
| Is the connection steady? | [Ping, jitter and throughput](Performance.md) | Typical delay, spikes and missing replies |
| Which connection would I choose? | [Offline comparison lab](Compare.html) | Compare two short runs on one scale |
| Why do DNS results disagree? | [Trace a disagreement](DNS.md) | Name, record type, resolver and time |
| What can a website see? | [Read the original test tools](Tools.md) | Observed values versus estimates |
| Can I interpret a mixed result? | [Five predictions](Checkpoint.md) | One conclusion and one uncertainty |

**Using the offline lab** · Open [Compare.html](Compare.html) on GitHub, download the raw file and open the saved file in a browser with JavaScript enabled. Start with the built-in samples or enter your own times. No installation, network calls or saved history. The [worked example](Performance.md) is also readable directly on GitHub.

## A page won’t open. What should I check first?

```mermaid
flowchart TD
  A["Try another familiar website"] --> B{"Does it open?"}
  B -->|No| C["Check Wi-Fi or mobile data first"]
  B -->|Yes| D["Look up the failing name"]
  D --> E{"Got an address?"}
  E -->|No| F["Record the DNS error"]
  E -->|Yes| G["Read the browser error"]
  G --> H["Compare on another network"]
```

| Clue | What you learned |
| --- | --- |
| DNS timeout | No timely answer from that resolver. |
| Connection timeout | A connection step took too long. The cause is still open. |
| Certificate warning | The browser could not verify the connection. Stop and check the name and device clock. |
| HTTP 403 | A server received the request and refused it. |
| HTTP 404 | A server answered but could not provide that path. |

### One change at a time

- [ ] Keep the device, browser and URL the same.
- [ ] Try Wi-Fi, then mobile data, keeping the VPN setting fixed.
- [ ] Record the exact result. Repeat once before drawing conclusions.

| Attempt | Network | VPN | Result |
| --- | --- | --- | --- |
| A | Wi-Fi | On | |
| B | Mobile | On | |

<details>
<summary>If mobile works and Wi-Fi fails, does that prove filtering?</summary>

No. The networks may use different DNS resolvers, routes or public IP addresses. You have narrowed the problem to a difference worth checking.

</details>

**For slow pages** · Latency is delay. Ping measures the time for a message to travel to a destination and back. Throughput is how much data arrives per second. A quick ping alone cannot tell you whether a page will load.

[Next · Real Test ⭐](Real-tests.md) · [Back to the map](../)
