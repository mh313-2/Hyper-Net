[Comparison](../10-Other-Tools/DNS-tools.md) · [Dashboard](../09-Testing/Dashboard.md)

# Practical test · Which part worked?

**Keep your required VPN active.** Use your current setup or an earlier observation. No new app, DNS change or paid account needed. If you have only one setup, leave the other results unknown.

## One ordinary visit

1. **Choose a task.** For example, find one model in the OpenRouter catalog. Keep the device, app, account and task the same across observations.
2. **Record the active setup.** For Shecan or Smart DNS, note the browser’s DNS setting and any known resolver. For WhiteDNS, note proxy or VPN mode, selected engine and whether this app is included. Leave uncertain fields blank.
3. **Identify the failing hostname.** Use the desktop [Network panel](../04-Destination-Access/Request-trace.md) or the visible phone error. For Shecan, compare the public hostname with the provider’s [coverage lookup](https://shecan.ir/). Do not submit private URLs.
4. **Record the outcome.** Did the task finish? Was verification required? If you already have a browser DNS report, compare it with the intended resolver. A separate lookup cannot prove the route of this request.

| Setup and mode | First failed step | Exact result | Task finished? |
| --- | --- | --- | --- |
| Current | | | |
| Earlier comparable visit, if available | | | |

## Interpret the result

| What happened? | Next useful check |
| --- | --- |
| Homepage loads, login hostname times out | Look at that hostname’s resolution and coverage separately. |
| IP checker stays the same | Selective handling remains possible. The checker and target may use different routes. |
| WhiteDNS proxy shows ready, another app fails | Check whether that app uses the local proxy. Listener readiness only confirms the local step. |
| WhiteDNS VPN shows connected, a task fails | Check app inclusion, then the first failed request. |
| A resource request returns a specific permission denial | Review the account role. DNS already worked well enough to reach a responder. |

<details>
<summary>Practice · A covered homepage opens. The API returns 429. Did Smart DNS fail?</summary>

The API responded with a rate-limit message. The task failed, but this observation cannot establish a DNS failure or which route carried the request. Respect the stated waiting period. Log the API task separately from the homepage.

</details>

**For a fair comparison** · Keep a separate private note for each setup. The dashboard groups by service, so use separate saved logs if comparing two setups. A difference between old and new visits is a clue. Time, cache state and service availability may also have changed.
