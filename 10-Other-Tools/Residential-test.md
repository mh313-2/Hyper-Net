[Free residential IP](Residential.md) · [Testing](../09-Testing/)

# Will a home connection be fast enough?

## Check the remote upload first

Imagine downloading a file through a home device elsewhere. That device receives the file and then uploads it to you through the tunnel.

| Part of the trip | Example capacity |
| --- | --- |
| Website → remote home | 300 Mbps download |
| Remote home → you | 12 Mbps upload |
| Your local connection | 80 Mbps download |

**Best-case ceiling here is 12 Mbps.** A 100 MB file contains about 800 megabits. At 12 Mbps it takes at least 67 seconds before overhead. If other traffic leaves only 4 Mbps available, the same file takes at least 200 seconds.

Distance, Wi-Fi, device performance and relay congestion can lower throughput further. [Tailscale’s connection guide](https://tailscale.com/docs/reference/connection-types) explains why a direct device connection generally has less delay than a relay. A transport relay and the public exit are separate roles.

## A short test with the required VPN active

Use only a connection you already trust and are authorized to use. If you have no alternative, measure the current setup alone. No direct home-IP baseline is required.

1. **Choose the task.** Examples include opening an existing Oracle project or completing a five-minute call. Set a practical target first, such as loading the project in 15 seconds.
2. **Measure the path.** On unmetered data, use [Cloudflare Speed Test](https://speed.cloudflare.com/) once when quiet and again at a busy time. Note download, upload, delay and jitter. A speed test can use substantial data.
3. **Check real use.** Over five ordinary visits record task completion, verification and timeouts in the [offline dashboard](../09-Testing/Dashboard.md). Save separate logs per connection. Do not use an unknown relay to test account access.
4. **Decide.** Prioritize completed tasks. For calls, check pauses and audio quality. For large transfers, compare sustained speed. Keep timeouts in the count.

| Fictional result | Path A | Path B |
| --- | --- | --- |
| Download | 65 Mbps | 12 Mbps |
| Task completed within 15 s | 3/5 | 5/5 |
| Verification appeared | 2/5 | 1/5 |

<details>
<summary>Which path would you keep?</summary>

For this project-list task, B met the goal more often. For file downloads, A deserves a separate transfer test. Five visits are preliminary. The table cannot establish whether IP reputation caused any failure.

</details>

[Compare jitter offline](../09-Testing/Performance.md) · [Diagnose a specific refusal](../04-Destination-Access/)
