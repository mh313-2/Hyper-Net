[DNS & Shecan](./) · [Comparison](../10-Other-Tools/DNS-tools.md)

# WhiteDNS Android · Follow the traffic

**What the source confirms** · The app has two ways to receive traffic. Both use a local SOCKS interface. SOCKS lets an app ask a proxy to carry a connection.

```mermaid
flowchart TD
 A["Proxy mode · configured app"] --> S["Local SOCKS listener"]
 B["VPN mode · included Android apps"] --> T["Virtual network interface"]
 T --> U["tun2proxy"]
 U --> S
 S --> E["Selected engine"]
 E --> R["Compatible remote service"]
```

| Component | Evidence from the Android source |
| --- | --- |
| Proxy mode | [Proxy service](https://github.com/WhiteDNS/WhiteDNS-Android/blob/406d661578b07d0ff771a2f65600965187cf66c0/app/src/main/java/shop/whitedns/client/proxy/WhiteDnsProxyService.kt#L149-L175) starts a SOCKS listener. Apps must actually use it. |
| VPN mode | [VPN service](https://github.com/WhiteDNS/WhiteDNS-Android/blob/406d661578b07d0ff771a2f65600965187cf66c0/app/src/main/java/shop/whitedns/client/vpn/WhiteDnsVpnService.kt#L380-L424) establishes a virtual interface, requests IPv4 and IPv6 routes and passes traffic to the local proxy. [App rules](https://github.com/WhiteDNS/WhiteDNS-Android/blob/406d661578b07d0ff771a2f65600965187cf66c0/app/src/main/java/shop/whitedns/client/vpn/WhiteDnsVpnService.kt#L535-L565) affect coverage. |
| Engine selection | [Process manager](https://github.com/WhiteDNS/WhiteDNS-Android/blob/406d661578b07d0ff771a2f65600965187cf66c0/app/src/main/java/shop/whitedns/client/storm/StormDnsProcessManager.kt#L36-L102) reads the profile, prepares the engine and starts its process. The [project overview](https://github.com/WhiteDNS/WhiteDNS-Android) lists StormDNS, CottenDNS and Soar. |

**In DNS tunnel mode**, the client encodes data into DNS exchanges. A compatible remote endpoint reconstructs the data and handles onward traffic. DNS message size, overhead and resolver behavior can limit throughput. The selected engine determines the actual transport. The app name alone cannot identify it.

**What this does not prove** · The source describes a code path. It cannot confirm the installed build, which engine ran on a phone, whether IPv6 worked, or what exit address a website observed.

**Android caveat** · Android permits one active VPN connection per user or profile. Starting a different VPN service can deactivate the existing interface. Keep your required VPN active. If WhiteDNS is not already running, use the [paper comparison](Compare.md) instead of switching.

[Android VPN reference](https://developer.android.com/reference/android/net/VpnService) · [How app routing works](../08-Privacy-and-Leaks/Android.md)
