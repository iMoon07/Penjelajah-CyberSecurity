# OS Command Injection — PortSwigger Web Security Academy

[🇮🇩 Bahasa Indonesia](os-command-injection-id.md)

﷽

## What is OS command injection?

![OS command injection](images/overview/command-injection.png)



## Injecting OS commands

### Lab: OS command injection, simple case

## Useful commands

## Blind OS command injection vulnerabilities

### Detecting blind OS command injection using time delays

### Lab: Blind OS command injection with time delays

### Exploiting blind OS command injection by redirecting output

### Lab: Blind OS command injection with output redirection

### Exploiting blind OS command injection using out-of-band (OAST) techniques

### Lab: Blind OS command injection with out-of-band interaction

This lab contains a blind OS command injection vulnerability in the feedback function.

The application executes a shell command containing the user-supplied details. The command is executed asynchronously and has no effect on the application's response. It is not possible to redirect output into a location that you can access. However, you can trigger out-of-band interactions with an external domain.

To solve the lab, exploit the blind OS command injection vulnerability to issue a DNS lookup to Burp Collaborator.

> Note: To prevent the Academy platform being used to attack third parties, our firewall blocks interactions between the labs and arbitrary external systems. To solve the lab, you must use Burp Collaborator's default public server.

##### Tutorial

1. This lab requires **Burp Collaborator** (Burp Suite Professional).
2. **Not completed** — skipped because it needs Burp Collaborator's default public server.

##### Reference

<details>
<summary>4. Command Injection - Lab #4 Blind OS command injection with out-of-band interaction — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=GUT03VBj7Vc
Purpose: This lab contains a blind OS command injection vulnerability in the feedback function. To solve the lab, exploit the vulnerability to issue a DNS lookup to Burp Collaborator.
</details>

<details>
<summary>Blind OS command injection with out-of-band interaction — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=ocqIy3zsZgo
Purpose: Video solution of "Blind OS command injection with out-of-band interaction".
</details>

### Lab: Blind OS command injection with out-of-band data exfiltration

This lab contains a blind OS command injection vulnerability in the feedback function.

The application executes a shell command containing the user-supplied details. The command is executed asynchronously and has no effect on the application's response. It is not possible to redirect output into a location that you can access. However, you can trigger out-of-band interactions with an external domain.

To solve the lab, execute the `whoami` command and exfiltrate the output via a DNS query to Burp Collaborator. You will need to enter the name of the current user to complete the lab.

> Note: To prevent the Academy platform being used to attack third parties, our firewall blocks interactions between the labs and arbitrary external systems. To solve the lab, you must use Burp Collaborator's default public server.

##### Tutorial

1. This lab requires **Burp Collaborator** (Burp Suite Professional).
2. **Not completed** — skipped because it needs Burp Collaborator's default public server.

##### Reference

<details>
<summary>5. Command Injection - Lab #5 Blind OS command injection with out-of-band data exfiltration — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=oAYwt19DlGw
Purpose: This lab contains a blind OS command injection vulnerability. To solve the lab, execute `whoami` and exfiltrate the output via a DNS query to Burp Collaborator.
</details>

<details>
<summary>Blind OS command injection with out-of-band data exfiltration — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=SliqOK3RgEA
Purpose: Video solution of "Blind OS command injection with out-of-band data exfiltration".
</details>

## Ways of injecting OS commands

## How to prevent OS command injection attacks

## Well done! You've completed OS Command Injection.

**OS Command Injection**

This learning path covers OS command injection — from injecting shell metacharacters and useful commands to blind detection via time delays, output redirection, and out-of-band (OAST) techniques — plus how to prevent them.

[PortSwigger – OS Command Injection Learning Path](https://portswigger.net/web-security/os-command-injection)

**Status:** Completed ✓