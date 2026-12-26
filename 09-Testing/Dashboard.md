[Testing](./) · [Website access](../04-Destination-Access/)

# Private visit log

[Open Dashboard.html on GitHub](Dashboard.html), download the raw file and open the saved HTML in a browser. The page works offline. It sends no requests to the services and never asks for credentials.

1. Choose one [repeatable task per service](Service-cases.md). Keep the VPN connected as usual.
2. Log one visit, including failures. If you could not tell whether the tunnel stayed connected, choose **Unknown**.
3. Compare completion across all visits with completion while the tunnel stayed up. A completed challenge still counts as a successful visit if the task finished.
4. Use **Save log** before closing. Reopen the HTML and select **Load log** to restore the JSON file. Loading replaces the current session after confirmation. Keep that file private. It contains service names, timestamps and outcomes.

## Practice without saving anything

Use **Try example** in an empty dashboard. The five fictional visits should give 3/5 overall, 3/4 with a stable tunnel and 2/4 stable visits with verification. Clear the example before recording your own data.

The verification chart uses visits with stable tunnels and known verification status. Unknown observations stay in the log. A dash indicates no eligible visits. The bars describe the entered observations only. They cannot identify the cause of a failure.

[Practice with unknown verification status](../06-IP-Intelligence/Case-lab.md) · Three fictional visits with a worked calculation.

[Four-service dashboard exercise](../04-Destination-Access/Cases.md) · Compare a completed verification, an authorization denial, a sign-in problem and a rate limit.

[Practice logging an unknown tunnel state](../08-Privacy-and-Leaks/Checkpoint.md)

[Choose a fair benchmark](../04-Destination-Access/What-to-test.md). GitHub is available as a separate baseline. Keep restricted services and fictional exercises out of your live comparisons.
