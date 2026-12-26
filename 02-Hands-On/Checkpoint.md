[Hands-On](./) · [Study map](../)

# Diagnose one broken visit

Imagine the garden site has moved to a new server. Open each clue and choose your next check before reading the answer.

**1 · The main name resolves to the new address. The notes subdomain still points elsewhere.**

<details>
<summary>Should I change both records?</summary>

Read the [zone](Domains.md) first. The notes subdomain has an independent A record and was meant to stay where it was. Check the intended destination before editing anything.

</details>

**2 · The browser shows a certificate warning for www. The main name works.**

<details>
<summary>Which two strings should I compare?</summary>

Compare the requested hostname with the certificate’s covered names. Then check dates and chain trust. A DNS alias does not automatically add a name to a certificate. [Review HTTPS](HTTPS.md)

</details>

**3 · The home page loads. A fresh request for /news returns 404.**

<details>
<summary>Would restarting the entire VM be my first move?</summary>

Check the requested path and which server returned that response. An edge or application can issue a 404. Compare with the [local server log](Local-site.md).

</details>

**4 · SSH accepts the login but a command reports permission denied.**

<details>
<summary>Did SSH fail?</summary>

The login succeeded. Check the account and the permissions needed for that operation. [Review the transcript](Access.md)

</details>

**5 · A managed platform runs the app, but the assignment requires administering a Linux VM.**

<details>
<summary>What would I verify before signing up?</summary>

Verify that the offer provides a VM with the permitted administrative access and persistent resources required. A working app URL cannot establish that. [Compare hosting](Hosting.md)

</details>

## Keep one useful observation

| What I changed | What happened | What I can conclude | Still unknown |
| --- | --- | --- | --- |
| Changed / to /missing | HTTP 404 | An HTTP responder answered | Whether a public site would behave the same way |

Write your own row privately. Omit credentials, account identifiers and private URLs.

[Next · Hyper-VPN](../05-Hyper-VPN/) · [Real-world testing](../09-Testing/Real-tests.md)
