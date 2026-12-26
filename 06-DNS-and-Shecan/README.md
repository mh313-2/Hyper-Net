[Study map](../) · [Original headings](../Topics.md)

# 06 · DNS & Shecan ⭐

**What changes if I switch DNS?** Start with the [DNS lookup](../01-Foundation/02-DNS.md). Then separate the lookup from the connection that follows.

```mermaid
sequenceDiagram
 participant B as Browser
 participant R as Resolver
 participant S as Returned endpoint
 B->>R: Which IP goes with this name?
 R-->>B: One or more addresses
 B->>S: Connect using an answer
 S-->>B: Respond to the web request
```

| Choice | What changes? |
| --- | --- |
| Different resolver | Who answers. The answer can also change. |
| DoH or DoT | DNS travels over HTTPS or TLS to a resolver. That resolver still sees the query. |
| DNS over VPN | The route to the resolver goes through the tunnel. It can also use DoH or DoT. |
| Browser-specific DNS | The browser may choose a resolver independently of the operating system. |

[Shecan](https://shecan.ir/) lists selected services it supports. Treat coverage as a service claim. A changed DNS answer alone cannot tell you how its internal network works or whether unrelated traffic changed routes.

## One comparison

- [ ] Pick one listed service and one unrelated site as a control.
- [ ] Record the current DNS setting, lookup results and whether each page loads.
- [ ] If already using Shecan, compare with your usual resolver on the same network. Keep the VPN state fixed. Restore the original setting afterward.
- [ ] Record browser DNS settings and possible cached answers.

<details>
<summary>Both sites opened and the addresses changed. Did my public IP change?</summary>

The lookup describes destinations. Check your public source address separately. CDNs can return different answers even when your public IP stays the same.

</details>

[Run the first experiment](../02-Hands-On/) · [Review leaks](../03-Hyper-VPN/Privacy.md)
