[Study map](../) · [Original headings](../Topics.md)

# 10 · VPN & networking ecosystem

**Start with the problem, then choose a tool.** Keep the VPN you need connected during diagnosis.

| Priority | Start here | Question |
| --- | --- | --- |
| ⭐⭐⭐⭐⭐ | [Diagnostic tools](Diagnostics.md) | Which part of this visit failed? |
| ⭐⭐⭐⭐⭐ | [Shecan, Smart DNS and WhiteDNS](DNS-tools.md) | Does the tool change an answer or carry traffic? |
| ⭐⭐⭐⭐⭐ | [Free residential IP](Residential.md) | [No device abroad?](No-remote-device.md) [Will it be fast enough?](Residential-test.md) |
| ⭐ | [Cloudflare WARP](https://developers.cloudflare.com/warp-client/known-issues-and-faq/) | WARP uses Cloudflare egress for tunneled traffic. It does not supply a home broadband address. |

## VPN clients

A client is the app. A profile supplies connection details. The server and its onward route determine what the destination sees. Two clients using the same exit can show the same public address. [Read a profile](../05-Hyper-VPN/Profiles.md) before comparing apps.

Keep **PattNG, MLM VPN and Blackdey** as case studies until the exact projects and versions are identified. A menu label alone cannot establish the engine or network operator.

**Mesh VPNs** matter here only for [using your own remote device as an exit](Residential.md). Skip this if you have no such device.

[Record one real task](../09-Testing/Dashboard.md)
