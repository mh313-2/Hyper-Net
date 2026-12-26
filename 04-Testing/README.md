[← Study map](../)

[Original test list](Real-tests.md) · [DNS and Shecan](../06-DNS-and-Shecan/)

# 04 · Testing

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
| A | Wi-Fi | Off | |
| B | Mobile | Off | |

<details>
<summary>If mobile works and Wi-Fi fails, does that prove filtering?</summary>

No. The networks may use different DNS resolvers, routes or public IP addresses. You have narrowed the problem to a difference worth checking.

</details>

**For slow pages** · Latency is delay. Ping measures the time for a message to travel to a destination and back. Throughput is how much data arrives per second. A quick ping alone cannot tell you whether a page will load.

[Repeat the DNS experiment](../02-Hands-On/) · [Back to the map](../)
