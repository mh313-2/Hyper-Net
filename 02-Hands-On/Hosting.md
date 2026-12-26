[Hands-On](./) · [Original VPS comparison](../Archive/Hands-on/VPN_VPS_Comparison_Guide.pdf)

# What do I actually get from a host?

A **virtual machine (VM)** behaves like a computer you administer. A **managed platform** runs an app while the provider controls more of the operating environment. A **hosted script** runs a function inside a provider’s runtime.

| Goal | Start by comparing | What matters |
| --- | --- | --- |
| Practice Linux administration | VPS or cloud VM | OS access, persistent storage, recovery console |
| Put a small web app online | Managed app platform | Start command, supported traffic, sleep policy |
| Automate a spreadsheet | Google Apps Script | Permissions, execution limits and triggers |

## Original server shortlist

Use the official links to check terms for your own location and account. This is a comparison worksheet. Prices, eligibility and availability can change.

| Provider | What to look for | Question before signing up |
| --- | --- | --- |
| [Azure for Students](https://azure.microsoft.com/en-us/free/students/) | Student offer | Does my institution qualify, and when do credits expire? |
| [AWS](https://aws.amazon.com/free/) | Free plan or credits and EC2 | What happens when the plan ends? |
| [DigitalOcean](https://docs.digitalocean.com/products/droplets/) | Droplet VM | Is any credit promotional, and what is the regular cost? |
| [Google Cloud](https://cloud.google.com/free/docs/free-cloud-features) | Trial and Free Tier | Which VM sizes, regions and usage limits qualify? |
| [Oracle](https://www.oracle.com/cloud/free/) | Trial and Always Free resources | Is an eligible shape available in the chosen region? |
| [Railway](https://docs.railway.com/reference/pricing/plans) | Managed app deployment | Will the service sleep or exhaust the allowance? |
| [intabox.sh note](../Archive/Hands-on/Free-server-link.txt) | Original video lead | Provider identity, access level and terms remain unverified. |

**Paper exercise** · A hypothetical VM costs $6 per month, its address $2 and storage $1. You have $12 credit valid for one month. Assume all three charges qualify and unused credit expires.

<details>
<summary>What do I pay in month two if everything keeps running?</summary>

$9 before taxes and extra usage. The first month used $9 of credit. The remaining $3 expired. Check whether separate storage, addresses or backups remain billable after stopping a VM.

</details>

## Where Google Scripts fits

In [Google Apps Script](https://developers.google.com/apps-script/overview), a small function can work with data without administering a server. Predict the result before opening the answer. No account needed to read this example.

```javascript
function checkName() {
  const address = "https://notes.garden.example/news"
  console.log(address.split("/")[2])
}
```

<details>
<summary>What appears in the execution log? Did DNS run?</summary>

The function prints <code>notes.garden.example</code>. It only splits one known string. It sends no network request. This shortcut assumes the exact example format. [Execution log guide](https://developers.google.com/apps-script/guides/logging)

</details>

[Next · Access and administration →](Access.md)
