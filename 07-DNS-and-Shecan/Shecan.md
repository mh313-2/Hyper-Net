[DNS & Shecan](./) · [Smart DNS model](Smart-DNS.md)

# 3 · What does Shecan actually document?

**Shecan addresses the destination side of the problem.** Its Persian FAQ distinguishes services that restrict access from Iran from sites filtered within Iran. It says local filtering remains in effect.

## Read the claims carefully

| Provider statement | Practical meaning | Still unknown |
| --- | --- | --- |
| Shecan describes DNS-based handling for selected domains. | A supported hostname and an unrelated checker may behave differently. | The precise path of any one connection |
| The FAQ says the country used for covered connections can vary under ordinary service. | Two visits may have different network observations. | Whether the address changed during your visit or caused a refusal |
| The homepage provides a domain coverage lookup. | Check the exact public hostname rather than inferring coverage from a brand logo. | Whether the login, API and every feature work |
| Shecan describes a DNS configuration app and a separate Chrome extension. | Distinguish the client mode when comparing reports. | Which component affected a particular result |

Sources in Persian · [Official FAQ](https://shecan.ir/faq/) and [service overview and coverage lookup](https://shecan.ir/). These are provider descriptions. No live account, traffic capture or independent backend inspection was used here.

## Find the relevant sections in Persian

| Search the page for | Question it helps answer |
| --- | --- |
| سایت‌های تحریمی | Which side of the connection is restricting access? |
| فیلترینگ داخل کشور | Does the service address domestic filtering? |
| کشور خاص | Does the provider describe a consistent country? |
| بررسی دامنه | Is this particular domain listed? |

## What if my VPN is already running?

Three facts can differ. Your phone may display a configured resolver. Your VPN may supply another. A browser can choose its own encrypted resolver. A saved setting by itself does not establish which resolver answered the request.

<details>
<summary>My phone shows Shecan, but an online test shows a different DNS company. Did my VPN leak?</summary>

The test might report an upstream resolver, the browser may use its own DNS or the VPN may supply a resolver. The reported company alone cannot establish whether the DNS connection traveled outside the VPN. [Compare provider choice and route](../08-Privacy-and-Leaks/DNS-path.md).

</details>

<details>
<summary>Amazon opens. Can I mark AWS as working?</summary>

Record only the Amazon action that finished. AWS uses different services, accounts and permissions. A successful retail page cannot establish whether an AWS console action is authorized. Apply the same distinction to Oracle sign-in versus a resource list, or OpenRouter’s catalog versus an app request.

</details>

## When to stop investigating DNS

If the service responds with a specific missing permission, rate limit or eligibility notice, follow that message first. If a single hostname cannot resolve, record the DNS error for that hostname. A generic 403 leaves the cause open.

[Next · Three-host exercise](Lab.md) · [Account and policy messages](../04-Destination-Access/Eligibility.md)

[Compare with WhiteDNS Android](WhiteDNS.md) · [Practical test](Compare.md)
