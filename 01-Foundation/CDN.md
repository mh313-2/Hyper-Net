[Foundation](./) · [Proxy roles](Proxies.md)

# 6 · Did the request reach the origin?

A shop displays the same product photo to everyone. The **origin** stores it. A **CDN** can store copies at multiple locations. An **edge** handles an incoming visit. An optional **origin shield** is a shared cache that multiple edges can ask before contacting the origin.

```mermaid
flowchart TD
 A["Request for photo.jpg"] --> E{"Fresh copy at edge?"}
 E -->|Yes| H["Return edge copy"]
 E -->|No| S{"Fresh copy at shield?"}
 S -->|Yes| R["Send copy to edge"]
 S -->|No| O["Fetch from origin"]
 O --> R
 R --> B["Edge answers browser"]
```

Assume the photo is cacheable, all copies stay fresh, each visit reaches the CDN and the requests happen one after another.

| Visit | Starting state | Who supplies the photo? |
| --- | --- | --- |
| 1 | Edge A and shield empty | Origin |
| 2 | Edge A has a copy | Edge A |
| 3 | Edge B empty, same shield has a copy | Shield |

<details>
<summary>How many requests reached the origin? What if there were no shield?</summary>

One with the shared shield. Without it, each edge would need its own first fetch, so two. A private account page marked uncacheable could reach the origin on every visit.

</details>

## Three different questions

- **Where does the browser connect?** A proxied DNS answer may point to a CDN address.
- **Who has a copy?** Cache rules determine whether a request continues upstream.
- **Who can reach the origin directly?** That depends on origin access controls. A DNS answer alone cannot establish this.

**Small experiment** · In a desktop browser’s Network panel, reload a page and select an image. Look for a response header named `Age` or a provider-specific cache status. A browser’s own memory cache can also satisfy the request. Missing headers leave the CDN path uncertain.

[Next · IP reputation](../06-IP-Intelligence/) · [Compare architectures](05-Architectures.md)
