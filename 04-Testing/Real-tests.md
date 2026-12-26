[Testing](./) · [Folder map](../Topics.md)

# Does the service I use actually work?

| Original tool shortlist | Question |
| --- | --- |
| IPLeak.net ⭐, BrowserLeaks.com | Which addresses, DNS resolvers or browser signals appear? |
| IPHey.com ⭐, fv.pro | What does this checker infer about the browser or IP? |
| PrivacyTests.org | How do browser privacy features compare under its test conditions? |
| DNSChecker.org | Do different locations return different DNS answers? |
| Speedtest.net | How fast is the path to this test server? |

## Real Test ⭐

Pick one service you normally use from **Azure, Oracle, GCP, OpenRouter, AWS, Roboflow or Antigravity**. Loading a homepage, signing in and completing a normal permitted task are three separate checks.

| Trial | Network and VPN | DNS | Page | Normal task | Time or error |
| --- | --- | --- | --- | --- | --- |
| A | Wi-Fi, off | Default | | | |
| B | Wi-Fi, on | Record actual resolver | | | |
| A again | Wi-Fi, off | Default | | | |

**Auto connection test** · Ask what the app actually checked. A successful connection to a test endpoint does not guarantee another service will work. Repeat after a short interval and record failures too.

**Original OpenRouter question** · Multiple CDN addresses can describe the receiving side. They do not establish that the sender’s public IP rotated. Compare exit observations separately and leave the service’s internal decision unknown.

Keep account details, raw IPs and credentials out of this public notebook.
