# Path Traversal — PortSwigger Web Security Academy

![Path Traversal](images/overview/path-traversal.png)

﷽

## Concept

Somewhere in the app, a filename from your request is handed to the operating system with an unspoken instruction: open this. The app imagines you said `cat.jpg` from the images folder. `../` edits the note mid-handoff — each one climbs a floor of the directory tree, `../../../etc/passwd` plants you at the root with the keys to the password file, source code, and configuration all within reach.

- **Basic traversal** needs no cleverness at all where the filename is used raw: `filename=../../../etc/passwd` (Windows speaks `..\`).
- **Absolute path** skips the stairs entirely. Block `../` all you like — if your input is taken as the full path, `/etc/passwd` needs no traversal sequences whatsoever.
- **Strip-once filters** remove `../` a single time, so `....//` collapses into a fresh `../` in the rubble — the filter digs the hole it was trying to fill.
- **Decode-after-check** is a race the filter loses on the second pass: double-encoded `%252e%252e%252f` only becomes `../` once decoding happens behind the check's back.
- Prefix checks (the path must start with the images folder) and extension checks fall to the same family of tricks: begin with the demanded prefix and climb afterwards, or end the string early with a null byte (`%00`) so the required extension never gets its say.
- **Fix:** keep user input out of filesystem calls where possible; where it must go in, canonicalize the final path and prove it still lives inside the folder it was allowed to live in.

---

<details>
<summary>1. File path traversal, simple case</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=10.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd` and get leak response.

**Why it worked:** the filename is appended to `/var/www/images/` with no validation, so the three `../` sequences step up to the filesystem root and the server reads `/etc/passwd`.

**Screenshots:**

![Open lab page](images/01-file-path-traversal-simple-case/open-page.png)

![Burp Proxy history shows parameter filename=10.jpg](images/01-file-path-traversal-simple-case/burp-history-filename-10.jpg.png)

![Repeater original image response filename=10.jpg](images/01-file-path-traversal-simple-case/repeater-original-image-10.jpg.png)

![Repeater filename=../../../etc/passwd leaks /etc/passwd content](images/01-file-path-traversal-simple-case/repeater-traversal-etc-passwd-leaked.png)

![Congratulations](images/01-file-path-traversal-simple-case/congratulations-completed.png)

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

**Why it worked:** traversal sequences are blocked, but the filename is treated as relative to the default working directory, so an absolute path starting at the filesystem root is read directly with no `../` needed.

**Screenshots:**

![Open lab page](images/02-absolute-path-bypass/open-page.png)

![Burp Proxy history shows parameter filename=1.jpg](images/02-absolute-path-bypass/burp-history-filename-1.jpg.png)

![Repeater original image response filename=1.jpg](images/02-absolute-path-bypass/repeater-original-image-1.jpg.png)

![Repeater filename=../../../etc/passwd blocked 400 No such file](images/02-absolute-path-bypass/repeater-traversal-blocked-no-such-file.png)

![Repeater filename=/etc/passwd absolute path bypass leaks /etc/passwd](images/02-absolute-path-bypass/repeater-absolute-path-etc-passwd-leaked.png)

![Congratulations](images/02-absolute-path-bypass/congratulations-completed.png)

</details>

---

<details>
<summary>3. File path traversal, traversal sequences stripped non-recursively</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=18.jpg`.
3. Send to repeater.
4. Change to `filename=..//..//..//etc/passwd` and get leak response.

**Why it worked:** the application strips `../` only once (non-recursively), so the nested `..//` loses its inner `../` and the remaining characters re-form `../` after sanitization.

**Screenshots:**

![Open lab page](images/03-non-recursive-stripping/open-page.png)

![Burp Proxy history shows parameter filename=18.jpg](images/03-non-recursive-stripping/burp-history-filename-18.jpg.png)

![Repeater original image response filename=18.jpg](images/03-non-recursive-stripping/repeater-original-image-18.jpg.png)

![Repeater nested traversal leaks /etc/passwd content](images/03-non-recursive-stripping/repeater-nested-traversal-etc-passwd-leaked.png)

![Congratulations](images/03-non-recursive-stripping/congratulations-completed.png)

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

**Why it worked:** the block check runs before a superfluous URL-decode, so single-encoded traversal is still seen and blocked, but double-encoded `%252f` passes the check and only becomes `/` during the later decode.

**Screenshots:**

![Open lab page](images/04-superfluous-url-decode/open-page.png)

![Burp Proxy history shows parameter filename=1.jpg](images/04-superfluous-url-decode/burp-history-filename-1.jpg.png)

![Repeater original image response filename=1.jpg](images/04-superfluous-url-decode/repeater-original-image-1.jpg.png)

![Burp Decoder URL-encode slash as %2f](images/04-superfluous-url-decode/burp-decoder-slash-%2f.png)

![Repeater single encoded ..%2f..%2f..%2fetc/passwd blocked 400 No such file](images/04-superfluous-url-decode/repeater-single-encoded-blocked-no-such-file.png)

![Burp Decoder double URL-encode slash as %25%32%66](images/04-superfluous-url-decode/burp-decoder-double-encoded-%25%32%66.png)

![Repeater double encoded traversal leaks /etc/passwd](images/04-superfluous-url-decode/repeater-double-encoded-etc-passwd-leaked.png)

![Congratulations](images/04-superfluous-url-decode/congratulations-completed.png)

</details>

---

<details>
<summary>5. File path traversal, validation of start of path</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=/var/www/images/1.jpg`.
3. Send to repeater.
4. Change to `filename=/var/www/images/../../../etc/passwd`.

**Why it worked:** validation only checks that the path starts with the expected folder `/var/www/images`, so keeping that prefix and appending `../../../etc/passwd` passes the check and still traverses to the root.

**Screenshots:**

![Open lab page](images/05-start-of-path-validation/open-page.png)

![Burp Proxy history shows parameter filename=/var/www/images/1.jpg](images/05-start-of-path-validation/burp-history-filename-var-www-images-1.jpg.png)

![Repeater original image response /var/www/images/1.jpg](images/05-start-of-path-validation/repeater-original-image-var-www-images-1.jpg.png)

![Repeater /var/www/images/../../../etc/passwd leaks /etc/passwd content](images/05-start-of-path-validation/repeater-var-www-images-traversal-etc-passwd-leaked.png)

![Congratulations](images/05-start-of-path-validation/congratulations-completed.png)

</details>

---

<details>
<summary>6. File path traversal, validation of file extension with null byte bypass</summary>

**What I did:**

1. Refresh web url.
2. Collect and search parameter `filename=2.jpg`.
3. Send to repeater.
4. Change to `filename=../../../etc/passwd%00.png`.

**Why it worked:** the filename must end with the expected extension, but the null byte `%00` terminates the path string early, so the server reads `../../../etc/passwd` while the trailing `.png` satisfies the extension check.

**Screenshots:**

![Open lab page](images/06-null-byte-bypass/open-page.png)

![Burp Proxy history shows parameter filename=2.jpg](images/06-null-byte-bypass/burp-history-filename-2.jpg.png)

![Repeater original image response filename=2.jpg](images/06-null-byte-bypass/repeater-original-image-2.jpg.png)

![Repeater filename=../../../etc/passwd%00.png leaks /etc/passwd content](images/06-null-byte-bypass/repeater-null-byte-etc-passwd-leaked.png)

![Congratulations](images/06-null-byte-bypass/congratulations-completed.png)

</details>
