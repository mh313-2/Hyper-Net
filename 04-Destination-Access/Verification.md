[Destination access](./) · [Privacy lab](../08-Privacy-and-Leaks/Leak-lab.md)

# Why does the verification page keep returning?

A verification screen tells you that an extra check appeared. It does not reveal which signal triggered it. First distinguish a check that cannot load from a check that completes and then starts again.

| What I see | Where the problem may be | One useful check |
| --- | --- | --- |
| Blank widget or endless spinner | Required page resources did not load | Check for a visible script or connection error |
| Works in the normal browser but fails in the app | The embedded browser may handle scripts or storage differently | If the service offers “Open in browser,” compare the same page there |
| Verification finishes, then immediately restarts | Session continuity or network interruption | Note any reconnect and whether the site reports blocked cookies |
| Verification finishes and the task works | The check added friction | Log **Finished** and verification **Yes** |
| An explicit network restriction replaces the check | A stated service policy | Preserve the message and consult official support |

## What can a website observe?

A **web application firewall (WAF)** applies rules to incoming web requests. A separate anti-bot system may ask for verification. The application can then perform its own account checks. Sites can combine these jobs.

- **TLS fingerprint** · Characteristics of the connection greeting observed at the TLS endpoint.
- **Browser fingerprint** · A combination of browser and device characteristics available to a page.
- **Behavior** · A service may consider patterns across requests. A single warning tells you little about its internal scoring.

A time zone can remain set to Tehran while a VPN exit appears elsewhere. A browser may also list local WebRTC addresses. To investigate a suspected exposure, use the [address walkthrough](../06-IP-Intelligence/Addresses.md). A warning from a separate checker cannot identify the website’s decision rule.

## One careful comparison

Keep your required VPN connected. Check that your browser is current and your clock is correct. Look for a site-specific warning about scripts or storage. Avoid changing several settings together. If the check keeps looping, stop retrying and record the time and error reference privately.

<details>
<summary>The app fails but its official browser sign-in works. What can I conclude?</summary>

The symptom depends on the environment in this comparison. Check the app’s supported sign-in flow. A difference in cookie handling, embedded browser support or network routing could explain it. You have not established an IP block.

</details>

If a Cloudflare challenge displays a Ray ID, include it in a private report to the site operator. Other providers use different reference numbers. [Cloudflare troubleshooting](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/challenge-solve-issues/)

[Next · The website accepted my login but refused an action](Eligibility.md)

[Separate time zone, cookies and account signals](../08-Privacy-and-Leaks/Browser.md)
