# Path Traversal — PortSwigger Web Security Academy

[🇮🇩 Read in Bahasa Indonesia](path-traversal-id.md)

﷽

## What is path traversal?

![Path Traversal](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/overview/Path-Traversal.png)

Path traversal is also known as directory traversal. These vulnerabilities enable an attacker to read arbitrary files on the server that is running an application. 

This might includes:

- Application code and data.
- Credentials for back-end systems.
- Sensitive operating system files.

In some cases, an attacker might be able to write to arbitrary files on the server, allowing them to modify application data or behaviour, and ultimately take full control of the server.

## Reading arbitrary files via path traversal

Imagine a shopping application that displays images of items for sale. This might load an image using the following HTML:

```html
<img src="/loadImage?filename=218.png">
```
The `loadImage` URL takes a `filename` parameter and returns the contents of the specified file. The image files are stored on disk in the location `/var/www/images/`. To return an image, the application appends the requested filename to this base directory and uses a filesystem API to read the contents of the file. In other words, the application reads from following file path:

```
/var/www/images/218.png
```
This application implements no defenses against path traversal attacks. As a result, an attacker can request the following URL to retrieve the `/etc/passwd` file from the server's filesystem:

```
https://insecure-website.com/loadImage?filename=../../../etc/passwd
```
This causes the application to read from the following file path:

```
/var/www/images/../../../etc/passwd
```
The sequence `../` is valid within a file path, and means to step up one level in the directory structure. The three consecutive `../` sequences step up from `/var/www/images` to the filesystem root, and so the file that is actually read is:

```
/etc/passwd
```
On Unix-based operating systems, this is a standard file containing details of the users that are registered on the server, but an attacker could retrieve other arbitrary files using the same technique.

On Windows, bot `../` and `..\` are valid directory traversal sequences. The following is an example of an equivalent attack against a Windows-based server.

```
https://insecure-website.com/loadImage?filename=..\..\..\windows\win.ini
```

#### Lab: File path traversal, simple case

This lab contains a path traversal vulnerability in the display of product images.

<details>
<summary>Lab details, screenshots & walkthrough 0.1</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.1 — Open File path traversal simple case lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-open-lab-page.png)
![Lab 0.1 — Burp Proxy history shows parameter filename=10.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-burp-history-filename-10.jpg.png)
![Lab 0.1 — Repeater original image response filename=10.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-repeater-original-image-10.jpg.png)
![Lab 0.1 — Repeater filename=../../../etc/passwd leaks /etc/passwd content](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-repeater-traversal-etc-passwd-leaked.png)
![Lab 0.1 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=10.jpg`
3. Send to repeater
4. Try send change `filename=../../../etc/passwd` and get leak response
5. Success finish lab.

##### Reference

<details>
<summary>1. Directory Traversal - Lab #1 File path traversal, simple case — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=XhieEh9BlGc
Purpose: In this video, we cover Lab #1 in the Directory Traversal Vulnerabilities module of the Web Security Academy. This lab contains a file path traversal vulnerability in the display of product images. The application validates that the supplied filename ends with the expected file extension. To solve the lab, we retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>2. What is Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at some basic strategies to test for directory traversal issues. 

</details>

<details>
<summary>3. What is File Path Traversal? Stealing the contents of the /etc/passwd file... - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=Wt0gk05MBz0
Purpose: It's a type of web security vulnerability that allows arbitrary read access on directories that should not be available to an end user. In this lab we exploit vulnerable web images to steal the contents of the /etc/passwd file as proof of concept. 
</details>

<details>
<summary>4. File path traversal, simple case — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=3CyrBt0E8AA
Purpose: This video shows the lab solution of "File path traversal, simple case" from Web Security Academy (Portswigger)

</details>

</details>

## Common obstacles to exploiting path traversal vulnerabilities

Many applications that place user input into file paths implements defenses against path traversal attacks. These can often be bypassed.

If an application strips or blocks directory traversal sequences from the user-supplied filename, it might be possible to bypass the defense using a variety of techniques.

You might be able to use an absolute path from the filesystem root, such as `filename=/etc/passwd`, to directly reference a file without using any traversal sequences.

#### Lab: File path traversal, traversal sequences blocked with absolute path bypass

This lab contains a path traversal vulnerability in the display of product images. The application blocks traversal sequences but threats the supplied filename as being relative to a default working directory.

<details>
<summary>Lab details, screenshots & walkthrough 0.2</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.2 — Open File path traversal absolute path bypass lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-open-lab-page.png)
![Lab 0.2 — Burp Proxy history shows parameter filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-burp-history-filename-1.jpg.png)
![Lab 0.2 — Repeater original image response filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-original-image-1.jpg.png)
![Lab 0.2 — Repeater filename=../../../etc/passwd blocked 400 No such file](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-traversal-blocked-no-such-file.png)
![Lab 0.2 — Repeater filename=/etc/passwd absolute path bypass leaks /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-absolute-path-etc-passwd-leaked.png)
![Lab 0.2 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=1.jpg`
3. Send to repeater
4. Try send change `filename=../../../etc/passwd` and get blocked traversal
5. Try send change `filename=/etc/passwd` to get true path
6. Success finish lab.

##### Reference

<details>
<summary>5. Directory Traversal - Lab #2 File path traversal, traversal sequences blocked — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=Gt92eIZjkvw
Purpose: This lab contains a file path traversal vulnerability in the display of product images. The application blocks traversal sequences but treats the supplied filename as being relative to a default working directory. To solve the lab, we retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>6. What is Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at some basic strategies to test for directory traversal issues. 

</details>

<details>
<summary>7. How to Run a Directory Traversal Exploit When Traversal Sequences Are Blocked.....- Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=RtpIbtf7ReY
Purpose: In this video we consider how a run a directory traversal exploit even though traversal sequences are blocked by the server. 
</details>

<details>
<summary>8. File path traversal, traversal sequences blocked with absolute path bypass (Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=jGyse5X9ltA
Purpose: This video shows the lab solution of "File path traversal, traversal sequences blocked with absolute path bypass" from Web Security Academy (Portswigger)

</details>

</details>

### Common obstacles to exploiting path traversal vulnerabilities - Continued - 1

You might be able to use nested traversal sequences, such as `....//` or `...\/`. These revert to simple traversal sequences when the inner sequence is stripped.

#### Lab: File path traversal, traversal sequences stripped non-recursively

This lab contains a path traversal vulnerability in the display of product images. The application strips path traversal sequences from the user-supplied filename before using it.

<details>
<summary>Lab details, screenshots & walkthrough 0.3</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.3 — Open File path traversal non-recursive stripping lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-open-lab-page.png)
![Lab 0.3 — Burp Proxy history shows parameter filename=18.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-burp-history-filename-18.jpg.png)
![Lab 0.3 — Repeater original image response filename=18.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-repeater-original-image-18.jpg.png)
![Lab 0.3 — Repeater nested traversal leaks /etc/passwd content](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-repeater-nested-traversal-etc-passwd-leaked.png)
![Lab 0.3 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=18.jpg`
3. Send to repeater
4. Try send change `filename=..//..//..//etc/passwd` and get leak response.
5. Success finish lab.

##### Reference

<details>
<summary>9. Directory Traversal - Lab #3 File path traversal, traversal sequences stripped — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=_6ADm32rENs
Purpose: This lab contains a file path traversal vulnerability in the display of product images. The application strips path traversal sequences from the user-supplied filename before using it. To solve the lab, we retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>10. What is Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at some basic strategies to test for directory traversal issues. 

</details>

<details>
<summary>11. Directory Traversal Exploting Non-Recursive Sanitization - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=n0M-nOEB6a8
Purpose: In this video we run a directory traversal attack by exploiting non recursive sanitation. What exactly is non-recursive sanitazation and why is it a potential security issue?, We make use of burp suite's web security lab - "File path traversal, traversal sequences stripped non-recursively". 
</details>

<details>
<summary>12. File path traversal, traversal sequences stripped non-recursively (Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=bydjunJhZaE
Purpose: This video shows the lab solution of "File path traversal, traversal sequences stripped non-recursively" from Web Security Academy (Portswigger)

</details>

</details>

### Common obstacles to exploiting path traversal vulnerabilities - Continued - 2

In some contexts, such as in a URL path or the `filename` parameter of a `multipart/form-data` request, web servers may strip any directory traversal sequences before passing your input to the application. You can sometimes bypass this kind of sanization by URL encoding, or event double URL encoding, the `../` characters. This results in `%2e%2e%2f` and `%252e%252e%252f` respectively. Various non-standard encodings, such as `../%c0%af` or `..%ef%bc%8f`, may also work.

For Burp Suite Professional users, Burp Intruder provides the predefined payload list *Fuzzing - path traversal*. This contains some encoded path traversal sequences that you can try.

#### Lab: File path traversal, traversal sequences stripped with superfluous URL-decode

This lab contains a path traversal vulnerability in the display of product images. The application blocks input containing path traversal sequences. It then performs a URL-decode of the input before using it.

<details>
<summary>Lab details, screenshots & walkthrough 0.4</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.4 — Open File path traversal superfluous URL-decode lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-open-lab-page.png)
![Lab 0.4 — Burp Proxy history shows parameter filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-history-filename-1.jpg.png)
![Lab 0.4 — Repeater original image response filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-original-image-1.jpg.png)
![Lab 0.4 — Burp Decoder URL-encode slash as %2f](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-decoder-slash-%2f.png)
![Lab 0.4 — Repeater single encoded ..%2f..%2f..%2fetc/passwd blocked 400 No such file](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-single-encoded-blocked-no-such-file.png)
![Lab 0.4 — Burp Decoder double URL-encode slash as %25%32%66](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-decoder-double-encoded-%25%32%66.png)
![Lab 0.4 — Repeater double encoded ..%25%32%66..%25%32%66..%25%32%66etc/passwd leaks /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-double-encoded-etc-passwd-leaked.png)
![Lab 0.4 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=1.jpg`
3. Send to repeater
4. Try send change `filename=../../../etc/passwd` and get response no such file
5. Try to encode `/` as URL `%2f` then encode `%2f` again as URL with result `%25%32%66`
6. Try send change `filename=..%25%32%66..%25%32%66..%25%32%66etc/passwd` and get leak response
7. Success finish lab.

##### Reference

<details>
<summary>13. Directory Traversal - Lab #4 Path traversal sequences stripped w/ URL-decode — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=IldKjJLnRdA
Purpose: This lab contains a file path traversal vulnerability in the display of product images. The application blocks input containing path traversal sequences. It then performs a URL-decode of the input before using it. To solve the lab, we retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>14. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at advanced strategies to test for directory traversal issues. 

</details>

<details>
<summary>15. Directory Traversal Using Double URL Encoding to Bypass Security Mechanisms for a Directory Traversal Attack - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=nclJPOL3PXc
Purpose: In this video we answer the question 'what is double encoding'. We then use double URL encoding to bypass the security mechanims on our vulnerable web app to execute a successful directory traversal attack. 
</details>

<details>
<summary>16. File path traversal, traversal sequences stripped with superfluous ...(Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=7slk8nYGtY0
Purpose: This video shows the lab solution of "File path traversal, traversal sequences stripped with superfluous" from Web Security Academy (Portswigger)

</details>

</details>

### Common obstacles to exploiting path traversal vulnerabilities - Continued - 3

An application may require the user-supplied filename to start with the expected base folder, such as `/var/www/images`. In this case, it might be possible to include the required base folder followed by suitable traversal sequences. For example: `filename=/var/www/images/../../../etc/passwd`.

#### Lab: File path traversal, validation of start of path

This lab contains a path traversal vulnerability in the display of product images. The application transmits the full file path via a request parameter, and validates that the supplied path starts with expected folder.

<details>
<summary>Lab details, screenshots & walkthrough 0.5</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.5 — Open File path traversal start of path validation lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-open-lab-page.png)
![Lab 0.5 — Burp Proxy history shows parameter filename=/var/www/images/1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-burp-history-filename-var-www-images-1.jpg.png)
![Lab 0.5 — Repeater original image response /var/www/images/1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-repeater-original-image-var-www-images-1.jpg.png)
![Lab 0.5 — Repeater /var/www/images/../../../etc/passwd leaks /etc/passwd content](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-repeater-var-www-images-traversal-etc-passwd-leaked.png)
![Lab 0.5 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=/var/www/images/1.jpg`
3. Send to repeater
4. Try send change `filename=/var/www/images/../../../etc/passwd`
5. Success finish lab.

##### Reference

<details>
<summary>17. Directory Traversal - Lab #5 File path traversal, validation of start of path — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=36gLJH6BdUk
Purpose: This lab contains a file path traversal vulnerability in the display of product images. The application transmits the full file path via a request parameter, and validates that the supplied path starts with the expected folder. To solve the lab, we retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>18. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at advanced strategies to test for directory traversal issues. 

</details>

<details>
<summary>19. Directory Traversal Attack With Root Path Validation Bypass - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=lB_GEPEb_iw
Purpose: In this session we run a directory traveral attack against a server that is performing some rudimentary file path validation by ensuring the root of the file patch matches certain criteria. We'll see how to bypass this protection mechanism and run a directory traversal attack which returns the contents of the etc/passwd file.
</details>

<details>
<summary>20. File path traversal, validation of start of path ...(Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=9ym9W88oS7w
Purpose: This video shows the lab solution of "File path traversal, validation of start of path" from Web Security Academy (Portswigger)

</details>

</details>

### Common obstacles to exploiting path traversal vulnerabilities - Continued - 4

An application may require the user-supplied filename to end with an expected file extension, such as `.png`. In this case, it might be possible to use a null byte to effectively terminate the file path before the required extension. For example:
`filename=../../../etc/passwd%00.png`

#### Lab: File path traversal, validation of file extension with null bytes bypass

This lab contains a path traversal vulnerability in the display of product images. The application validates that the supplied filename ends with the expected file extension.

<details>
<summary>Lab details, screenshots & walkthrough 0.6</summary>

To solve the lab, retrieve the contents of the `/etc/passwd` file.

**Screenshots:**

![Lab 0.6 — Open File path traversal null byte bypass lab page](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-open-lab-page.png)
![Lab 0.6 — Burp Proxy history shows parameter filename=2.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-burp-history-filename-2.jpg.png)
![Lab 0.6 — Repeater original image response filename=2.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-repeater-original-image-2.jpg.png)
![Lab 0.6 — Repeater filename=../../../etc/passwd%00.png leaks /etc/passwd content](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-repeater-null-byte-etc-passwd-leaked.png)
![Lab 0.6 — Congratulations lab solved](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-congratulations-solved.png)

##### Tutorial

1. Refresh web url
2. Collect and search parameter `filename=2.jpg`
3. Send to repeater
4. Try send change `filename=../../../etc/passwd%00.png`
5. Success finish lab.

##### Reference

<details>
<summary>21. Directory Traversal - Lab #6 Validation of file extension with null byte bypass — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=szfkxDCUgOw
Purpose: This lab contains a file path traversal vulnerability in the display of product images. The application validates that the supplied filename ends with the expected file extension. To solve the lab, retrieve the contents of the /etc/passwd file.

</details>

<details>
<summary>22. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Purpose: Learn about Directory Traversal vulnerabilities. In this video, we are going to look at advanced strategies to test for directory traversal issues. 

</details>

<details>
<summary>23. Directory Traversal Attack Using Null Byte Injection Security Bypass - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=HqsmzPMAPc8
Purpose: In this session we run a directory traversal attack on a server that is running basic file extension validation on provided filenames.
</details>

<details>
<summary>24. File path traversal, validation of file extension with null byte bypass(Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=vFkrWxsWnoY
Purpose: This video shows the lab solution of "File path traversal, validation of file extension with null byte bypass" from Web Security Academy (Portswigger)

</details>

</details>

## How to prevent a path traversal attack

The most effective way to prevent path traversal vulnerabilities is to avoid passing user-supplied input to filesystem APIs altogether. Many application functions that do this can be rewritten to deliver the same behaviour in a safer way.

If you can't avoid passing user-supplied input to filesystem APIs, we recommend using two layers of defense to prevent attacks:

- Validate the user input before processing it. Ideally, compare the user input with a whitelist of permitted values. If that isn't possible, verify that the input contains only permitted content, such as alphanumeric characters only.
- After validating the supplied input, append the input to the base directory and use a platform filesystem API to canocicalize the path. Verify that the canonicalized path starts with expected base directory.

Below is an example of some simple Java code to validate the canonical path of a file based on user input:

```java
File file = new File(BASE_DIRECTORY, userInput);
if (file.getCanonicalPath().startsWith(BASE_DIRECTORY)) {
    // process file
}
```

## Well done! You've completed Path Traversal.

**Path Traversal**

This learning path introduces Path Traversal vulnerabilities, also known as Directory Traversal. You have learned how to identify and exploit path traversal vulnerabilities to access files and directories outside the intended application directory, bypass security restrictions, and understand essential techniques for securing applications against path traversal attacks.

[PortSwigger – Path Traversal Learning Path](https://portswigger.net/web-security/file-path-traversal)

**Status:** Completed ✓