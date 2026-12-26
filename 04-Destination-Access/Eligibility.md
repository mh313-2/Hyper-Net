[Destination access](./) · [IP reputation](../06-IP-Intelligence/Reputation.md)

# I signed in. Why am I still denied?

**Authentication** asks who you are. **Authorization** asks whether that identity may perform an action on a resource. Signing in can succeed while permission to view a project is missing.

## Start with the words in the message

| If the message mentions… | Check first | Who can clarify it? |
| --- | --- | --- |
| Expired session or login required | Whether the normal sign-in finished | Account support |
| Wrong organization or identity domain | The intended account and sign-in route | Organization administrator |
| Missing permission for a named action | The current account, role and resource | Resource administrator |
| Subscription required or credit exhausted | Included features and remaining balance | Billing or plan support |
| Request limit or retry interval | The specific limit and stated wait time | Service documentation |
| Unsupported country or region | Official availability of the particular feature | Service support |
| VPN or proxy restriction | The exact policy wording and whether classification appears incorrect | Site operator |
| Only “Access denied” | Last successful step and any reference ID | Site operator |

## Three meanings of region

A cloud console can use **region** to mean where resources run. An IP checker may use it for an **estimated network location**. A service may also use the word for **where it offers a product**. These can all differ.

**Example** · A console shows an empty resource list in one cloud region. Before assuming a country restriction, compare the selected region and account with your existing resource information. An empty list alone establishes neither a denial nor a location error.

A geographic notice may reflect product availability, licensing, legal requirements or a classification mistake. Record what the service explicitly states. If a notice appears incorrect, ask the provider to review it. The message alone cannot establish the legal basis.

## Decide where to ask for help

<details>
<summary>AWS names a denied action and a role. Should I start with my ISP?</summary>

Start with the administrator responsible for that role. Provide the action and relevant resource privately. AWS documents several policy types that can deny an action. [AWS access-denied guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html)

</details>

<details>
<summary>Oracle shows a sign-in page but the expected identity domain is missing.</summary>

Check the intended cloud account or tenancy and the official sign-in route with the administrator. An identity domain groups identities in the account. It is different from a website domain used in DNS. [Oracle sign-in guide](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signinginIdentityDomain.htm)

</details>

<details>
<summary>OpenRouter’s catalog works but my usual application reports 429.</summary>

Check the relevant rate-limit message and wait as directed. A catalog visit and an API request are separate tasks. A 429 alone does not reveal whether a limit was tied to an account, a model or another factor. [OpenRouter limits](https://openrouter.ai/docs/api_reference/limits)

</details>

[Practice with four cases →](Cases.md)
