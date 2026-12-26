[Study map](../) / [Foundation](./)

# How does a page arrive?

Your browser is the **client**. A **server** is software or a computer that answers requests. HTTP gives them a common way to ask and answer.

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    B->>S: Set up HTTPS
    S-->>B: Present certificate during setup
    B->>S: GET /news
    S-->>B: 200 OK and page content
    B->>S: GET /photo.jpg
    S-->>B: 404 Not Found
```

**HTTPS** uses TLS to protect data in transit. The browser checks the certificate against the requested name and other trust rules. A secure connection can still lead to a dishonest website.

**Try it.** In the example above, the text loads but the photo is missing. Did DNS fail?

<details>
<summary>Reveal the clue</summary>

The server answered both requests. The 404 means the requested photo was unavailable at that path. Check the image link first.

</details>

<details>
<summary>Where do VPS and CDN fit?</summary>

A **VPS** is a virtual computer you rent. You could run a web server on it. A **CDN** is a network of servers that can deliver content closer to visitors. A browser might receive the photo from a nearby CDN server.

</details>

[Next · Hands-On →](../02-Hands-On/)
