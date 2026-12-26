[Privacy](./) · [Study map](../)

# Five reports, five decisions

Each case is fictional. Before opening the answer, name one thing you know and one thing you still need to check.

<details>
<summary>1 · A call lists a private host address and a separate relay address. Did my ISP address escape?</summary>

The list does not establish that. A relay can have its own address. Identify the scope of the host address and distinguish candidates from the selected path.

[Review this case](WebRTC.md)

</details>

<details>
<summary>2 · The browser shows the expected VPN IPv4, but IPv6 has no result. Is IPv6 protected?</summary>

Unknown. The test may lack IPv6 connectivity. Record IPv4 as observed and IPv6 as unverified.

[Review this case](WebRTC.md)

</details>

<details>
<summary>3 · The browser uses a different encrypted resolver. Did DNS leave the tunnel?</summary>

A different resolver can still be reached through the tunnel. Check whether your rule concerns provider choice, network path or both.

[Review this case](DNS-path.md)

</details>

<details>
<summary>4 · The website shows Tehran time and asks for verification. Was my time zone the cause?</summary>

The two events occurred together. That does not identify the rule. Check whether the challenge loads and record the site’s exact message.

[Review this case](Browser.md)

</details>

<details>
<summary>5 · The website worked before sleep and after waking. Did the kill switch work?</summary>

The interruption interval is unobserved. A successful request after waking confirms only the later connection.

[Review this case](Android.md)

</details>

## Apply the distinction to a website visit

A verification screen appears and you complete the task. The time zone differs from the VPN exit. You did not observe tunnel status during the visit.

<details>
<summary>How should I record this in the dashboard?</summary>

Choose **Finished**, verification **Yes**, tunnel **Unknown**. The visit contributes to overall completion. It stays outside the two metrics restricted to stable tunnels. The time zone belongs in a separate private observation.

</details>

[Record a visit](../09-Testing/Dashboard.md) · [If verification keeps repeating](../04-Destination-Access/Verification.md)
