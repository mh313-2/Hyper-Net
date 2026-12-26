[Testing](./) · [Offline calculator](Compare.html)

# Fast or steady?

Imagine ten replies from the same target on two connections. Times are in milliseconds. An **x** marks an attempt with no reply before the deadline.

| Run | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 20 | 21 | 19 | x | 20 | **140** | 21 | 20 | 19 | 20 |
| B | 36 | 35 | 36 | 37 | 36 | 35 | 36 | 37 | 36 | 36 |

**Predict** · Which would you try first for a live conversation? Which would download a large file faster?

<details>
<summary>Compare your reasoning</summary>

| Metric | A | B |
| --- | --- | --- |
| Median successful round trip | 20 ms | 36 ms |
| Longest reply | 140 ms | 37 ms |
| Mean change between adjacent replies | 35 ms | 0.89 ms |
| Unanswered attempts | 1 of 10 | 0 of 10 |

I would try B first for the call. A has lower typical delay but a large spike and a missing reply. Neither list measures download speed. Ten attempts are a clue, so repeat the test and try the call itself.

</details>

## What the numbers mean

- **Latency** is delay. Ping measures a round trip, including the return journey. Dividing by two assumes equal delay in both directions.
- **Jitter** describes delay variation. This lab averages absolute changes between neighboring successful attempts. Skip any pair touching a timeout. For 20, 30, x, 90, 94, the two changes are 10 and 4, averaging 7 ms.
- **Packet loss** means traffic failed to arrive. Missing ping replies may also reflect rate limits, a timeout or a device that ignores these messages. The lab reports unanswered attempts.
- **Throughput** is delivered data per second. At 40 megabits per second, 100 megabytes takes about 20 seconds under ideal conditions. There are eight bits in a byte.

## Try your own sample

On Windows, open Command Prompt. On macOS or Linux replace `-n` with `-c`. Use the same permitted target for both runs. The example uses a public DNS service as an IP destination. This command sends ICMP echo requests, not DNS questions.

```text
ping -n 10 1.1.1.1
```

1. Record the times in order. Keep a timeout as `x`. If a time is shown as less than 1 ms, keep that bound in your notes. The calculator accepts exact numbers only.
2. Repeat on the same device after changing one condition. Record whether the VPN covers that traffic. A browser proxy may leave ping unchanged.
3. In [Compare.html](Compare.html), replace the examples with the two lists. Repeat with the original condition to see whether the difference persists.

**Phone option** · Use the samples, or run a browser speed test twice and compare its reported metrics separately. A browser’s timing method may differ from command-line ping. Speed tests can use substantial mobile data.

## When the line gets busy

Suppose delay is 25 ms while idle and 250 ms during an upload. The extra 225 ms is consistent with packets waiting in a queue. Pause the upload and repeat. If the delay drops again, test the call with and without the competing upload.

[Windows ping reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping) · [Browser measurement example](https://speed.cloudflare.com/about/) · [Next · DNS disagreements](DNS.md)

[Worked example · Why a 300 Mbps home connection might deliver 12 Mbps remotely](../10-Other-Tools/Residential-test.md)
