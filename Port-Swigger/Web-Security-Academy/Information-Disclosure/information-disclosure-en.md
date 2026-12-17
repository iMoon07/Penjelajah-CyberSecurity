# Information Disclosure - PortSwigger Web Security Academy

![Information Disclosure](images/overview/information-disclosure.png)

﷽

## Concept

Information disclosure is when the app blurts something it meant to keep to itself. A user's data, a commercial detail, a technical fact about the server or the stack was never meant for the visitor's eyes, but the response hands it over anyway. Sometimes the leak happens to someone just clicking around. More often the attacker has to ask the wrong question, submit the malformed input, or knock on the quiet door, then study the answer closely to see what slipped out.

Leaked technical details rarely look dangerous standing alone. A framework version, a directory name, a developer comment, each is a loose thread. The real question is never whether something was exposed, but whether that exposure is the missing piece an attacker needs to pull the whole thing apart.

The leak usually traces back to one of a few habits:

- Internal content shipped to the public: developer comments left in markup, debug info still running in production, stack traces that name file paths and database tables.
- Insecure configuration: diagnostic endpoints left on, verbose error messages answering every malformed request, default settings that talk too much.
- Flawed design: the app answers differently depending on whether a user exists, whether a password was right, or whether a file was there, and those differences let someone enumerate what should stay hidden.

Prevention is hygiene, not a single switch: assume even harmless details matter, strip developer comments before shipping, answer every error with the same generic words, keep debugging out of production, and know what any third-party piece of the stack is configured to say.

---

<details>
<summary>1. Information disclosure through error messages</summary>

**Screenshots:**

![Stack trace error](images/01-error-messages/01-stack-trace-apache-struts.png)

The error response returns a full Java `NumberFormatException` stack trace directly to the client. The trace names internal Java class paths and method names, and identifies the framework as **Apache Struts 2 2.3.31**. Verbose error reporting is enabled in production, leaking internal technology stack details instead of returning a generic error message.


Root cause: Verbose error reporting enabled in production; full stack traces leaked directly to the client instead of a generic error message.
</details>

---

<details>
<summary>2. Information disclosure through debug pages</summary>

**Screenshots:**

![Commented debug link in HTML source](images/02-debug-pages/02-debug-link-commented-in-html.png)
![phpinfo() system information](images/02-debug-pages/02-phpinfo-system-info.png)
![phpinfo() environment variables exposing session data](images/02-debug-pages/02-phpinfo-environment-variables.png)

The page source contains a commented-out debug link: `<!-- <a href=/cgi-bin/phpinfo.php>Debug</a> -->`. Requesting `/cgi-bin/phpinfo.php` directly returns a phpinfo() page exposing:

- **OS:** Linux 4.14.355
- **Server API:** CGI/FastCGI
- **PHP:** 7.4
- **Environment variables:** `SECRET KEY`, `SUDO_USER=academy`, `SUDO_GID=10000`, `USER=carlos`, `HTTP_COOKIE` containing a session cookie, and other runtime data.

The debug endpoint is accessible without authentication, returning internal server and session data to any visitor who knows the path.


Root cause: Debug endpoint accessible without authentication; developer comments left in HTML source reveal the debug path.
</details>

---

<details>
<summary>3. Source code disclosure through backup files</summary>

**Screenshots:**

![robots.txt showing Disallow: /backup](images/03-backup-files/03-robots-txt-disallow-backup.png)
![Directory listing showing ProductTemplate.java.bak](images/03-backup-files/03-directory-listing-backup.png)
![ProductTemplate.java.bak source code](images/03-backup-files/03-producttemplate-java-bak-source.png)

`robots.txt` contains `Disallow: /backup`, revealing a backup directory. Requesting `/backup/` returns a directory listing showing `ProductTemplate.java.bak` (1647B).

The `.bak` file is served directly by the web server and contains full Java source code for `ProductTemplate`, including a `ConnectionBuilder` configuration with hardcoded PostgreSQL credentials:

- Driver: `org.postgresql.Driver`
- Host: `localhost`
- Port: `5432`
- Database: `postgres`
- User: `postgres`
- Password: `iwn7amzsdogvanj9vrngbhghm17vvj fn`


Root cause: Backup files served directly by the web server; robots.txt reveals the backup directory containing source code with hardcoded credentials.
</details>

---

<details>
<summary>4. Authentication bypass through information disclosure</summary>

**Screenshots:**

![Login as wiener](images/04-auth-bypass/04-login-as-wiener.png)
![Logged in as wiener](images/04-auth-bypass/04-my-account-wiener.png)
![Request to /my-account?id=wiener](images/04-auth-bypass/04-my-account-id-wiener-200.png)
![Response detail for /my-account?id=wiener](images/04-auth-bypass/04-flow-detail-my-account-200.png)
![GET /admin returning 401 Unauthorized](images/04-auth-bypass/04-admin-get-401.png)
![Response detail for 401 /admin](images/04-auth-bypass/04-admin-401-response-detail.png)
![Admin interface only available to local users](images/04-auth-bypass/04-admin-local-users-only.png)
![TRACE request detail](images/04-auth-bypass/04-admin-trace-request.png)
![TRACE response returning 200](images/04-auth-bypass/04-admin-trace-response-200.png)
![Response detail for TRACE /admin](images/04-auth-bypass/04-admin-trace-response-detail.png)
![TRACE headers reflected](images/04-auth-bypass/04-admin-trace-headers.png)
![Flow detail TRACE /admin](images/04-auth-bypass/04-flow-detail-trace.png)
![Edit Request Headers showing X-Custom-IP-Authorization: 127.0.0.1](images/04-auth-bypass/04-edit-header-x-custom-ip-authorization.png)
![GET /admin with spoofed header returning 200](images/04-auth-bypass/04-admin-get-200-with-spoofed-header.png)
![Flow detail GET /admin 200](images/04-auth-bypass/04-flow-detail-admin-200.png)
![Admin panel showing wiener and carlos users](images/04-auth-bypass/04-admin-panel-users-list.png)
![Admin panel before deletion](images/04-auth-bypass/04-admin-panel-before-deletion.png)
![DELETE /admin/delete?username=carlos returning 302](images/04-auth-bypass/04-delete-carlos-302.png)
![DELETE response detail location: /admin](images/04-auth-bypass/04-delete-carlos-location-redirect.png)
![File not found for /admin/delete](images/04-auth-bypass/04-delete-file-not-found.png)
![Admin panel showing User deleted successfully!](images/04-auth-bypass/04-user-deleted-successfully.png)
![GET /admin/ returning 200 with admin panel](images/04-auth-bypass/04-admin-get-200-again.png)

The `/admin` endpoint returns `401 Unauthorized` with the message "Admin interface only available to local users." A `TRACE` request to `/admin` reflects request headers back, confirming how the server interprets them. Adding the header `X-Custom-IP-Authorization: 127.0.0.1` spoofs a local IP address, and re-sending the request to `/admin` returns `200 OK`, granting access to the admin panel showing users `wiener` and `carlos`.

A `DELETE` request to `/admin/delete?username=carlos` with the spoofed header returns `302` redirect (`location: /admin`), and the admin panel confirms "User deleted successfully!" with `carlos` removed from the user list.

Root cause: TRACE method reflects request headers; IP-based access control spoofable via a client-controlled header.
</details>

---

<details>
<summary>5. Information disclosure through version control history</summary>

**Screenshots:**

![Index of /.git directory listing](images/05-vcs-history/05-index-of-git-directory.png)
![wget -r downloading .git/ objects](images/05-vcs-history/05-wget-recursive-git-download.png)
![wget -r finishing download of .git/ objects](images/05-vcs-history/05-wget-git-objects-download.png)
![git log showing two commits](images/05-vcs-history/05-git-log-two-commits.png)
![Login page showing administrator field](images/05-vcs-history/05-login-administrator-username.png)
![Logged in as administrator showing My Account](images/05-vcs-history/05-admin-panel-administrator.png)
![Admin panel showing users wiener and carlos](images/05-vcs-history/05-admin-panel-users-list.png)

The `.git/` directory is accessible via the web root and can be downloaded recursively with `wget -r`. The directory listing exposes `.git/` internals (`HEAD`, `config`, `objects`, `refs`, etc.).

`git log` reveals two commits:

1. `94537b6` - "Add skeleton admin panel"
2. `69f3075` - "Remove admin password from config"

`git show 94537b6:admin.conf` recovers the hardcoded admin password: `ADMIN_PASSWORD=my1u50swuujj2sge0opx`.

`git show 69f3075` confirms the password was changed to `ADMIN_PASSWORD=env('ADMIN_PASSWORD')` in the working tree but remains recoverable from the git object database.

Logging in as `administrator` with the recovered password grants access to the admin panel showing users `wiener` and `carlos`.

Root cause: .git/ directory accessible via web root; sensitive data recoverable from the git object database even after removal from the working tree.
</details>
