[Study map](../) · [Testing](../09-Testing/) · [Private dashboard](../09-Testing/Dashboard.md)

# Free diagnostic toolkit

**Keep the VPN connected. Try one normal task. Open only the tool that answers your next question.** The basic checks below need no paid subscription or API key.

## 1 · Start with the failed action

**Phone** · Record the last screen that worked, the exact message and the time. Leave the HTTP status unknown if the app hides it.

**Desktop Chrome** · Open [DevTools → Network](https://developer.chrome.com/docs/devtools/network/), then perform the action once. Select the matching request by time and name. Check **Status**. Try **Fetch/XHR** for a button that loads data. Switch back to **All** if nothing appears.

| Result | Read it this way | Next step |
| --- | --- | --- |
| No response | The cause is still open | Read the browser error. For a name error, check DNS below. |
| 200 but task failed | That request received a successful HTTP response | Check the app’s message and the next request. |
| 401 | Credentials missing or no longer valid | Use the normal sign-in flow. |
| 403 | A responder refused this request | Read the exact policy or permission message. A generic 403 leaves the cause unknown. |
| 429 | A request limit was reached | Respect the indicated wait. Check the app’s quota. |
| 5xx | Server or upstream error | Check service status and record the time. |

**Example** · OpenRouter’s catalog works, an app reports 429 and an IP checker says “hosting.” Start with the rate limit. The checker cannot tell you which limit applied.

## 2 · Pick one targeted check

[IP reputation, residential vs hosting, and VPN detection](../06-IP-Intelligence/Free-checks.md) · [Resolve conflicting reports](../06-IP-Intelligence/Conflicts.md)

| Question | Free tool and action | How to read it |
| --- | --- | --- |
| What IP did the browser use? | [IPLeak](https://ipleak.net/) · Wait for **Your IP addresses**. Compare IPv4, IPv6 and ASN with the expected network. | An unexpected public address deserves a route check. A missing IPv6 result leaves IPv6 coverage unknown. |
| Is there adverse reporting about my exit? | [AbuseIPDB](https://www.abuseipdb.com/) · Look up only your current public exit IP. Read report dates, categories and confidence score. | Recent reports describe activity associated with the address. A zero score cannot guarantee access. A high score cannot identify the user. |
| Why does a hostname fail? | [DNSChecker](https://dnschecker.org/) · Enter the public hostname only. Compare **A** results, then **AAAA** separately. | Different valid addresses are common with CDNs. Remote success plus local failure points back to the local lookup or route. |
| Which DNS service appears? | [BrowserLeaks DNS](https://browserleaks.com/dns) · Wait for the resolver list. Compare organizations with the intended DNS settings. | Multiple servers can belong to one provider. An unfamiliar resolver alone cannot prove DNS escaped the VPN. |
| Does WebRTC reveal another address? | [BrowserLeaks WebRTC](https://browserleaks.com/webrtc) · Compare **Public IP Address** with the web address for the same family. | A private local address alone does not establish a public leak. Investigate an unexpected public ISP address. |
| Why do calls freeze? | [Cloudflare Speed Test](https://speed.cloudflare.com/) · Compare latency, jitter and packet loss twice under similar conditions. | Repeated spikes or loss can disrupt calls even at high Mbps. Confirm with the real app. |

**Only for fingerprint questions** · [Browser and TLS checks](../09-Testing/Tools.md). Skip these for a quota or permission error.

## 3 · Record one useful result

Example · “Oracle Cloud, stable tunnel, sign-in succeeded, resource list denied, message names a missing permission.” Ask the account administrator about that permission.

[Log the outcome](../09-Testing/Dashboard.md) · Mark **Finished** if verification appeared and you completed the task. Record verification separately. Choose **Unknown** when you lack evidence.

Public checkers see details about the visit. Use [fictional reports](../08-Privacy-and-Leaks/Leak-lab.md) if that exposure is a concern. Keep addresses, private hostnames, cookies, tokens and raw logs out of public notes. Speed tests can consume substantial mobile data.
