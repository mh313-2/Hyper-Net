[IP intelligence](./) · [Destination access](../04-Destination-Access/)

# 3 · Did the website block my IP?

A shared exit can have a history you had no part in. The difficult question is whether that history explains **this** visit.

## Four different decisions can look alike

| Possible decision | What it uses | What would support this explanation? |
| --- | --- | --- |
| Address reputation | History associated with an address or range | The service confirms a reputation rule affected this request. |
| Network category | A hosting, proxy or VPN classification | An explicit notice identifies the network category. |
| Verification | A request for extra proof or a check that failed to load | A challenge is visible or its script reports an error. |
| Account authorization | Permissions for an action, membership or subscription | An account-specific error names the missing permission. |

A site can also apply rules to an entire network by ASN. [Cloudflare’s rule documentation](https://developers.cloudflare.com/waf/tools/ip-access-rules/) illustrates that capability. It cannot tell you which rule another website used.

## Why a shared exit matters

Imagine a fictional service allows 100 requests per minute per source address. Other customers sharing the exit have already made 100 requests. Your first request can hit the limit. A different site might count by signed-in account, so the same exit can work there.

<details>
<summary>My request returned 429. Does that confirm the shared-exit explanation?</summary>

It supports a rate-limit explanation. The service might count by account, organization, API key, IP or a combination. Check the exact message and any stated retry interval. Leave the counting rule unknown unless the service identifies it.

</details>

## What should I do with conflicting evidence?

| Observation | Useful next step |
| --- | --- |
| A checker says “high risk,” but my task finishes | Record success. Keep the checker’s estimate separate. |
| An ordinary challenge succeeds | Count one completed task and one verification. |
| Verification keeps restarting | Record the last working step, check the browser and connection, then use the [support checklist](../04-Destination-Access/). |
| A database appears to place the VPN exit in the wrong city | Ask the operator to confirm the exit location. Your home city is not evidence about the server’s city. |
| A site explicitly states an account or regional restriction | Check the stated eligibility rule. Ask the service to review any factual mistake. |
| A generic 403 appears | Save the message and reference ID privately. The cause is still unknown. |

**Two different correction requests** · A location database can review its data. The website can review its decision. For example, [MaxMind’s correction process](https://www.maxmind.com/en/geoip-data-correction-request) concerns its own records. A correction there cannot guarantee a change on a website using another source.

[Next · Practice three cases](Case-lab.md)

[Check a public IP for free](../06-IP-Intelligence/Free-checks.md) · [Interpret conflicting labels](../06-IP-Intelligence/Conflicts.md)
