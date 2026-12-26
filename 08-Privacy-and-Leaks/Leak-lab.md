[Hyper-VPN](../05-Hyper-VPN/) · [Privacy checklist](./)

# Did traffic leave the tunnel?

Start by writing the expected behavior. This paper exercise uses invented results. **The browser should use the VPN for IPv4 and IPv6. A music app is deliberately excluded. DNS should travel inside the tunnel.**

| Observation | Before | With VPN |
| --- | --- | --- |
| Browser public IPv4 | Home network | VPN exit |
| Browser public IPv6 | Home network | Same home address |
| Music app source | Home network | Home network |
| Resolver reported by browser test | Provider A | Provider B |
| Website account | Signed in | Still signed in |

## Predict each verdict

<details>
<summary>1 · Does the IPv4 result prove full protection?</summary>

It supports a changed route for that browser request. A fresh IPv6 request showing the original public address conflicts with the intended rule. Check IPv6 support and exclusions before relying on the tunnel. A private or link-local address displayed by a browser is different from a public address observed by a remote server.

</details>

<details>
<summary>2 · Is the music app leaking?</summary>

Its direct connection matches the stated split-tunnel rule. Change the rule to “every app must use the VPN” and the very same observation becomes a problem.

</details>

<details>
<summary>3 · Does seeing Provider B prove DNS bypassed the VPN?</summary>

No. A browser can choose a separate DNS-over-HTTPS resolver while still reaching it through the VPN. The resolver identity and the network route are separate facts. Check the browser’s secure DNS settings and the VPN’s documented DNS policy. If the route cannot be observed, record it as unknown.

</details>

<details>
<summary>4 · Is a remembered login an IP leak?</summary>

A session cookie can keep you signed in across a network change. A Google sign-in and a direct email login can both identify an account. The original note about one method looking more natural is an unverified hypothesis.

</details>

## Run a small check on your own device

Use only a trusted VPN you already have. Otherwise continue with the practice data above. A public test site receives the connection information it measures. Keep real addresses and screenshots private.

- [ ] Record the VPN mode and excluded apps. Keep the same device, network and browser.
- [ ] Compare a fresh [IP and DNS check](https://ipleak.net/) with the VPN off and on. Write “home,” “exit” or “unknown” instead of raw addresses.
- [ ] Distinguish a missing IPv6 result from a verified tunneled IPv6 connection.
- [ ] Repeat after the device sleeps. Record whether the tunnel reconnects. A change after sleep does not establish that battery saver caused it.

**Interruption matters.** A kill switch is intended to block traffic when the tunnel fails. Automatic reconnection can leave a gap. If you test interruption behavior, close private sessions and use only harmless traffic. Manually tapping Disconnect can trigger different behavior from an unexpected failure. [Android VPN controls](https://developer.android.com/develop/connectivity/vpn)

## What a browser can remember

| Clue | What it can explain |
| --- | --- |
| WebRTC | A real-time connection can gather candidate addresses. Distinguish local, public and relay addresses before drawing conclusions. |
| Cache and cookies | Stored content or a remembered session can survive a change of IP. |
| Time zone, language and search region | Localized results can reflect preferences, account history or device settings. |
| Fingerprints and app modifications | Metadata can help distinguish clients. A patcher or spoofing tool can introduce new inconsistencies or expose data. |

[WebRTC address handling](https://www.rfc-editor.org/rfc/rfc8828.html) · [DNS over HTTPS](https://www.rfc-editor.org/rfc/rfc8484.html) · [Try the checkpoint](../04-Destination-Access/Checkpoint.md)

[Which IP address did the browser show?](../06-IP-Intelligence/Addresses.md)
