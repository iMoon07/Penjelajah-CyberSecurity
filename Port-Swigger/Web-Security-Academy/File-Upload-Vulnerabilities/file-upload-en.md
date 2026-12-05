# File Upload Vulnerabilities — PortSwigger Web Security Academy

[🇮🇩 Bahasa Indonesia](file-upload-id.md)

﷽

## What are file upload vulnerabilities?

![file upload vulnerabilities](images/overview/file-upload.png)

File upload vulnerabilities are when a web server allows to upload files to its filesystem without sufficiently validating things like their name, type, contents, or size. Failing to properly enforce restrictions on these could mean that even a basic image upload function can be used to upload arbitrary and potentially dangerous files intead. This could even include server-side script files that enable remote code execution.

In some cases, the act of uploading the file is in itself enough to cause damage. Other attacks may involve a follow-up HTTP request for the file, typically to trigger its execution by the server.

## What is the impact of file upload vulnerabilities?

The impact of file upload vulnerabilities generally depends on two key factors:

- Which aspect of the file the website fails to validate properly, whether that be its size, type, contents, and so on.
- What restrictions are imposed on the file once it has been successfully uploaded.

In the wort case scenarion, the file's type isn't validated properly, and the server configuration allows certain types of file (such as `.php` and `.jsp`) to be executed as code. In this case, an attacker could potentially upload a server-side code file that functions as a web shell, effectively granting them full control over the server.

## What is the impact of file upload vulnerabilities? - Continued

If the filename isn't validated properly, this could allow an attacker to overwrite critical files simply by uploading a file with the same name. If the server is also vulnerable to directory traversal, this could mean attacker are even able to upload files to unacticipated locations.

Failing to make sure that the size of the file within expected thresholds could also enable a form of denial-of-service (DoS) attack, whereby the attacker fills the available disk space.

## How do file upload vulnerabilities arise?

Given the fairly obvious dangers, it's rare for websites in the wild to have no restrictions whatsoever on which files users are allowed to upload. More commonly, developers implement what they believe to be robust validation that is either inherently flawed or can be easily bypassed.

For example, they may attempt to blacklist dangerous file types, but fail to account for parsing discrepancies checking the file extensions. As with any blacklist, it's also easy to accidentally omit more obscure file types that may still be dangerous.

In other case, the websites may attempt to check the file type by verifying properties that can be easily manipulated by an attacker using tools like Burp Proxy or Repeater.

Ultimately, even robust validation measures may be applied inconsistently across the network of hosts and directories that form the website, resulting in discrepancies that can be exploited.

## How do web servers handle requests for static files?

Befor we look at how to exploit file upload vulnerabilities, it's important that you have a basic understanding of how servers handle requests for statc files.

Historically, websites consisted almost entirely of static files that would be served to users when requested. As a result, the path of each request could be mapped 1:1 with the hierarchy of directories and files on the server's filesystem. Nowdays, websites are increasingly dynamic and the path of a request often has no direct relationship to the filesystem at all. Nevertheless, web servers still deal with requests for some static files, including stylesheets, images, and so on.

## How do web servers handle requests for static files? - Continued

## Exploiting unrestricted file uploads to deploy a web shell

### Lab: Remote code execution via web shell upload

## Exploiting flawed validation of file uploads

### Flawed file type validation

### Lab: Web shell upload via Content-Type restriction bypass

## Preventing file execution in user-accessible directories

### Lab: Web shell upload via path traversal

## Insufficient blacklisting of dangerous file types

### Overriding the server configuration

### Lab: Web shell upload via extension blacklist bypass

### Obfuscating file extensions

### Lab: Web shell upload via obfuscated file extension

## Flawed validation of the file's contents

### Lab: Remote code execution via polyglot web shell upload

## Exploiting file upload race conditions

### Race conditions in URL-based file uploads

## Exploiting file upload vulnerabilities without remote code execution

### Uploading malicious client-side scripts

### Exploiting vulnerabilities in the parsing of uploaded files

## Uploading files using PUT

## How to prevent file upload vulnerabilities

## Well done! You've completed File Upload.

**File Upload**

This learning path covers file upload vulnerabilities — from unrestricted uploads and flawed validation to webshell RCE, path traversal, blacklist bypass, polyglot, and race conditions — plus how to prevent them.

[PortSwigger – File Upload Learning Path](https://portswigger.net/web-security/file-upload)

**Status:** Completed ✓