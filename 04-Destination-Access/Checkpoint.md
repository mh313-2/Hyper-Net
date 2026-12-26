[Hyper-VPN](../05-Hyper-VPN/) · [Study map](../)

# My VPN says connected, but a site won’t open

Choose the closest symptom. Open only that case, predict one useful check, then compare your reasoning.

| What happened? | Case |
| --- | --- |
| The website name cannot be found | [A · DNS](#a-dns) |
| An address appeared but the request timed out | [B · Timeout](#b-timeout) |
| The website answered with 403 | [C · Refusal](#c-refusal) |
| The browser and another app disagree | [D · Coverage](#d-coverage) |
| The reported country keeps changing | [E · Location](#e-location) |

## A DNS

The browser failed, but a command-line lookup returned an address. Does that rule out DNS?

<details>
<summary>Compare the two lookups</summary>

The browser can use a different resolver or cache. Check the exact hostname and browser DNS setting. A command-line result describes one lookup. [Review DNS](../01-Foundation/DNS-lookup.md)

</details>

## B Timeout

The VPN app’s automatic test passed. The website still times out. Which destination did the test contact?

<details>
<summary>Check the test’s scope</summary>

Find the documented test target. The VPN endpoint, an app health-check address and the actual website can all differ. If the target is unknown, record only that the app reported success. Compare the same website twice and record where the request stopped. [Follow the stages](../03-Egress-Filtering/Evidence.md)

</details>

## C Refusal

A fresh HTTPS request returns 403. A friend can open the page. Can you identify the blocking rule?

<details>
<summary>Identify what answered</summary>

An HTTP responder answered your request. Check whether the message comes from a CDN or application and whether your account has access. The status alone cannot establish a geographic restriction, IP reputation decision or payment rule. [Review filtering](../03-Egress-Filtering/)

</details>

## D Coverage

A browser reports a VPN exit. A game still uses the home connection. What is the first setting to inspect?

<details>
<summary>Read the route policy</summary>

Check whether the setup is a browser proxy, DNS-only mode, app-based split tunnel or full VPN. A browser result is only evidence for that browser. [Compare policies](../08-Privacy-and-Leaks/Leak-lab.md)

</details>

## E Location

The original OpenRouter note describes several countries under an “all country” setting. Does a list of CDN addresses prove requests came from different countries?

<details>
<summary>Separate source from destination</summary>

No. First label each address as a DNS answer, a connected server, a public exit observed by a test site, or a location estimate. Different destination edges can serve one stable exit. Even a changing exit observed elsewhere cannot establish what OpenRouter saw on a particular request. Leave the service’s internal reasoning unknown.

</details>

**Finish in one sentence** · “I observed ___ on this app. That supports ___. I still need ___ to distinguish the remaining explanations.”

[Next · Test a real service](../09-Testing/Real-tests.md)

[Practice with Amazon, AWS, Oracle and OpenRouter](Cases.md) · [Read one failed request](Request-trace.md)
