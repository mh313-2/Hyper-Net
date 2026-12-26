[Privacy](./) · [Tunnel diagrams](../05-Hyper-VPN/Routes.md)

# Why might two apps behave differently?

Suppose the browser and a messaging app use the same Wi-Fi. A browser-only proxy can cover the first while the second uses the system route. An Android VPN can also include or exclude particular apps.

## Read the policy before testing

| Control | Question it answers |
| --- | --- |
| Browser proxy | Which requests does this browser send to the proxy? |
| Per-app or split tunneling | Which apps or destinations belong inside the VPN? |
| Always-on VPN | Should Android keep the VPN service running and restart it when necessary? |
| Block connections without VPN | Should Android stop traffic that cannot use the VPN, subject to the device’s policy? |
| Battery management | Could background network activity be delayed while the device is idle? |

**On Android** · Search Settings for VPN. Open the active VPN’s settings and review any always-on and blocking controls. In the VPN app, inspect its inclusion or exclusion list. Record what is enabled without toggling it. Availability and labels vary by device, profile and VPN app.

If blocking is enabled, an excluded app may lose connectivity instead of connecting directly. A work profile can have its own VPN policy. Check which profile contains the app.

## The interruption gap

| Time | Fictional log | What we know |
| --- | --- | --- |
| 14:00 | Browser request uses expected exit | That request followed the expected route. |
| 14:05 | Screen locked | The phone went idle. |
| 14:12 | VPN reconnecting | The client reported a transition. |
| 14:13 | VPN connected | The client reported recovery. |
| 14:14 | New request uses expected exit | The later request followed the expected route. |

<details>
<summary>Was traffic exposed at 14:12?</summary>

Unknown. Traffic may have stopped, waited or taken another path. A successful reconnection only describes the later state. An interruption block, sometimes called a kill switch, is intended to prevent direct traffic during a gap. The two successful checks do not verify that behavior.

</details>

<details>
<summary>Does this prove battery saver caused the interruption?</summary>

No. Android idle behavior can defer background work. A network transition or temporary service interruption can also coincide with a locked screen. Review the timestamps of ordinary reconnects before changing any setting.

</details>

**Keep separate notes** · A browser request tells you about the browser. If a second app fails after sleep, note the app, profile, time and reconnect status. Keep raw logs private. Avoid deliberately dropping the tunnel to test this.

[Android VPN controls](https://developer.android.com/develop/connectivity/vpn) · [Android idle behavior](https://developer.android.com/training/monitoring-device-state/doze-standby) · [Checkpoint](Checkpoint.md)
