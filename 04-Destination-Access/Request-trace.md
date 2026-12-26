[Destination access](./) · [HTTP basics](../01-Foundation/04-The-web.md)

# The page opened. Why did the button fail?

A browser can download the page layout, load your account and fetch a list of projects in separate requests. A green check beside the first request says little about the last one.

## Follow one click

```mermaid
sequenceDiagram
 participant B as Browser
 participant E as Website edge
 participant A as Application
 B->>E: Load dashboard
 E-->>B: 200 · page layout
 B->>E: Load profile
 E->>A: Read account
 A-->>E: 200 · account details
 E-->>B: Show account
 B->>E: Show projects
 E-->>B: 403 · request refused
```

The final arrow shows what reached the browser. The edge might have generated the refusal or passed it along. We need more evidence to identify who made the decision.

## Read a practice log

This example is fictional. The intended task is to view projects.

| Time | Request | Result |
| --- | --- | --- |
| 10:02:00 | Page | 200 |
| 10:02:01 | Tab icon | 404 |
| 10:02:02 | Profile | 200 |
| 10:02:06 | Projects, immediately after the click | 403 |

<details>
<summary>Which line would you investigate first?</summary>

The projects request. It matches the action and timing. The browser can display a page without its tab icon. The 403 establishes a refusal, but its cause is still unknown.

</details>

## Try on a desktop browser

For a read-only action on your own account, open Chrome’s developer tools and select **Network** before performing the action once. Find the request matching its timing and purpose. The **Fetch/XHR** filter can help with data requests. Return to **All** if the action navigates to another page.

On a phone, record the screen reached and the exact visible error. Leave the HTTP status unknown if the app does not show it.

| Result | First interpretation | Useful follow-up |
| --- | --- | --- |
| No status | No HTTP response was captured for that request | Read the browser’s network or certificate error |
| 200 | HTTP request succeeded | Check whether the application reports an error inside the page |
| 3xx | Redirection or another follow-up step | Notice whether sign-in keeps repeating |
| 401 | Valid authentication is missing | Check whether the normal session expired |
| 403 | Request refused | Read the service message and identify the action |
| 404 | Resource unavailable at that path | Check the link and whether this resource matters |
| 429 | Rate limit reached | Respect the stated retry interval and check the relevant quota |
| 5xx | Server or upstream failure | Check service status and record the time |

**Keep only what you need.** A short note such as “project list, 10:02 local, 403” is usually enough to start. Avoid sharing raw network exports, authorization headers, cookies or full URLs containing private identifiers.

[Chrome Network panel](https://developer.chrome.com/docs/devtools/network/overview) · [HTTP status reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) · [Next · Verification](Verification.md)
