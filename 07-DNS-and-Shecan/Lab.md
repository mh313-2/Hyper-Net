[DNS & Shecan](./) · [Testing dashboard](../09-Testing/Dashboard.md)

# 4 · The homepage works. Why is the project list empty?

**Goal** · View an existing project. The VPN stays connected. Use the fictional observations below. No DNS change, subscription or live account is needed.

```mermaid
sequenceDiagram
 participant B as Browser
 participant W as www.garden.example
 participant L as login.garden.example
 participant A as api.garden.example
 B->>W: Load page
 W-->>B: 200 · page opens
 B->>L: Continue existing session
 L-->>B: 200 · account shown
 Note over B: API hostname lookup times out
 Note over A: No HTTP request in this example
```

## Visit A · Lookup failed

| Hostname | Resolver observation | Browser result |
| --- | --- | --- |
| www.garden.example | A answer received | Homepage opens |
| login.garden.example | Saved address reused | Account shown |
| api.garden.example | Lookup timed out, no usable address | Project list fails |
| unrelated.example | A answer received | Control page opens |

<details>
<summary>1 · Which result is most relevant to the project list?</summary>

The API lookup. The control shows another name worked. The page and login successes do not establish that the API hostname resolved. There is no HTTP status from that API in this example.

</details>

<details>
<summary>2 · Does the timeout prove the name is unsupported by Shecan?</summary>

No. We do not even know which resolver answered the other requests. A timeout can occur before any DNS response arrives. An explicit negative answer such as NXDOMAIN is a different observation.

</details>

## Visit B · Same symptom, different evidence

On a later ordinary visit the API hostname resolves, TLS completes and the projects request returns **403** with a message naming a missing permission. No verification appeared on either visit. Both tunnels stayed stable.

<details>
<summary>3 · What should change in the diagnosis?</summary>

For Visit B, follow the named permission with the account administrator. The request reached an HTTP responder. The earlier DNS timeout does not explain that permission message. Both visits failed the user’s task, for different observed reasons.

</details>

<details>
<summary>4 · How should I score the two visits?</summary>

Both are **Stable / Failed / Verification No**. The dashboard shows 0 of 2 tasks completed and 0 of 2 verification prompts. Keep the different failure stages in private notes. Completion rates alone cannot distinguish the causes.

</details>

## Use the same method on a real visit

Keep your required VPN connected. Do not change resolver settings during the observation.

- [ ] Choose one action, such as viewing an existing Oracle resource or searching the OpenRouter catalog.
- [ ] Note the last successful step. On desktop, use the [Network panel lesson](../04-Destination-Access/Request-trace.md). On mobile, record the visible error and leave unseen hostnames unknown.
- [ ] If you already have a lookup result, note the hostname, time, record type and resolver if known. A separate lookup can differ from what the browser used.
- [ ] Record whether the task completed. Keep private URLs, account names and network logs out of this public notebook.

**My note** · “The page reached ___. The first failed step was ___. The evidence was ___. I still cannot tell ___.”

[Compare DNS answers](../09-Testing/DNS.md) · [Read a failed request](../04-Destination-Access/Request-trace.md) · [Return to the map](../)
