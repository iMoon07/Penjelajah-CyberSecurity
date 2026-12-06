# OS Command Injection — PortSwigger Web Security Academy

[🇮🇩 Bahasa Indonesia](os-command-injection-id.md)

﷽

## What is OS command injection?

![OS command injection](images/overview/command-injection.png)

OS command injection is also known as shell injection. It allows an attacker to execute operating system (OS) commands on the server that is running an application, and typically fully compromise the application and its data. Often, an attacker can leverage an OS command injection vulnerability to compromise other parts of the hosting infrastructure, and exploit trust relationships to pivot the attack to other systems within the organization.

## Injecting OS commands

In this example, a shopping application lets the user view whether an item is in stock in a particular store. This information is accessed via a URL:

```
https://insecure-website.com/stockStatus?productID=381&storeID=29
```
To provide the stock information, the application must query various legacy systems. For historical reasons, the functionality is implemented by calling out to a shell command with the product and store IDs as arguments:

```
stockreport.pl 381 29
```
This command outputs the stock status for the specified item, which is returned to the user. The application implements no defenses against OS command injection, so an attacker can submit the following input to execute an arbitrary command:

```
& echo aiwefwlguh &
```
If this input is submitted in the `productID` parameter, the command executed by the application is:

```
stockreport.pl & echo aiwefwlguh & 29
```
The `echo` command causes the supplied string to be echoed in the output. This is a useful way to test for some types of OS command injection. The `&` character is a shell command separator. In this example, it causes three separate commands to execute, one after another.

The output returned to the user is:

```
Error - productID was not provided
aiwefwlguh
29: command not found
```
The three lines of output demonstrate that:

- The original `stockreport.pl` command was executed without its expected arguments, and so returned an error message.
- The injected `echo` command was executed, and the supplied string was echoed in the output.
- The original argument `29` was executed as a command, which caused an error.

Placing the additional command separator `&` after the injected command is useful because it separates the injected command from whatever follows the injection point. This reduces the chance that what follows will prevent the injected command from executing.

### Lab: OS command injection, simple case

This lab contains a blind OS command injection vulnerability in the feedback function.

The application executes a shell command containing the user-supplied details. The output from the command is not returned in the response. However, you can use output redirection to capture the output from the command. There is a writable folder at 

```
/var/www/images/
```

<details>
<summary>Lab details, screenshots & walkthrough 0.1</summary>

The application serves the images for the product catalog from this location. You can redirect the output from the injected command to a file in this folder, and then use the image loading URL to retrieve the contents of the file.

To solve the lab, execute the `whoami` command and retrieve the output.

**Screenshots:**

##### Tutorial


##### Reference

</details>

## Useful commands

## Blind OS command injection vulnerabilities

### Detecting blind OS command injection using time delays

### Lab: Blind OS command injection with time delays

<details>
<summary>Lab details, screenshots & walkthrough 0.2</summary>


**Screenshots:**

##### Tutorial

##### Reference

</details>

### Exploiting blind OS command injection by redirecting output

### Lab: Blind OS command injection with output redirection

<details>
<summary>Lab details, screenshots & walkthrough 0.3</summary>


**Screenshots:**

##### Tutorial

##### Reference

</details>

### Exploiting blind OS command injection using out-of-band (OAST) techniques

### Lab: Blind OS command injection with out-of-band interaction

<details>
<summary>Lab details, screenshots & walkthrough 0.4</summary>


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

</details>

### Lab: Blind OS command injection with out-of-band data exfiltration

<details>
<summary>Lab details, screenshots & walkthrough 0.5</summary>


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

</details>

## Ways of injecting OS commands

## How to prevent OS command injection attacks

## Well done! You've completed OS Command Injection.

**OS Command Injection**

This learning path covers OS command injection — from injecting shell metacharacters and useful commands to blind detection via time delays, output redirection, and out-of-band (OAST) techniques — plus how to prevent them.

[PortSwigger – OS Command Injection Learning Path](https://portswigger.net/web-security/os-command-injection)

**Status:** Completed ✓