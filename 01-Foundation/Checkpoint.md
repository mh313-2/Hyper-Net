[Foundation](./) · [Full syllabus](../Topics.md)

# Foundation checkpoint

Predict each answer before opening it. Mark a topic when you can explain the reason in your own words. Revisit only the uncertain ones.

<details>
<summary>1 · Full Wi-Fi bars, but DNS times out. What do the bars establish?</summary>

Signal strength to the access point. The gateway, upstream connection and resolver still need checking.

[Review this topic](Layers.md)

</details>

<details>
<summary>2 · Two devices use the same local source port. How can replies find the right device?</summary>

A home router can assign different public source ports and keep a translation table.

[Review this topic](Two-devices.md)

</details>

<details>
<summary>3 · I clear my browser cache. Why might an old address still appear?</summary>

The OS or recursive resolver may still have an unexpired record.

[Review this topic](DNS-lookup.md)

</details>

<details>
<summary>4 · A school adds a proxy to my browser. Who opens the next connection?</summary>

The forward proxy opens it on the browser’s behalf.

[Review this topic](Proxies.md)

</details>

<details>
<summary>5 · I remove the browser proxy. Why might the origin still see a proxy as its peer?</summary>

The website can operate a reverse proxy independently.

[Review this topic](Proxies.md)

</details>

<details>
<summary>6 · Two empty CDN edges ask for one photo in sequence. Can the origin receive only one request?</summary>

Yes, if both use the same shield and it can reuse the first response.

[Review this topic](CDN.md)

</details>

<details>
<summary>7 · A server accepts my connection but returns 403. Is the IP unreachable?</summary>

An HTTP responder was reachable. The response alone cannot identify the policy or prove the origin received it.

[Review this topic](../06-IP-Intelligence/)

</details>

<details>
<summary>8 · A CDN sits between a domestic relay and a foreign origin. What does my device contact first?</summary>

The domestic relay. Moving the CDN in front of the domestic relay changes the first hop in this service diagram.

[Review this topic](05-Architectures.md)

</details>

[Try a real lookup](../02-Hands-On/) · [Study the full route](../05-Hyper-VPN/)
