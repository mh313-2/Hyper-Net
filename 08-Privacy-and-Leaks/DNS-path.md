[Privacy](./) · [DNS basics](../01-Foundation/02-DNS.md)

# A different DNS provider appeared. What changed?

Imagine a browser using encrypted DNS with Provider B while the operating system normally uses Provider A. A VPN can carry traffic to either resolver.

```mermaid
flowchart TD
 A["Browser chooses Provider B"] --> B{"Which route carries the query?"}
 B -->|"Through VPN"| C["VPN exit"]
 C --> E["Provider B"]
 B -->|"Outside VPN"| E
 E --> F["Answer returns to browser"]
```

Both paths can produce the same provider name in a report. The diagram shows two possibilities, not two queries.

## Ask three separate questions

| Question | Evidence |
| --- | --- |
| Which resolver was used? | Browser and OS settings plus observations from that lookup. A checker may see an upstream resolver that forwards queries. |
| Was the query encrypted? | DNS over HTTPS (DoH) or DNS over TLS (DoT) protects the exchange to the resolver when used successfully. |
| Did the query travel inside the VPN? | App routing policy and trustworthy route information for that request. A provider name alone leaves this unknown. |

**One word, two meanings** · A browser may bypass the operating system’s chosen resolver by picking its own. The browser’s connection to that resolver may still pass through the VPN.

<details>
<summary>My rule says “use Provider A only.” The browser configuration explicitly selects B, and a fresh lookup confirms B. What failed?</summary>

The resolver choice conflicts with the rule. If the separate rule is “all queries travel inside the tunnel,” you still need evidence about the route. A provider mismatch alone cannot settle that second question.

</details>

<details>
<summary>Can a page open without a fresh DNS observation?</summary>

Yes. A cached answer or an existing browser connection can avoid another lookup. A blank test result is inconclusive.

</details>

**Private worksheet** · Record the intended resolver, the browser’s actual setting, the observed resolver and route confidence. Use “unknown” for any missing field. Keep the VPN active and leave settings unchanged while observing.

[Firefox DNS settings](https://support.mozilla.org/en-US/kb/dns-over-https) · [DoH standard](https://www.rfc-editor.org/rfc/rfc8484.html) · [Next · Browser clues](Browser.md)

[What changes if the VPN and browser choose different resolvers?](../07-DNS-and-Shecan/Shecan.md)
