# Path Traversal — PortSwigger Web Security Academy

![Path Traversal](images/overview/path-traversal.png)

﷽

## Concept

Path traversal (also called directory traversal) is a vulnerability that occurs when an application uses user-supplied input as a file path without properly checking it. By adding `../` sequences, an attacker can move out of the intended folder and read arbitrary files on the server, such as `/etc/passwd`, application code, or credentials.

- **Basic traversal:** no check on the filename, so `filename=../../../etc/passwd` steps up to the filesystem root and reads the target file (`..\` on Windows).
- **Absolute path bypass:** traversal sequences are blocked, but the filename is treated as relative to a default working directory, so `filename=/etc/passwd` still works.
- **Non-recursive stripping:** `../` is removed once, so nested sequences such as `....//` collapse back into `../` after stripping.
- **Superfluous URL-decode:** input is checked first and URL-decoded afterwards, so double-encoding (`%252e%252e%252f`) only becomes `../` after the check.
- **Start-of-path validation:** the path must start with the expected folder, so the payload keeps that prefix and adds traversal after it (`/var/www/images/../../../etc/passwd`).
- **Extension validation (null byte):** the filename must end with an expected extension, so `%00` terminates the path early (`../../../etc/passwd%00.png`).
- **Prevention:** avoid passing user input to filesystem APIs; if unavoidable, validate against an allowlist and verify the canonicalized path still starts with the base directory.

---

<details>
<summary>1. File path traversal, simple case</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=10.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd` and get leak response.
5. Success finish lab.

**Why it worked:** the filename is appended to `/var/www/images/` with no validation, so the three `../` sequences step up to the filesystem root and the server reads `/etc/passwd`.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=10.jpg` | Image returned |
| 2 | `filename=../../../etc/passwd` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/01-file-path-traversal-simple-case/open-page.png)

![Burp Proxy history shows parameter filename=10.jpg](images/01-file-path-traversal-simple-case/burp-history-filename-10.jpg.png)

![Repeater original image response filename=10.jpg](images/01-file-path-traversal-simple-case/repeater-original-image-10.jpg.png)

![Repeater filename=../../../etc/passwd leaks /etc/passwd content](images/01-file-path-traversal-simple-case/repeater-traversal-etc-passwd-leaked.png)

![Congratulations lab solved](images/01-file-path-traversal-simple-case/congratulations-solved.png)

</details>

---

<details>
<summary>2. File path traversal, traversal sequences blocked with absolute path bypass</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=1.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd` and get blocked traversal.
5. Change to `filename=/etc/passwd` to get true path.
6. Success finish lab.

**Why it worked:** traversal sequences are blocked, but the filename is treated as relative to the default working directory, so an absolute path starting at the filesystem root is read directly with no `../` needed.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=1.jpg` | Image returned |
| 2 | `filename=../../../etc/passwd` | Blocked |
| 3 | `filename=/etc/passwd` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/02-absolute-path-bypass/open-page.png)

![Burp Proxy history shows parameter filename=1.jpg](images/02-absolute-path-bypass/burp-history-filename-1.jpg.png)

![Repeater original image response filename=1.jpg](images/02-absolute-path-bypass/repeater-original-image-1.jpg.png)

![Repeater filename=../../../etc/passwd blocked 400 No such file](images/02-absolute-path-bypass/repeater-traversal-blocked-no-such-file.png)

![Repeater filename=/etc/passwd absolute path bypass leaks /etc/passwd](images/02-absolute-path-bypass/repeater-absolute-path-etc-passwd-leaked.png)

![Congratulations lab solved](images/02-absolute-path-bypass/congratulations-solved.png)

</details>

---

<details>
<summary>3. File path traversal, traversal sequences stripped non-recursively</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=18.jpg`.
3. Send to repeater.
4. Change to `filename=..//..//..//etc/passwd` and get leak response.
5. Success finish lab.

**Why it worked:** the application strips `../` only once (non-recursively), so the nested `..//` loses its inner `../` and the remaining characters re-form `../` after sanitization.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=18.jpg` | Image returned |
| 2 | `filename=..//..//..//etc/passwd` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/03-non-recursive-stripping/open-page.png)

![Burp Proxy history shows parameter filename=18.jpg](images/03-non-recursive-stripping/burp-history-filename-18.jpg.png)

![Repeater original image response filename=18.jpg](images/03-non-recursive-stripping/repeater-original-image-18.jpg.png)

![Repeater nested traversal leaks /etc/passwd content](images/03-non-recursive-stripping/repeater-nested-traversal-etc-passwd-leaked.png)

![Congratulations lab solved](images/03-non-recursive-stripping/congratulations-solved.png)

</details>

---

<details>
<summary>4. File path traversal, traversal sequences stripped with superfluous URL-decode</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=1.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd` and get response no such file.
5. Encode `/` as URL `%2f` then encode `%2f` again as URL with result `%25%32%66` (Burp Decoder).
6. Change to `filename=..%25%32%66..%25%32%66..%25%32%66etc/passwd` and get leak response.
7. Success finish lab.

**Why it worked:** the block check runs before a superfluous URL-decode, so single-encoded traversal is still seen and blocked, but double-encoded `%252f` passes the check and only becomes `/` during the later decode.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=../../../etc/passwd` | Blocked |
| 2 | `filename=..%25%32%66..%25%32%66..%25%32%66etc/passwd` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/04-superfluous-url-decode/open-page.png)

![Burp Proxy history shows parameter filename=1.jpg](images/04-superfluous-url-decode/burp-history-filename-1.jpg.png)

![Repeater original image response filename=1.jpg](images/04-superfluous-url-decode/repeater-original-image-1.jpg.png)

![Burp Decoder URL-encode slash as %2f](images/04-superfluous-url-decode/burp-decoder-slash-%2f.png)

![Repeater single encoded ..%2f..%2f..%2fetc/passwd blocked 400 No such file](images/04-superfluous-url-decode/repeater-single-encoded-blocked-no-such-file.png)

![Burp Decoder double URL-encode slash as %25%32%66](images/04-superfluous-url-decode/burp-decoder-double-encoded-%25%32%66.png)

![Repeater double encoded traversal leaks /etc/passwd](images/04-superfluous-url-decode/repeater-double-encoded-etc-passwd-leaked.png)

![Congratulations lab solved](images/04-superfluous-url-decode/congratulations-solved.png)

</details>

---

<details>
<summary>5. File path traversal, validation of start of path</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=/var/www/images/1.jpg`.
3. Send to repeater.
4. Change to `filename=/var/www/images/../../../etc/passwd`.
5. Success finish lab.

**Why it worked:** validation only checks that the path starts with the expected folder `/var/www/images`, so keeping that prefix and appending `../../../etc/passwd` passes the check and still traverses to the root.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=/var/www/images/1.jpg` | Image returned |
| 2 | `filename=/var/www/images/../../../etc/passwd` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/05-start-of-path-validation/open-page.png)

![Burp Proxy history shows parameter filename=/var/www/images/1.jpg](images/05-start-of-path-validation/burp-history-filename-var-www-images-1.jpg.png)

![Repeater original image response /var/www/images/1.jpg](images/05-start-of-path-validation/repeater-original-image-var-www-images-1.jpg.png)

![Repeater /var/www/images/../../../etc/passwd leaks /etc/passwd content](images/05-start-of-path-validation/repeater-var-www-images-traversal-etc-passwd-leaked.png)

![Congratulations lab solved](images/05-start-of-path-validation/congratulations-solved.png)

</details>

---

<details>
<summary>6. File path traversal, validation of file extension with null byte bypass</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=2.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd%00.png`.
5. Success finish lab.

**Why it worked:** the filename must end with the expected extension, but the null byte `%00` terminates the path string early, so the server reads `../../../etc/passwd` while the trailing `.png` satisfies the extension check.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `filename=2.jpg` | Image returned |
| 2 | `filename=../../../etc/passwd%00.png` | `/etc/passwd` leaked |

**Screenshots:**

![Open lab page](images/06-null-byte-bypass/open-page.png)

![Burp Proxy history shows parameter filename=2.jpg](images/06-null-byte-bypass/burp-history-filename-2.jpg.png)

![Repeater original image response filename=2.jpg](images/06-null-byte-bypass/repeater-original-image-2.jpg.png)

![Repeater filename=../../../etc/passwd%00.png leaks /etc/passwd content](images/06-null-byte-bypass/repeater-null-byte-etc-passwd-leaked.png)

![Congratulations lab solved](images/06-null-byte-bypass/congratulations-solved.png)

</details>