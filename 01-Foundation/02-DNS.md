[Study map](../) / [Foundation](./)

# How does my browser find a website?

You type **https://example.com/news**. Split it into three pieces.

| Piece | Job |
| --- | --- |
| `https://` | How to communicate securely |
| `example.com` | The name to look up |
| `/news` | What to request from the website |

**DNS** stands for Domain Name System. For a web visit, think of it as a directory that helps the browser find an IP address for a name.

```mermaid
sequenceDiagram
    participant B as Browser
    participant D as DNS resolver
    participant W as Web server
    B->>D: What address goes with example.com?
    D-->>B: Here are the addresses I found
    B->>W: Connect using one address and set up HTTPS
    B->>W: Request /news
    W-->>B: Return a page or an error
```

The **resolver** is the service that looks up the answer for you. It can ask other DNS servers. A **cache** is a temporary saved answer, so a repeat visit may skip the lookup.

## Predict before you click

<details>
<summary>1 · Does DNS need to know that I want /news?</summary>

No. For this lookup it needs <code>example.com</code>. The browser sends the path to the web server over the encrypted connection.

</details>

<details>
<summary>2 · Two people get different IP addresses for the same name. Is one wrong?</summary>

Both answers can be valid. A website can use several servers, and DNS answers can vary with location or time.

</details>

<details>
<summary>3 · DNS returned an address. Will the page definitely open?</summary>

No. You found an address. The browser still has to reach the server, establish HTTPS and request the page.

</details>

**Remember** · DNS helps you find the server. The web server handles the page request.

[Try a real lookup →](../02-Hands-On/) · [Continue to packets →](03-Packets-and-ports.md)

[Go one level deeper · Where does the resolver get its answer?](DNS-lookup.md)
