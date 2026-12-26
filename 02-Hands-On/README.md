[Study map](../) · [Original headings](../Topics.md) · [Infrastructure overview](Infrastructure.md)

# 02 · Hands-On

**Can I tell which part of a website is working?** Start with a name, run a tiny site on your own computer, then put each piece of a hosted site in the right place.

| Stop | Activity | What you can observe |
| --- | --- | --- |
| 1 | [Look up a name](#first-lookup) | Resolver and destination addresses |
| 2 | [Run a local website](Local-site.md) | A successful request, a missing page and a stopped server |
| 3 | [Read a DNS zone](Domains.md) | Which names point where and who controls them |
| 4 | [Compare hosting choices](Hosting.md) | VM, app platform and hosted script |
| 5 | [Separate SSH, root and panels](Access.md) | Who connects and what they can change |
| 6 | [Inspect HTTPS and Cloudflare](HTTPS.md) | Where each encrypted connection ends |
| 7 | [Diagnose a broken visit](Checkpoint.md) | Choose the next check from the evidence |

On a phone, use the browser lookup and the example logs. The local server exercise uses a computer with Python 3. All seven stops can be studied without a cloud account or a purchase.

## First lookup

**Prediction** · Which part of `https://example.com/news` belongs in a DNS lookup?

On Windows open Command Prompt. On macOS open Terminal. On a phone, use the [browser lookup](https://dns.google/resolve?name=example.com&type=A) and look under **Answer** for **data**. That link uses Google’s resolver, which may answer differently from your device’s usual resolver.

```text
nslookup example.com
```

| In the command output | Meaning |
| --- | --- |
| First server and address | The resolver your command asked |
| Name | The name being looked up |
| Address or addresses below the name | The answer for the website |

- [ ] Find one address in the answer. IPv4 uses dots. IPv6 uses colons.
- [ ] Open [example.com](https://example.com/) in your browser.
- [ ] Explain what the browser did beyond looking up the name.

<details>
<summary>Why might my browser behave differently from nslookup?</summary>

The browser can use its own DNS service or a saved result. The command shows one lookup. It cannot tell you exactly which address the browser used.

</details>

## Optional · See a failed lookup

```text
nslookup example.invalid
```

The ending `.invalid` is reserved for names that should fail. Compare “non-existent domain” with a timeout. The first means you received an answer saying the name does not exist. The second means the command stopped waiting for an answer.

[Review DNS](../01-Foundation/02-DNS.md) · [Continue Foundation](../01-Foundation/03-Packets-and-ports.md) · [Next · Run a local website →](Local-site.md)
