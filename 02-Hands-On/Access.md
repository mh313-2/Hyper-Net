[Hands-On](./) · [Hosting choices](Hosting.md)

# SSH, root and panels

You rent a Linux VM. The provider gives you a dashboard, a server address and a username. Which one lets you do what?

```mermaid
flowchart TD
 A["My laptop"] --> B["Provider dashboard"]
 A --> C["SSH client"]
 A --> D["Application panel"]
 B --> E["VM power and recovery"]
 C --> F["Linux account"]
 D --> G["Managed application"]
 F -->|"If authorized"| H["Administrative tasks"]
```

**SSH** is a way to connect securely. **Root** is the Linux account with broad administrative privileges. **sudo** allows an authorized user to run a command with another account’s privileges. An ordinary SSH login can work even when administrative access is denied.

## Read an SSH session

The following is an example transcript. The hostname is fictional. If you already have a Linux server of your own, the three commands after login only display information.

```text
$ ssh learner@lab.example
learner@lab:~$ whoami
learner
learner@lab:~$ hostname
lab
learner@lab:~$ pwd
/home/learner
```

- [ ] Identify the account, computer and current directory.
- [ ] Decide whether this proves the account can use sudo.
- [ ] Decide whether this proves a website is running.

<details>
<summary>Check my interpretation</summary>

The user is learner, the machine reports lab, and the current directory is /home/learner. The transcript shows a shell session. It provides no evidence of sudo rights or a running website.

</details>

## Two identity checks

| Question | What to check |
| --- | --- |
| Am I connecting to the intended server? | Compare the SSH host key fingerprint with a trusted independent source such as the provider console. Investigate unexpected changes before accepting them. |
| Can this account log in? | With key authentication the server checks a signature against an authorized public key. Keep the private key on your device. |

[OpenSSH key guide](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)

## Which panel?

A provider dashboard may restart the whole VM. An application panel manages a particular service. The original label **X3-UI** may refer to [3x-ui](https://github.com/MHSanaei/3x-ui). Confirm the exact project before relying on instructions. A panel login and a Linux login can have completely different permissions.

**Quick check** · If a panel page fails but SSH works, the machine is reachable over SSH. Check the panel’s service and web path before deciding the entire VM is offline. Keep credentials, private keys and panel links out of public notes.

[Next · HTTPS and Cloudflare →](HTTPS.md)
