[Chapter 10](./) · [All testing lessons](../09-Testing/)

# Which diagnostic tool should I open first?

| Symptom | First check | What to keep |
| --- | --- | --- |
| A button fails on a working page | [Browser Network panel](../04-Destination-Access/Request-trace.md) | The relevant request, status and time |
| Verification keeps returning | [Challenge checklist](../04-Destination-Access/Verification.md) | Did the widget load? Did the tunnel reconnect? |
| A hostname fails | [DNSChecker](https://dnschecker.org/) plus the app’s own error | Same hostname and record type, different observers |
| Suspected public IP or DNS exposure | [IPLeak](https://ipleak.net/) | IPv4, IPv6 and resolver separately |
| An unfamiliar call address appears | [BrowserLeaks WebRTC](https://browserleaks.com/webrtc) | [Host, mapped or relay address](../08-Privacy-and-Leaks/WebRTC.md) |
| Two IP reports disagree | [RIPEstat](https://stat.ripe.net/) and [report guide](../06-IP-Intelligence/Report.md) | Routing network versus estimated city or risk label |
| Calls freeze despite fast downloads | [Offline comparison lab](../09-Testing/Performance.md) | Spikes, unanswered attempts and typical delay |

**Two-minute example** · OpenRouter’s catalog loads, the app returns 429 and a checker labels the exit “hosting.” Start with the app’s limit message. The hosting label cannot identify the rate-limit rule.

**Stop when you have the next useful action.** If Oracle names a missing permission, check the account role. Running five more IP tests cannot resolve that permission.

On a phone, keep the exact visible message if no status is available. Public checkers see information from your visit. Use [fictional results](../08-Privacy-and-Leaks/Leak-lab.md) if exposure is a concern. Keep credentials and raw logs private.
