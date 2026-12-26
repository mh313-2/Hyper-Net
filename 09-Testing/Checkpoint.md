[Testing](./) · [Study map](../)

# Five predictions before changing settings

Choose one conclusion for each situation. Open the answer and explain which observation would change your mind.

<details>
<summary>1 · A VPN reports 28 ms, but my workspace times out. Which number is wrong?</summary>

Both can be accurate. Identify the test endpoint, then record where the workspace request stops. [Compare a real task](Real-tests.md)

</details>

<details>
<summary>2 · Both runs have a median of 25 ms. One includes a 225 ms spike. Are they equally steady?</summary>

No. The median hides that spike. Try “One big spike” in the [offline lab](Compare.html). Both medians remain 25 ms. The first run’s jitter estimate is 100 ms because the changes are 0, 0, 200 and 200 ms. The second run’s estimate is zero.

</details>

<details>
<summary>3 · Ping gets no replies, but a fresh web request succeeds. Is the server down?</summary>

The web responder worked. A device may ignore ICMP echo requests while accepting HTTPS. Check whether the two tests even reached the same address. [Review performance](Performance.md)

</details>

<details>
<summary>4 · A DNS map shows three addresses. Did my exit IP rotate three times?</summary>

Those are possible destinations. They do not measure your public source IP. Compare the same record type and observer before drawing conclusions. [Review DNS](DNS.md)

</details>

<details>
<summary>5 · Browser privacy scores improved but a service still returns 403. What changed?</summary>

Only the checker’s verdict is established to have improved. The service’s own request was refused. Review its message and account permissions before attributing the refusal to network reputation. [Compare tools](Tools.md)

</details>

**A useful final note** · “On ___, I tested ___ times against ___. The task completed ___ times. I changed ___. The result supports ___. I still cannot tell ___.”

[Next · Residential IP and reputation](../06-IP-Intelligence/)
