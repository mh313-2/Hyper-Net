[Study map](../) / [Foundation](./)

# How does data travel?

A photo usually travels in many small pieces. A **packet** is a unit of data with delivery information, including the source and destination IP addresses.

Imagine a browser connecting to a web server over TCP.

| Destination | Question it answers |
| --- | --- |
| IP address · `203.0.113.20` | Which network destination? |
| Port · `443` | Which service at that destination? |

A **port** is a number. HTTPS normally uses port 443. The browser also uses a temporary port on your device so replies can reach the right connection.

| Transport | What it provides | Familiar use |
| --- | --- | --- |
| TCP | Delivers an ordered stream and retries missing data, or reports failure. | HTTP/1.1 and HTTP/2 |
| UDP | Sends individual messages without built-in retries or ordering. | Many DNS lookups and live calls |

Software can add reliability over UDP. Modern web browsing can use either transport.

<details>
<summary>Can two services share an IP address?</summary>

Yes. A server can handle HTTP on TCP port 80 and HTTPS on TCP port 443. Multiple websites can even share port 443 because the browser also supplies a website name.

</details>

[Next · The web →](04-The-web.md)

[Worked example · Two devices, one public IP](Two-devices.md)
