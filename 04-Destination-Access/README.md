[Start](../) · [Hyper-VPN](../05-Hyper-VPN/) · [Service cases](../09-Testing/Service-cases.md)

# 04 · Destination access and restrictions

[Choose an eligible test and a baseline](What-to-test.md) before comparing connections.

**Start with the first thing that failed.** Keep the VPN connected. Choose the closest symptom below, then follow that branch.

```mermaid
flowchart TD
 A{"Did the page respond?"} -->|No| B["Check DNS, TLS and the route"]
 A -->|Yes| C{"Did verification finish?"}
 C -->|Stuck| D["Check the widget and session"]
 C -->|"Yes or none"| E{"Could I finish my task?"}
 E -->|No| F["Read the failed action and message"]
 E -->|Yes| G["Record success and any extra checks"]
```

| My symptom | Open this lesson |
| --- | --- |
| No reply or a certificate warning | [Find the last successful step](../03-Egress-Filtering/Evidence.md) |
| The page opens but a feature fails | [Read a single visit](Request-trace.md) |
| I keep getting asked to verify | [Challenge loops and false positives](Verification.md) |
| I signed in but access is still denied | [Permissions, plans and regional availability](Eligibility.md) |
| I want to practice before using a real account | [Four cases with answers](Cases.md) |

[Quick diagnostic checkpoint](Checkpoint.md) · [Private visit log](../09-Testing/Dashboard.md)

Imagine 300 people sharing one VPN exit. A website sees many requests from that address. Some visitors might be abusing the service. A legitimate visitor can get caught in the same restriction. That is a possible explanation for a false positive. Proving it for a particular visit takes more evidence.

[Did the website block my IP?](../06-IP-Intelligence/Reputation.md) · [Practice with three websites](../06-IP-Intelligence/Case-lab.md)

## Start with the first failed step

| What I see | What to check first |
| --- | --- |
| The page times out while other sites work | Check the exact hostname, time, DNS result and service status. A route to one destination can fail even when the tunnel works. |
| A human verification page keeps returning | Check whether scripts load, the browser is supported and the VPN stayed connected during verification. |
| The page explicitly mentions a VPN or proxy | Save the exact wording privately. Check the service’s policy or ask support to review the classification. |
| Sign-in succeeds but one action is denied | Read the permission, subscription, quota or region message for that action. |
| A page clearly states a location restriction | Record the stated rule separately from suspected IP reputation. Check official availability or ask support if the classification is incorrect. |
| Only a generic 403 appears | Record the last successful action and visible error. The reason remains unknown. |

## Separate the signals

| Signal | What it describes | What it cannot establish alone |
| --- | --- | --- |
| Shared exit reputation | Past activity associated with an address | Who generated that activity |
| Hosting, residential or mobile label | A database’s classification of the network | Whether a particular visitor is human |
| Browser time zone | A setting on the device | Physical presence in a specific country |
| WebRTC candidates | Possible network paths for real-time media | Whether this website used them in a decision |
| Browser or TLS fingerprint | A pattern of software characteristics | Whether a particular request was abusive |
| Cookies and account history | Continuity across visits | Whether traffic escaped a VPN |

**A useful distinction** · A public address exposed outside an intended tunnel is a routing concern. A browser retaining your home time zone is expected when you travel or use a VPN. Neither observation proves why a website refused a request.

## A challenge appears again

1. Keep the VPN connected. Note the time and whether the session reconnected during the challenge.
2. Check that the browser is current, its clock is accurate and required site scripts can load. A failed challenge widget and a rejected verification are different symptoms.
3. Complete the normal verification once. If it loops, stop repeated retries. Record the error or reference ID privately.
4. Compare with the service’s [official challenge guidance](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/challenge-solve-issues/) if the challenge is Cloudflare’s. For other providers, use their own help pages.

<details>
<summary>Would a residential address guarantee access?</summary>

No. Address classification, reputation, browser compatibility and account eligibility answer separate questions. A residential address can be shared or misclassified. A datacenter address can work for one service and fail for another. [Review the IP chapter](../06-IP-Intelligence/)

</details>

<details>
<summary>What can I send to support if I suspect a false positive?</summary>

“I use a VPN because my local network restricts access. On [date and time with time zone], I tried to [task]. I reached [last successful step] and then saw [exact message]. Could you check whether this was a false positive or an account restriction? The reference ID is [ID].”

Use a private official support channel. Keep passwords, cookies, authentication tokens and raw browser logs out of the message.

</details>

[Apply this to a real task →](../09-Testing/Service-cases.md)
