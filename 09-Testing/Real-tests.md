[Testing](./) · [Original test tools](Tools.md)

# Real Test ⭐ · Did my task finish?

[Start with the VPN-on scorecard](Service-cases.md) for Amazon, Oracle and OpenRouter. Keep the tunnel active during comparisons when direct access is restricted.

Pick one routine, permitted action. Define success before starting. For example, “the project list shows my existing project within 15 seconds.” Choose a time limit that matters to you and keep it fixed for the comparison.

```mermaid
flowchart TD
 A["App reports connected"] --> B{"Known test target?"}
 B -->|Yes| C["Record target and result"]
 B -->|No| D["Only the app status is known"]
 C --> E["Open the real service"]
 D --> E
 E --> F{"Does the chosen task finish?"}
 F -->|Yes| G["Record time and repeat"]
 F -->|No| H["Record last successful step and error"]
```

## Auto connection test

An app might check one server, a small web page or a tunnel handshake. Look for the target and the meaning of success in the app’s own explanation. If unavailable, record “unknown.” A cached homepage can load while the next request fails.

## Choose a task from the original list

Use an account you already have. The examples below are proposed checks, not claims that a service is available in a particular region. Skip unavailable services. No resource creation, paid requests or uploads are needed.

| Service | Read-only action | Evidence of success |
| --- | --- | --- |
| Azure | Open an existing resource group | Expected resource list appears |
| GitHub | Open Hyper-Net and a recent commit | README and commit details load |
| GCP | Open the project picker | Expected project is listed |
| AWS | Open the EC2 instances view | Correct account and region load |
| OpenRouter | Open the public model catalog | A search returns the expected model |
| Roboflow | Open an existing workspace | Project names appear |
| Antigravity | Open an existing project and a view that needs a live connection | Record the exact online view and its response |

**No account?** Use [example.com](https://example.com/) as a low-cost page check. Its success only covers that visit. For an offline exercise, use the practice log below.

**From Iran** · Keep Oracle Cloud as a paper case. [Check the provider rules and baseline](../04-Destination-Access/What-to-test.md) before measuring real visits.

## Compare A → B → A

Keep the same device, app, account, task and approximate time window. Pick one change such as Wi-Fi versus mobile data with the VPN setting fixed. Changing networks can also change the route and resolver, so the comparison cannot isolate those effects by itself.

| Trial | Condition | Homepage | Task | Time or error |
| --- | --- | --- | --- | --- |
| 1 | A · Wi-Fi | Loaded | Failed | Timeout at 15 s |
| 2 | B · Mobile | Loaded | Completed | 4 s |
| 3 | A · Wi-Fi | Loaded | Failed | Timeout at 15 s |

<details>
<summary>What result should go in my notebook?</summary>

“The homepage loaded in all three trials. The task failed in both Wi-Fi trials and finished once on mobile. Repeat at another time and inspect the failing request.” The data do not identify the ISP, DNS or a website policy as the cause.

</details>

## Check stability

Repeat a few ordinary visits at different times. Count successes out of all attempts. If four tasks finish in 2, 3, 3 and 4 seconds and a fifth times out, report **4/5 completed, median 3 seconds among successes, one timeout**. Reporting only the 3 seconds hides a failure.

**Original OpenRouter question** · Record the difference between a CDN destination, an exit observed by a separate checker and what the service itself reports. Several destinations can serve one source address. [Review the location case](../04-Destination-Access/Checkpoint.md#e-location)

[Next · Compare speed and stability](Performance.md)
