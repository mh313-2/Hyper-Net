[Study map](../) · [Private dashboard](../09-Testing/Dashboard.md)

# What would a better connection actually fix?

**Goal** · Complete ordinary tasks reliably from Iran, with no subscription, overseas hardware or overseas contact. Keep the VPN you need connected. A residential label is only one clue.

## Separate three outcomes

| What I observe | Where to spend effort |
| --- | --- |
| Several unrelated services stop responding | Investigate connectivity, DNS and tunnel interruptions. |
| An otherwise available service repeatedly asks for verification | Check whether the connection changed during verification. Preserve the site’s reference ID for support. |
| The provider explicitly excludes the requested use, or the account lacks permission | Check eligibility or use an available alternative. Leave it out of a network comparison. |

A generic 403 stays **unexplained** until the service gives a reason. Do not silently discard unexplained failures.

## Choose better test cases

| Task | What it tells me |
| --- | --- |
| Open the [Hyper-Net README](../) and a recent commit on GitHub | A useful developer-site baseline. [GitHub documents its license for Iran](https://docs.github.com/en/site-policy/other-site-policies/github-and-trade-controls). This does not predict another site’s policy. |
| Open an Amazon retail offer where available | Separate reaching the product page from shipping eligibility. Keep AWS account permissions separate. |
| Find a model in OpenRouter’s public catalog | Tests the catalog. The [key-specific catalog](https://openrouter.ai/docs/api_reference/models) can differ, and [section 6.8](https://openrouter.ai/terms) describes possible request-origin errors. Record model access separately where eligible. |
| Oracle Cloud from Iran | [Oracle’s published policy](https://www.oracle.com/corporate/security-practices/corporate/governance/global-trade-compliance/) explicitly restricts cloud access from Iran. Use the fictional exercises for learning. Exclude this from live VPN scoring. |

## Why a free shared VPN can still be useful

A site can recognize an established VPN network and decide how to handle abuse. [Proton describes a program for site operators](https://protonvpn.com/vpn-traffic-you-can-trust) to address abuse without blanket blocking. There is no evidence here that a particular target participates. You cannot enable that relationship from your phone.

For Cloudflare Managed Challenges, [the challenge and its solution must come from the same IP](https://developers.cloudflare.com/cloudflare-challenges/concepts/how-challenges-work/). A change midway can invalidate the solution. Keep the same session during normal verification. A stable VPN icon does not prove the public IP remained unchanged.

## A no-cost first experiment

1. Use your current trusted VPN. Choose GitHub and one eligible task that actually gives you trouble.
2. Over five normal visits, keep the device, browser and task consistent. Record completion, verification and any reconnect. If an explicit restriction appears, stop and document it separately.
3. Compare each task separately in the [dashboard](../09-Testing/Dashboard.md). The overall card measures task completion. It does not assign blame to the VPN.
4. If the baseline works but one service fails, inspect [the first failed request](Request-trace.md). For a repeatable challenge, use the [private support template](./). If both fail together, investigate [the path](../03-Egress-Filtering/Evidence.md).

**When the goal is learning** · If you only need a Linux environment for an exercise, [GitHub Codespaces](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) includes a limited personal allowance where available. Check the usage limit and avoid paid overage. It is a development workspace, not a residential connection.
