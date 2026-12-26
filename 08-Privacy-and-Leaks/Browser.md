[Privacy](./) · [Destination access](../04-Destination-Access/)

# My IP changed. Why does the website remember me?

Imagine opening a store after the VPN reconnects. Your account is still signed in, prices appear in a familiar currency and the page shows a verification prompt. Three observations can have three different explanations.

| Observation | A plausible source | What remains unknown |
| --- | --- | --- |
| My account is still open | A session cookie links the browser to a server-side session. | Whether the site considered the new IP risky |
| Yesterday’s image appears | A cache reused an older response. | Which cache supplied it |
| Search results are localized | Search region, language, account history or location settings | Which input influenced this result |
| Time zone says Tehran | The device or browser uses that zone. | Physical location and the VPN route |
| A verification page appears | A website requested an additional check. | The specific reason it did so |

## What can each observer see?

```mermaid
flowchart TD
 A["One browser visit"] --> B["Network connection"]
 A --> C["Browser environment"]
 A --> D["Account session"]
 B --> E["Public address and TLS greeting at the endpoint"]
 C --> F["Language, time zone and device features"]
 D --> G["Session history and signed-in identity"]
```

A **browser fingerprint** combines observable characteristics. A **TLS fingerprint** describes features of the connection greeting. Either can be shared by many users. A third-party checker cannot reveal a different website’s private decision rule.

## Two ideas from the original notes

<details>
<summary>Does Google sign-in look more human than signing in with email?</summary>

There is no evidence here that one method makes a visit more legitimate. Both can identify an account. Use the sign-in method associated with the account and record the exact step that failed. Changing methods can lead to a different account.

</details>

<details>
<summary>Would a fingerprint patcher solve a routing leak?</summary>

Changing reported browser attributes does not establish where packets travel. Untrusted modifications can also expose sensitive session data. Review routing through the VPN client and browser compatibility through the site’s support guidance.

</details>

**Practice** · A fresh IPv4 check shows the expected exit and a page still displays your saved delivery city. Which should you inspect first? Open your account’s delivery preferences. A saved city can explain the display without any change in the network path.

[Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies) · [Fingerprinting](https://developer.mozilla.org/en-US/docs/Glossary/Fingerprinting) · [Next · Android](Android.md)
