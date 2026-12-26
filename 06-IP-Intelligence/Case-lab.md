[IP intelligence](./) · [Offline dashboard guide](../09-Testing/Dashboard.md)

# 4 · Three websites, one VPN session

**Practice only.** These are fictional visits. The tunnel stayed connected throughout. A separate checker showed the same hosting address before and after. We have no server logs from the three services.

| Visit | Intended task | What happened |
| --- | --- | --- |
| Amazon retail | View an offer | Verification appeared once. The offer then loaded. |
| Oracle Cloud | List resources | Sign-in worked. A message said the account lacked permission for that action. |
| OpenRouter | Find a model in the catalog | Search returned the expected model without a challenge. |

## Predict before opening

<details>
<summary>1 · How many tasks succeeded? Which visit provides evidence of an IP block?</summary>

Two of three tasks finished. Amazon required verification. Oracle returned an authorization message. OpenRouter completed normally. None of the observations establishes an IP block. A stable tunnel does not guarantee identical exit routes to all three services.

</details>

<details>
<summary>2 · What should I enter in the dashboard for Oracle?</summary>

Choose Oracle Cloud, Stable, Failed and Unknown for verification. The example does not say whether verification appeared. The intended task was listing resources, so a successful sign-in alone does not count as a completed visit.

</details>

<details>
<summary>3 · What will the dashboard show for all three visits?</summary>

Overall completion and stable-tunnel completion are both 2/3, rounded to 67%. Verification is 1/2, or 50%, because only two visits have known verification outcomes. Use the individual service filters before comparing repeat visits.

</details>

<details>
<summary>4 · The next visit fails after the tunnel drops. Did reputation get worse?</summary>

The connection failed before you could evaluate the destination. With that fourth failed visit, overall completion falls to 2/4. Stable-tunnel completion stays at 2/3. Investigate [Stage 1](../03-Egress-Filtering/) separately.

</details>

## Apply it privately

Use the [dashboard](../09-Testing/Dashboard.md) with an empty practice log. Save any real data first. Clear fictional rows before collecting actual results.

- [ ] Name the exact task and mark whether it finished.
- [ ] Separate an observation from a guess about the site’s rule.
- [ ] Keep the VPN connected. Use the next ordinary visit to check consistency.
- [ ] Keep identifiers, full addresses and screenshots out of the public notebook.

[Return to the Stage 2 guide](../04-Destination-Access/) · [Real service cases](../09-Testing/Service-cases.md)
