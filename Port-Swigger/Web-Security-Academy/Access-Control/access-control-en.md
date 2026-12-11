# Access Control — PortSwigger Web Security Academy

![access-control](images/overview/access-control.png)

﷽

## Concept

Access control is the set of checks that decides which actions each user is allowed to perform and which data each user may access. When these checks are missing, inconsistent, or based on values the client controls, a low-privilege user can reach administrative functions or other users' data.

- **Vertical** access control separates roles (user vs admin); **horizontal** separates peer users; context-dependent checks depend on state (e.g. Referer, previous step).
- Broken patterns in this topic: unprotected admin functionality, role/user controlled by request parameters, URL/method/Referer mismatches, IDOR with direct object references, and missing checks on one step of a multi-step process.
- **Prevention:** enforce authorization server-side on every request and every step, deny by default, least-privilege RBAC. Unpredictable IDs are not a substitute for authorization checks.

---

<details>
<summary>1. Unprotected admin functionality</summary>

**What I did:**

1. Open robots.txt
2. See response and get administrator-panel
3. Panel open try delete users `carlos`
4. Success solved labs

**Why it worked:** the admin panel had no authorization check at all — knowing its path was enough.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `GET /robots.txt` | Reveals `/administrator-panel` |
| 2 | `GET /administrator-panel` | Admin panel, Users listed |
| 3 | `GET /administrator-panel/delete?username=carlos` | User deleted successfully |

**Screenshots:**

![In the screenshot: Lab page — Unprotected admin functionality (not solved)](images/01-unprotected-admin-functionality/01-page.png)

![In the screenshot: Burp HTTP history — GET /robots.txt](images/01-unprotected-admin-functionality/02-burp-proxy.png)

![In the screenshot: Burp Repeater — robots.txt reveals /administrator-panel](images/01-unprotected-admin-functionality/03-burp-robots.png)

![In the screenshot: Burp Repeater — GET /administrator-panel shows Users](images/01-unprotected-admin-functionality/04-burp-admin-panel.png)

![In the screenshot: Burp Repeater — GET /administrator-panel/delete?username=carlos](images/01-unprotected-admin-functionality/05-burp-delete.png)

![In the screenshot: Lab solved — 'User deleted successfully!'](images/01-unprotected-admin-functionality/06-solved.png)

</details>

---

<details>
<summary>2. Unprotected admin functionality with unpredictable URL</summary>

**What I did:**

1. Open /login view source code
2. See javascript code
3. Open /admin-*

**Script:**

```
<!--LAB_HEADER_END-->
        <div theme="">
            <section class="maincontainer">
                <div class="container is-page">
                    <header class="navigation-header">
                        <section class="top-links">
                            <a href=/>Home</a><p>|</p>
                            <script>
var isAdmin = false;
if (isAdmin) {
   var topLinksTag = document.getElementsByClassName("top-links")[0];
   var adminPanelTag = document.createElement('a');
   adminPanelTag.setAttribute('href', '/admin-jufne8');
   adminPanelTag.innerText = 'Admin panel';
   topLinksTag.append(adminPanelTag);
   var pTag = document.createElement('p');
   pTag.innerText = '|';
   topLinksTag.appendChild(pTag);
}
</script>
```

**Why it worked:** the “unpredictable” path was shipped to every visitor in page source — obscurity is not authorization.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `GET /login` (view source) | JS leaks `/admin-jufne8` |
| 2 | `GET /admin-jufne8` | Admin panel accessible |

**Screenshots:**

![In the screenshot: Lab page — admin panel with unpredictable URL](images/02-unprotected-admin-unpredictable-url/01-page.png)

![In the screenshot: View source — JS leaks admin panel URL (var isAdmin)](images/02-unprotected-admin-unpredictable-url/02-js-source.png)

![In the screenshot: Admin panel — Users wiener & carlos](images/02-unprotected-admin-unpredictable-url/03-admin-panel.png)

![In the screenshot: Lab solved — 'User deleted successfully!'](images/02-unprotected-admin-unpredictable-url/04-solved.png)

</details>

---

<details>
<summary>3. User role controlled by request parameter</summary>

**What I did:**

1. Login users as `wiener:peter`
2. Try see parameter `admin=false`
3. Change value in `admin=true`
4. Open admin panel
5. Delete users `carlos`
6. Success solve lab

**Why it worked:** the server trusted a client-supplied role flag instead of deriving the role from the session.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener:peter` | Session established |
| 2 | `Admin=false` cookie | Admin interface denied |
| 3 | `Admin=true` cookie | Admin interface granted |
| 4 | `GET /admin/delete?username=carlos` with `Admin=true` | Carlos deleted |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/03-user-role-request-parameter/01-login.png)

![In the screenshot: Burp HTTP history — my-account with Admin=false cookie](images/03-user-role-request-parameter/02-burp-proxy.png)

![In the screenshot: GET /admin with Admin=false — 'Admin interface only available'](images/03-user-role-request-parameter/03-admin-denied.png)

![In the screenshot: Burp Repeater — change cookie to Admin=true](images/03-user-role-request-parameter/04-burp-repeater.png)

![In the screenshot: Burp Repeater — resend request with Admin=true](images/03-user-role-request-parameter/05-burp-repeater-2.png)

![In the screenshot: Burp — 'Show response in browser' dialog](images/03-user-role-request-parameter/06-response-browser.png)

![In the screenshot: Browser — 'Admin interface only available if logged in as an administrator'](images/03-user-role-request-parameter/07-admin-denied-2.png)

![In the screenshot: Admin panel — GET /admin returns 200, Users list](images/03-user-role-request-parameter/08-admin-panel.png)

![In the screenshot: Delete carlos attempt — Admin=false returns 401 Unauthorized](images/03-user-role-request-parameter/09-burp-request.png)

![In the screenshot: Lab solved — delete carlos with Admin=true](images/03-user-role-request-parameter/10-solved.png)

</details>

---

<details>
<summary>4. User role can be modified in user profile</summary>

**What I did:**

1. Login users as `wiener:peter`
2. Try find my-account
3. Change email to see parameter
4. Try Open parameter json in my-account profiles
5. see response and add `roleId=1` and change administrative `roleId=2`
6. Open admin panel
7. Delete carlos users
8. Success solve Labs

**Why it worked:** the profile-update endpoint accepted a role field from the client and applied it without an authorization check.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener:peter` | Session established |
| 2 | `POST /my-account/change-email` with `roleId=1` | Role field accepted |
| 3 | `POST /my-account/change-email` with `roleId=2` | Privilege escalation to admin |
| 4 | `GET /admin` | Admin panel accessible |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/04-user-role-modifiable-profile/01-login.png)

![In the screenshot: Burp HTTP history — GET /admin returns 401](images/04-user-role-modifiable-profile/02-burp-proxy.png)

![In the screenshot: Burp HTTP history — login & my-account flow](images/04-user-role-modifiable-profile/03-burp-history.png)

![In the screenshot: Burp Repeater — POST /my-account/change-email with roleid:1](images/04-user-role-modifiable-profile/04-change-email.png)

![In the screenshot: Admin panel — Users wiener & carlos](images/04-user-role-modifiable-profile/05-admin-panel.png)

![In the screenshot: Lab solved — 'User deleted successfully!'](images/04-user-role-modifiable-profile/06-solved.png)

![In the screenshot: Burp Repeater — change-email with roleid:2 (privilege escalation)](images/04-user-role-modifiable-profile/07-burp-request.png)

</details>

---

<details>
<summary>5. URL-based access control can be circumvented</summary>

**What I did:**

1. Open admin panel
2. Put `X-Original-Url: /admin`
3. If success try delete `carlos` users.

```
GET /?username=carlos
X-Original-Url= /admin/delete
```

4. Users success delete
5. Success solve labs.

**Why it worked:** two components disagreed on which URL was being requested — the check and the execution read different headers.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `GET /?username=carlos` with `X-Original-Url: /admin/delete` | Admin panel bypassed |
| 2 | `GET /admin/delete?username=carlos` via header bypass | Carlos deleted |

**Screenshots:**

![In the screenshot: Burp Repeater — X-Original-URL: /admin bypass](images/05-url-based-access-control-bypass/01-burp-repeater.png)

![In the screenshot: Response body — 'access denied'](images/05-url-based-access-control-bypass/02-access-denied.png)

![In the screenshot: Response body — 'access denied' (retry)](images/05-url-based-access-control-bypass/03-access-denied-2.png)

![In the screenshot: Admin panel — Users wiener & carlos (bypass berhasil)](images/05-url-based-access-control-bypass/04-admin-panel.png)

![In the screenshot: Lab solved — 'Congratulations, you solved the lab!'](images/05-url-based-access-control-bypass/05-solved.png)

</details>

---

<details>
<summary>6. Method-based access control can be circumvented</summary>

**What I did:**

1. Login as administrator
2. Try upgrade user carlos and send to repeater
3. Try logout and login second users wiener
4. collect session cookie wiener
5. try change method `/admin/roles?username=wiener&action=upgrade`
6. send request and get success changes wiener as role admin
7. success solve labs

**Why it worked:** authorization was bound to the expected method; changing the method skipped the check while the action still executed.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `administrator` | Admin session |
| 2 | Login as `wiener` | Low-privilege session |
| 3 | `GET /admin-roles?username=wiener&action=upgrade` with wiener's cookie | wiener promoted to admin |

**Screenshots:**

![In the screenshot: Login page — login as administrator](images/06-method-based-access-control-bypass/01-login-administrator.png)

![In the screenshot: My Account — administrator logged in](images/06-method-based-access-control-bypass/02-account-administrator.png)

![In the screenshot: Burp HTTP history — GET /admin & POST /admin-roles](images/06-method-based-access-control-bypass/03-burp-proxy.png)

![In the screenshot: Login page — login as wiener](images/06-method-based-access-control-bypass/04-login-wiener.png)

![In the screenshot: My Account — wiener with session cookie](images/06-method-based-access-control-bypass/05-account-wiener.png)

![In the screenshot: Burp Repeater — POST /admin-roles request](images/06-method-based-access-control-bypass/06-burp-repeater.png)

![In the screenshot: Burp Repeater — GET /admin-roles?username=wiener&action=upgrade → 302](images/06-method-based-access-control-bypass/07-burp-upgrade.png)

![In the screenshot: Lab solved — wiener promoted to admin (My Account)](images/06-method-based-access-control-bypass/08-solved.png)

![In the screenshot: Lab solved — admin panel accessible](images/06-method-based-access-control-bypass/09-solved-admin-panel.png)

</details>

---

<details>
<summary>7. User ID controlled by request parameter</summary>

**What I did:**

1. Login users as wiener
2. send to repeater request my-account wiener
3. change parameter id as users carlos
4. submit API key carlos
5. Success solve labs

**Why it worked:** the server returned whichever account the client asked for, without checking that the session owned that ID (horizontal escalation).

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener` | Session established |
| 2 | `GET /my-account?id=wiener` | wiener's own API key |
| 3 | `GET /my-account?id=carlos` | carlos's API key leaked |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/07-user-id-request-parameter/01-login.png)

![In the screenshot: My Account — wiener's own API key (baseline)](images/07-user-id-request-parameter/02-my-account-wiener.png)

![In the screenshot: Burp Repeater — GET /my-account?id=carlos returns carlos](images/07-user-id-request-parameter/03-burp-idor.png)

![In the screenshot: My Account — wiener account page (email form)](images/07-user-id-request-parameter/04-my-account.png)

![In the screenshot: Lab solved — carlos API key obtained](images/07-user-id-request-parameter/05-solved.png)

</details>

---

<details>
<summary>8. User ID controlled by request parameter, with unpredictable user IDs</summary>

**What I did:**

1. Login users as wiener
2. find blog post as name carlos
3. check and copy guid carlos
4. send to repeater my-account wiener and change guid carlos
5. Success get difference api key
6. Copy api carlos and submit
7. Success solve labs

**Why it worked:** unpredictable IDs only helped while they stayed secret — the GUID was disclosed elsewhere, and ownership was still never checked.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener` | Session established |
| 2 | `GET /my-account?id=<carlos-GUID>` | carlos's API key leaked |
| 3 | Submit carlos API key | Lab solved |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/08-user-id-unpredictable/01-login.png)

![In the screenshot: My Account — wiener's API key (baseline)](images/08-user-id-unpredictable/02-my-account-wiener.png)

![In the screenshot: Blog post — find carlos's post](images/08-user-id-unpredictable/03-blog-post.png)

![In the screenshot: Blog — search for carlos's GUID](images/08-user-id-unpredictable/04-blog-search-carlos.png)

![In the screenshot: Burp HTTP history — GET /blogs?userId=<carlos GUID>](images/08-user-id-unpredictable/05-burp-blogs.png)

![In the screenshot: Burp HTTP history — GET /my-account?id=<wiener GUID>](images/08-user-id-unpredictable/06-burp-myaccount.png)

![In the screenshot: Burp Repeater — my-account with wiener's GUID](images/08-user-id-unpredictable/07-burp-repeater-wiener.png)

![In the screenshot: Burp Repeater — my-account with carlos's GUID returns carlos API key](images/08-user-id-unpredictable/08-burp-repeater-carlos.png)

![In the screenshot: My Account — submit carlos API key (Answer field)](images/08-user-id-unpredictable/09-submit-solution.png)

![In the screenshot: Lab solved — my-account after submit](images/08-user-id-unpredictable/10-solved.png)

</details>

---

<details>
<summary>9. User ID controlled by request parameter with data leakage in redirect</summary>

**What I did:**

1. Login users as wiener
2. send to repeater /my-account?id=wiener
3. change as /my-account?id=carlos
4. Copy api and submit solution
5. Solved Labs

**Why it worked:** the redirect chain itself leaked the victim's account data to an unauthenticated owner check that never ran.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener` | Session established |
| 2 | `GET /my-account?id=carlos` | carlos's data leaked in redirect |
| 3 | Submit carlos API key | Lab solved |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/09-user-id-data-leak-redirect/01-login.png)

![In the screenshot: My Account — wiener's API key (baseline)](images/09-user-id-data-leak-redirect/02-my-account-wiener.png)

![In the screenshot: Burp HTTP history — login & my-account](images/09-user-id-data-leak-redirect/03-burp-proxy.png)

![In the screenshot: Burp Repeater — GET /my-account?id=carlos leaks data in redirect](images/09-user-id-data-leak-redirect/04-burp-idor-redirect.png)

![In the screenshot: My Account — submit carlos API key (Answer field)](images/09-user-id-data-leak-redirect/05-submit-solution.png)

![In the screenshot: Lab solved — my-account after submit](images/09-user-id-data-leak-redirect/06-solved.png)

</details>

---

<details>
<summary>10. User ID controlled by request parameter with password disclosure</summary>

**What I did:**

1. Login as wiener
2. See form password and focus inspect
3. Harcoded found password from users a `wiener:peter`
4. Try change my-account as `administrator`
5. Success change and try to inspect form password
6. Collect password administrator
7. Try login
8. Open admin panel
9. Delete carlos users
10. Success solve labs

**Why it worked:** horizontal access to another account's page exposed that account's password in client-visible markup.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | Login as `wiener` | Session established |
| 2 | `GET /my-account?id=administrator` | administrator password disclosed in source |
| 3 | Login as `administrator` | Admin session |
| 4 | `GET /admin/delete?username=carlos` | Carlos deleted |

**Screenshots:**

![In the screenshot: Login page — login as wiener](images/10-user-id-password-disclosure/01-login.png)

![In the screenshot: My Account — wiener with password field](images/10-user-id-password-disclosure/02-my-account-wiener.png)

![In the screenshot: View source — my-account change-email form](images/10-user-id-password-disclosure/03-view-source.png)

![In the screenshot: My Account — administrator (view source, password disclosed)](images/10-user-id-password-disclosure/04-account-administrator.png)

![In the screenshot: My Account — /my-account?id=administrator](images/10-user-id-password-disclosure/05-my-account-administrator.png)

![In the screenshot: Login page — login as administrator](images/10-user-id-password-disclosure/06-login-administrator.png)

![In the screenshot: My Account — administrator (update password)](images/10-user-id-password-disclosure/07-account-administrator-2.png)

![In the screenshot: Admin panel — Users wiener & carlos](images/10-user-id-password-disclosure/08-admin-panel.png)

![In the screenshot: Lab solved — password disclosure](images/10-user-id-password-disclosure/09-solved.png)

</details>

---

<details>
<summary>11. Insecure direct object references</summary>

**What I did:**

1. Open the live chat and send a message to Hal Pline
2. Check Burp HTTP history, notice the transcript download request `GET /download-transcript/2.txt`
3. Inspect `2.txt` — it is your own chat log (direct reference to a static file)
4. Enumerate the filename (IDOR) — try `/download-transcript/4.txt`, server returns `400 "No transcript"`
5. Try `/download-transcript/1.txt` — the transcript discloses carlos's password `n3ifhaceflodiuodvsco`
6. Log out, then log in as `carlos` using the disclosed password
7. Success solve labs

**Why it worked:** transcript filenames were predictable sequential numbers and ownership was never checked (classic IDOR).

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `GET /download-transcript/2.txt` | Own chat log |
| 2 | `GET /download-transcript/4.txt` | `400 "No transcript"` |
| 3 | `GET /download-transcript/1.txt` | carlos's password disclosed |
| 4 | Login as `carlos` with disclosed password | Session as carlos |

**Screenshots:**

![In the screenshot: Live chat — start conversation with Hal Pline](images/11-insecure-direct-object-references/01-live-chat.png)

![In the screenshot: Burp HTTP history — GET /download-transcript/2.txt](images/11-insecure-direct-object-references/02-burp-history.png)

![In the screenshot: Transcript 2.txt — own chat log](images/11-insecure-direct-object-references/03-transcript-2.png)

![In the screenshot: Enumerate /download-transcript/4.txt — 400 "No transcript"](images/11-insecure-direct-object-references/04-transcript-4-no-transcript.png)

![In the screenshot: Transcript 1.txt — carlos password disclosed](images/11-insecure-direct-object-references/05-transcript-1-password.png)

![In the screenshot: Login page — login as carlos](images/11-insecure-direct-object-references/06-login-carlos.png)

![In the screenshot: Lab solved — logged in as carlos](images/11-insecure-direct-object-references/07-solved.png)

</details>

---

<details>
<summary>12. Multi-step process with no access control on one step</summary>

**What I did:**

1. Login as `administrator:admin` to explore the admin panel
2. Open My Account to confirm the administrator session
3. Open Admin panel — see the user list with the `Upgrade user` button
4. Click `Upgrade user` — the app shows a confirmation step ("Are you sure? Yes")
5. In Burp HTTP history, inspect the request: the upgrade is a two-step process, final request `POST /admin-roles` with body `action=upgrade&confirmed=true&username=carlos`
6. Log out, then log in as `wiener:peter`
7. Open My Account to confirm the wiener session
8. Send the final step directly (skip the first step): `POST /admin-roles` with `action=upgrade&confirmed=true&username=wiener` — access control is missing on this step
9. Refresh — wiener is now an administrator, lab solved

**Why it worked:** only the intermediate step checked authorization; jumping straight to the final step skipped every check.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `POST /admin-roles` with `action=upgrade&confirmed=true&username=wiener` (wiener's session) | wiener promoted to administrator |

**Screenshots:**

![In the screenshot: Login page — login as administrator](images/12-multi-step-no-access-control/01-login-administrator.png)

![In the screenshot: My Account — administrator logged in](images/12-multi-step-no-access-control/02-my-account-administrator.png)

![In the screenshot: Admin panel — Users list (carlos, Upgrade user)](images/12-multi-step-no-access-control/03-admin-panel-users.png)

![In the screenshot: Admin panel — "Are you sure?" confirmation step](images/12-multi-step-no-access-control/04-confirm-upgrade.png)

![In the screenshot: Burp HTTP history — POST /admin-roles (action=upgrade&confirmed=true&username=carlos)](images/12-multi-step-no-access-control/05-burp-admin-roles-request.png)

![In the screenshot: Login page — login as wiener](images/12-multi-step-no-access-control/06-login-wiener.png)

![In the screenshot: My Account — wiener logged in](images/12-multi-step-no-access-control/07-my-account-wiener.png)

![In the screenshot: Repeater — replay POST /admin-roles with username=wiener](images/12-multi-step-no-access-control/08-repeater-upgrade-wiener.png)

![In the screenshot: Lab solved — wiener promoted to administrator](images/12-multi-step-no-access-control/09-solved.png)

</details>

---

<details>
<summary>13. Referer-based access control</summary>

**What I did:**

1. Login as `administrator:admin` to explore the admin panel
2. Open My Account to confirm the administrator session
3. Open Admin panel — see the user list with the `Upgrade user` button
4. In Burp HTTP history, inspect the upgrade request: `GET /admin-roles?username=carlos&action=upgrade` — access is enforced by the `Referer` header
5. Log out, then log in as `wiener:peter`
6. Open My Account to confirm the wiener session
7. Observe the `Referer` header is user-controlled (attacker can set it)
8. Replay the request with a forged `Referer: .../admin`: `GET /admin-roles?username=wiener&action=upgrade` — the flawed access control only checks the Referer
9. Refresh — wiener is now an administrator, lab solved

**Why it worked:** the `Referer` header is fully client-controlled — using it as an authorization signal lets any client forge the “expected” context.

**Payloads:**

| Step | Input | Output |
|------|-------|--------|
| 1 | `GET /admin-roles?username=wiener&action=upgrade` with `Referer: .../admin` | wiener promoted to administrator |

**Screenshots:**

![In the screenshot: Login page — login as administrator](images/13-referer-based-access-control/01-login-administrator.png)

![In the screenshot: My Account — administrator logged in](images/13-referer-based-access-control/02-my-account-administrator.png)

![In the screenshot: Admin panel — Users list (carlos)](images/13-referer-based-access-control/03-admin-panel-users.png)

![In the screenshot: Burp HTTP history — GET /admin-roles?username=carlos&action=upgrade (Referer-based)](images/13-referer-based-access-control/04-burp-referer-request.png)

![In the screenshot: Login page — login as wiener](images/13-referer-based-access-control/05-login-wiener.png)

![In the screenshot: My Account — wiener logged in](images/13-referer-based-access-control/06-my-account-wiener.png)

![In the screenshot: Burp HTTP history — my-account?id=wiener with Referer header](images/13-referer-based-access-control/07-burp-wiener-referer.png)

![In the screenshot: Repeater — GET /admin-roles?username=wiener&action=upgrade with Referer /admin](images/13-referer-based-access-control/08-repeater-upgrade-wiener.png)

![In the screenshot: Lab solved — wiener promoted to administrator](images/13-referer-based-access-control/09-solved.png)

</details>