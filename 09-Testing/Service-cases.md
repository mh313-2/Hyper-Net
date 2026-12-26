[Start](../) · [Why access fails](../04-Destination-Access/) · [Testing](./)

# Real Test ⭐ · Can I use the service?

Keep the VPN connected throughout. Use the same device, browser, account and task across ordinary visits. Record any reconnection. No new accounts, purchases or automated requests are needed. The examples below are practice cases, not measurements of any account.

[Check availability first](../04-Destination-Access/What-to-test.md). For Iran, use GitHub as a baseline and keep Oracle Cloud as a fictional exercise.

## Choose the action that matters

| Service | Small repeatable task | If it fails, distinguish… |
| --- | --- | --- |
| Amazon retail | Open an item and view the selected offer | A verification loop, a missing offer and a delivery limitation |
| Amazon Web Services | View an existing resource list in the intended account and region | A denied AWS action versus a site-wide challenge |
| Oracle Cloud · paper case only | Read the fictional sign-in example below | Identity domain, tenancy selection and permissions |
| OpenRouter | Find a known model in the catalog. If you use an app, log its next ordinary request separately. | Catalog access, account limits and a provider-side error |

### Case A · Amazon and AWS

The store requests verification, you finish it and the product opens. The AWS console also opens, but one resource action returns an explicit IAM denial.

<details>
<summary>Are those two failures caused by the same exit IP?</summary>

The retail visit succeeded with verification. The AWS action failed with a permission message. Check the named action and identity in [AWS access-denied guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html). Keep retail and cloud results separate.

</details>

### Case B · Oracle

The sign-in page opens but the expected identity domain is missing.

<details>
<summary>What should I check before investigating IP reputation?</summary>

Confirm the cloud account name, tenancy and sign-in route from the original account information. Use [Oracle’s console sign-in guide](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signinginIdentityDomain.htm). A missing identity option alone gives no reason to blame the VPN.

</details>

### Case C · OpenRouter

The model catalog loads. An existing application records a Responses API error with HTTP 429 and a rate-limit message.

<details>
<summary>What worked, and what failed?</summary>

Catalog access worked. The API request did not complete. Record the rate limit, respect any stated wait period and check [OpenRouter’s Responses API error guide](https://www.openrouter.ai/docs/api_reference/responses/error-handling). A set of CDN addresses cannot explain that response by itself.

</details>

## Keep a private scorecard

Copy this table into private notes. Choose a single task per row. Record the literal message before drawing conclusions.

| Date and service | Task | Tunnel stayed up? | Last step or message | Finished? | Challenge? |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**Example for five visits to the same task**

| Outcome | Visits |
| --- | --- |
| Completed directly | 2 |
| Completed after verification | 1 |
| Verification loop | 1 |
| Tunnel disconnected before the site responded | 1 |

- **End-to-end success** · 3 of 5 visits completed (60%).
- **Target access with a stable tunnel** · 3 of 4 completed (75%).
- **Verification frequency with a stable tunnel** · 2 of 4 encountered a challenge (50%).

One failed visit belongs to the connection stage. The other reached a verification loop. If tunnel stability is unknown, leave that visit out of the stable-tunnel calculation and report it separately. With no stable visits, report “no data.” Keep failed attempts in the overall count.

**What improved?** Compare the same task over similar time windows. More successful visits indicate better access. Fewer challenges at the same completion rate indicate less friction. A higher speed-test score alone answers neither question.

[Other target services](Real-tests.md) · [How to interpret a checker](Tools.md)

[Record these outcomes in the offline dashboard](Dashboard.md)
