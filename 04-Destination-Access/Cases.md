[Destination access](./) · [Dashboard guide](../09-Testing/Dashboard.md)

# Four visits, four different outcomes

These fictional examples use the same VPN session. Assume the tunnel stayed connected. Before revealing each answer, decide what finished, whether verification appeared and which fact would help next.

## 1 · Amazon retail

You want to see an offer. The browser asks you to verify once. You finish the check and the offer appears.

<details>
<summary>Did access fail?</summary>

**Finished · Verification Yes.** The task succeeded with an extra step. A challenge alone does not establish poor IP reputation or an accusation of abuse. If it starts repeating, compare [challenge symptoms](Verification.md).

</details>

## 2 · AWS

You want to list resources. No verification appears. The console opens and a message says the current role lacks permission for the list action.

<details>
<summary>Where should the next question go?</summary>

**Failed · Verification No.** Ask the role administrator to review the named action. The resource list is the target task. A working console homepage is only an intermediate step. [Authorization guide](Eligibility.md)

</details>

## 3 · Oracle Cloud

You want to view an existing compartment. The sign-in screen lacks the identity domain in your account instructions. Your notes do not say whether a challenge appeared.

<details>
<summary>Does an empty field in the notes mean no verification?</summary>

**Failed · Verification Unknown.** Check the tenancy and sign-in instructions first. Preserve missing information as unknown. [Compare identity and location](Eligibility.md)

</details>

## 4 · OpenRouter

You want your existing app to complete its usual request. A catalog page loads normally. The app receives HTTP 429 with a rate-limit message. No verification appears.

<details>
<summary>Which result belongs in the log?</summary>

**Failed · Verification No.** Log the app request. Respect the stated waiting period. Search in the catalog would be a different test. [Read the status](Request-trace.md)

</details>

## Check the dashboard

Use a separate practice session in the [offline dashboard](../09-Testing/Dashboard.md). Do not load or overwrite a personal log. Enter the four rows, select **All services**, then reveal the totals.

<details>
<summary>What should the three cards show?</summary>

- **Task completed** · 1 of 4, or 25%.
- **Completed with stable tunnel** · 1 of 4, or 25%.
- **Verification with stable tunnel** · 1 of 3 known outcomes, rounded to 33%.

These percentages check the arithmetic. Four different tasks cannot tell you which service is most reliable. The three failures each point to a different next check. None demonstrates an IP reputation block.

</details>

**What would change that conclusion?** A service message explicitly naming a network category supports a network restriction. A support reply confirming an address-reputation decision is stronger evidence about the particular visit. [Review the evidence](../06-IP-Intelligence/Reputation.md)

[Return to the symptom map](./) · [Check network privacy](../08-Privacy-and-Leaks/)
