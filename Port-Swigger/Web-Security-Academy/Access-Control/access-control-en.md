# Access Control — PortSwigger Web Security Academy

[🇮🇩 Read in Bahasa Indonesia](access-control-id.md)

﷽

## What is access control?

![access-control](images/overview/access-control.png)

What is access control?
Access control is the application of constraints on who or what is authorized to perform actions or access resources. In the context of web applications, access control is dependent on authentication and session management:

- **Authentication** confirms that the user is who they say they are.
- **Session management** identifies which subsequent HTTP requests are being made by that same user.
- **Access control** determines whether the user is allowed to carry out the action that they are attempting to perform.

Broken access controls are common and often present a critical security vulnerability. Design and management of access controls is a complex and dynamic problem that applies business, organizational, and legal constraints to a technical implementation. Access control design decisions have to be made by humans so the potential for errors is high.

### Access control security models

In this section we explain what access control security models are and we discuss the most commonly encountered models.

### What are access control security models?

An access control security model is a formally defined definition of a set of access control rules that is independent of technology or implementation platform. Access control security models are implemented within operating systems, networks, database management systems and back office, application and web server software. Various access control security models have been devised over the years to match access control policies to business or organizational rules and changes in technology.

### Programmatic access control

With programmatic access control, a matrix of user privileges is stored in a database similar and access controls are applied programmatically with reference to this matrix. This approach to access control can include roles or groups or individual users, collections or workflows of processes and can be highly granular.

### Discretionary access control (DAC)

With discretionary access control, access to resources or functions is constrained based upon users or names groups of users. Owners of resources or functions have the ability to asign or delegate access permissions to users. This model is highly granular with access rights defined to an individual resource or function and user. Consequently the model can become very complex to design and manage.

### Mandatory access control (MAC)

Mandatory access control is a centrally controlled system of access control in which access to some object (a file or other resource) by a subject is constrained. Significantly, unlike DAC the users and owners of resources have no capability to delegate or modify access rights for their resources. This model is often associated with military clearance-based systems.

### Role-based access control (RBAC)

With role-based access control, named roles are defined to which access control privileges are assigned. Users are then assigned to single or multiple roles. RBAC provides enhanced management over other access control models and if properly designed sufficient granularity to provide manageable access control in complex applications. For example, the purchase clerk might be defined as a role with access permissions for a subset of purchases clerk role. RBAC is most effective when ther are sufficient roles to properly invoke access controls but not so many as to make the model excessively complex and unwieldy to manage.

### Vertical access controls

Vertical access controls are mechanisms that restrict access to sensitive functionality to specific types of users.

With vertical access controls, different types of users have access to different application functions. For example, an administrator might be able to modify or delete any user's account, while an ordinary user has no access to these actions. Vertical access controls can be more fine-grained implementations of security models designed to enforce business policies such as separation of duties and least privilege.

### Horizontal access controls

Horizontal access controls are mechanisms that restrict to resources to specific users.

With horizontal access controls, different users have access to a subset of resources of the same type. For example, a banking application will allow a user to view transactions and make payments from their own accounts, but not accounts of any other user.

### Context-dependent access controls

Context-dependent access control restrict access to functionality and resources based upon the state of the application or the user's interaction with it.

Context-dependent access controls prevent a user performing actions in the wrong order. For example, a retail website might prevent users from modifying the contents of their shopping cart after they have made payment.

## Examples of broken access controls

Broken access control vulnerabilities exist when a user can access resources or perform actions that they are not supposed to be able to.

### Vertical privilege escalation

If a user can gain access to functionality that they are not permitted to access then this is vertical privilege escalation. For example, if a non-administrative user can gain access to an admin page where they can delete user accounts, then this is vertical privilege escalation.

#### Unprotected functionality

At its most basic, vertical privilege escalation arises where an application does not enforce any protection for sensitive functionality. For example, adminsitrative functions might be linked from an administrator's welcome page but not from a user's welcome page. However, a user might be able to access the administrative functions by browsing to the relevant admin URL.

For example, a website might host sensitive functionality at the following URL:

```
https://insecure-website.com/admin
```
This might be accessible by any user, not only administrative users who have a link to the functionality in their user interface. In some cases, the administrative URL might be disclosed in other locations, such as the `robots.txt` file:

```
https://insecure-website.com/robots.txt
```
Even if the URL isn't disclosed anywhere, an attacker may be able to use a wordlists to brute-force the location of the sensitive functionality.

##### Lab: Unprotected admin functionality

This lab has an unprotected admin panel.

<details>
<summary>Lab details, screenshots & walkthrough 0.1</summary>

Solve the lab by deleting the user `carlos`.

**Screenshots:**

![Lab page — Unprotected admin functionality (not solved)](images/lab-0.1-unprotected-admin-functionality/01-lab-page.png)

![Burp HTTP history — GET /robots.txt](images/lab-0.1-unprotected-admin-functionality/02-burp-proxy.png)

![Burp Repeater — robots.txt reveals /administrator-panel](images/lab-0.1-unprotected-admin-functionality/03-burp-robots.png)

![Burp Repeater — GET /administrator-panel shows Users](images/lab-0.1-unprotected-admin-functionality/04-burp-admin-panel.png)

![Burp Repeater — GET /administrator-panel/delete?username=carlos](images/lab-0.1-unprotected-admin-functionality/05-burp-delete.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.1-unprotected-admin-functionality/06-solved.png)

##### Tutorial

1. Open robots.txt
2. See response and get administrator-panel
3. Panel open try delete users `carlos`
4. Success solved labs

##### Reference

<details>
<summary>1. Broken Access Control - Lab #1 Unprotected admin functionality — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=qJ8mtm_G40E
Purpose: This lab has an unprotected admin panel. To solve the lab, we exploit the access control vulnerability to access the admin panel and delete the user carlos user.

</details>

<details>
<summary>2. Portswigger - Access Control - Lab #1 Unprotected admin functionality — Popo Hack</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=XF-SNuSyVNo
Purpose: Hello Hackers, in this video of Unprotected admin functionality you will see how to exploit, discover and find senstive information based on application logic flow to leak for potential attacks from Burp Suite in a lab from Web Security Academy powered by Portswigger 

</details>

</details>

#### Unprotected functionality - Continue

In some cases, sensitive functionality is concealed by giving it a less predictable URL. This is an example of so-called "security by obscurity". However, hiding sensitive functionality does not provide effective access control because users might discover the obfuscated URL in a number of ways.

Imagine an application that hosts administrative functions at the following URL:

```
https://insecure-website.com/administrator-panel-yb556
```
This might not be directly guessable by an attacker. However, the application might still leak the URL to users. The URL might be disclosed in JavaScript that constructs the user interface based on the user's role:

```html
<script>
	var isAdmin = false;
	if (isAdmin) {
		...
		var adminPanelTag = document.createElement('a');
		adminPanelTag.setAttribute('href', 'https://insecure-website.com/administrator-panel-yb556');
		adminPanelTag.innerText = 'Admin panel';
		...
	}
</script>
```
This script adds a link to the user's UI if they are an admin user. However, the script containing the URL is visible to all users regardless of their role.

##### Lab: Unprotected admin functionality with unpredictable URL

This lab has an unprotected admin panel. It's located at an unpredictable location, but the location is disclosed somewhere in the application.

<details>
<summary>Lab details, screenshots & walkthrough 0.2</summary>

Solve the lab by accessing the admin panel, and using it to delete the user `carlos`.

**Screenshots:**

![Lab page — admin panel with unpredictable URL](images/lab-0.2-unprotected-admin-unpredictable-url/01-lab-page.png)

![View source — JS leaks admin panel URL (var isAdmin)](images/lab-0.2-unprotected-admin-unpredictable-url/02-js-source.png)

![Admin panel — Users wiener & carlos](images/lab-0.2-unprotected-admin-unpredictable-url/03-admin-panel.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.2-unprotected-admin-unpredictable-url/04-solved.png)

##### Tutorial

1. Open /login view source code
2. See javascript code

```javascript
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
3. Open /admin-*

##### Reference

<details>
<summary>3. Broken Access Control - Lab#2 Unprotected admin functionality with unpredictable URL | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=7Jve11VySNU
Purpose: This lab has an unprotected admin panel. It's located at an unpredictable location, but the location is disclosed somewhere in the application. To solve the lab, we access the admin panel, and use it to delete the user carlos.

</details>

<details>
<summary>4. Unprotected admin functionality with unpredictable URL — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=mml8SlN2Or4
Purpose: This video shows the lab solution of "Unprotected admin functionality with unpredictable URL" from Web Security Academy (Portswigger)

</details>

</details>

#### Parameter-based access control methods

Some applications determine the user's access rights or role at login, and then store this information in a user-controllable localtion.

This could be:

- A hidden field.
- A cookie.
- A preset query string parameter.

The application makes access control decisions based on the submitted value. For example:

```
https://insecure-website.com/login/home.jsp?admin=true
https://insecure-website.com/login/home.jsp?role=1
```
This approach is insecure because a user can modify the value and access functionality they're not authorized to, such as administrative functions.

##### Lab: User role controlled by request parameter

This lab has an admins panel at /admin, which identifies administrators using a forgeable cookie.

<details>
<summary>Lab details, screenshots & walkthrough 0.3</summary>

Solve the lab by accessing the admin panel and using it to delete the user `carlos`.

You can log in to your own account using the following credentials:
`wiener:peter`

**Screenshots:**

![Login page — login as wiener](images/lab-0.3-user-role-request-parameter/01-login.png)

![Burp HTTP history — my-account with Admin=false cookie](images/lab-0.3-user-role-request-parameter/02-burp-proxy.png)

![GET /admin with Admin=false — 'Admin interface only available'](images/lab-0.3-user-role-request-parameter/03-admin-denied.png)

![Burp Repeater — change cookie to Admin=true](images/lab-0.3-user-role-request-parameter/04-burp-repeater.png)

![Burp Repeater — resend request with Admin=true](images/lab-0.3-user-role-request-parameter/05-burp-repeater-2.png)

![Burp — 'Show response in browser' dialog](images/lab-0.3-user-role-request-parameter/06-response-browser.png)

![Browser — 'Admin interface only available if logged in as an administrator'](images/lab-0.3-user-role-request-parameter/07-admin-denied-2.png)

![Admin panel — GET /admin returns 200, Users list](images/lab-0.3-user-role-request-parameter/08-admin-panel.png)

![Delete carlos attempt — Admin=false returns 401 Unauthorized](images/lab-0.3-user-role-request-parameter/09-burp-request.png)

![Lab solved — delete carlos with Admin=true](images/lab-0.3-user-role-request-parameter/10-solved.png)

##### Tutorial

1. Login users as `wiener:peter`
2. Try see parameter `admin=false`
3. Change value in `admin=true`
4. Open admin panel
5. Delete users `carlos`
6. Success solve lab

##### Reference

<details>
<summary>5. Broken Access Control - Lab #3 User role controlled by request parameter — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=e_jsPdEeSto
Purpose: This lab has an admin panel at /admin, which identifies administrators using a forgeable cookie. To solve the lab, we access the admin panel and use it to delete the user carlos.
</details>

</details>

##### Lab: User role can be modified in user profile

This lab has an admin panel at `/admin`. It's only accessible to logged-in users with a `roleid` of 2.

<details>
<summary>Lab details, screenshots & walkthrough 0.4</summary>

Solve the lab by accessing the admin panel and using it to delete the user `carlos`.
You can log in to your own account using the following credentials:
`wiener:peter`

**Screenshots:**

![Login page — login as wiener](images/lab-0.4-user-role-modifiable-profile/01-login.png)

![Burp HTTP history — GET /admin returns 401](images/lab-0.4-user-role-modifiable-profile/02-burp-proxy.png)

![Burp HTTP history — login & my-account flow](images/lab-0.4-user-role-modifiable-profile/03-burp-history.png)

![Burp Repeater — POST /my-account/change-email with roleid:1](images/lab-0.4-user-role-modifiable-profile/04-change-email.png)

![Admin panel — Users wiener & carlos](images/lab-0.4-user-role-modifiable-profile/05-admin-panel.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.4-user-role-modifiable-profile/06-solved.png)

![Burp Repeater — change-email with roleid:2 (privilege escalation)](images/lab-0.4-user-role-modifiable-profile/07-burp-request.png)

##### Tutorial

1. Login users as `wiener:peter`
2. Try find my-account
4. Change email to see parameter
3. Try Open parameter json in my-account profiles
4. see response and add `roleId=1` and change administrative `roleId=2`
5. Open admin panel
6. Delete carlos users
7. Success solve Labs

##### Reference

<details>
<summary>6. Broken Access Control - Lab #4 User role can be modified in user profile — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=jjfe7WRN76o
Purpose: This lab has an admin panel at /admin. It's only accessible to logged-in users with a roleid of 2. To solve the lab, we access the admin panel and use it to delete the user carlos.
</details>

<details>
<summary>7. User role can be modified in user profile — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=4AXJpx7F9YY
Purpose: This video shows the lab solution of "User role can be modified in user profile" from Web Security Academy (Portswigger)
</details>

</details>

#### Broken access control resulting from platform misconfiguration

Some applications enforce access controls at the platform layer. they do this by restricting access to specific URLs and HTTP methods based on the user's role. For example, an application might configure a rule as follows:

```
DENY: POST, /admin/deleteUser, managers
```
This rule denies access to the `POST` method on the URL `/admin/deleteUser`, for users in the managers group. Various things can go wrong in this situation, leading to access control bypasses.

Some application frameworks support various non-standard HTTP headers that can be used to override the URL in the original request, such as `X-Original-URL` and `X-Rewrite-URL`. If a website uses rigorous front-end controls to restrict access based on the URL, but the application allows the URL to be overriden via a request header, then it might be possible to bypass the access controls using a request like the following:

```
POST / HTTP/1.1
X-Original-URL: /admin/deleteUser
```
##### Lab: URL-based access control can be circumvented

This website has an unauthentication admin panel at `/admin`, but a front-end system has been configured to block external access to that path. However, the back-end application is built on a framework that supports the `X-Original-URL` header.

<details>
<summary>Lab details, screenshots & walkthrough 0.5</summary>

To solve the lab, access the admin panel and delete the user `carlos`.

**Screenshots:**

![Burp Repeater — X-Original-URL: /admin bypass](images/lab-0.5-url-based-access-control-bypass/01-burp-repeater.png)

![Response body — 'access denied'](images/lab-0.5-url-based-access-control-bypass/02-access-denied.png)

![Response body — 'access denied' (retry)](images/lab-0.5-url-based-access-control-bypass/03-access-denied-2.png)

![Admin panel — Users wiener & carlos (bypass berhasil)](images/lab-0.5-url-based-access-control-bypass/04-admin-panel.png)

![Lab solved — 'Congratulations, you solved the lab!'](images/lab-0.5-url-based-access-control-bypass/05-solved.png)

##### Tutorial

1. Open admin panel
2. Put `X-Original-Url: /admin
3. If success try delete `carlos` users. 

```
GET /?username=carlos
X-Original-Url= /admin/delete
```
4. Users success delete
5. Success solve labs. 

##### Reference

<details>
<summary>7. Broken Access Control - Lab #5 URL-based access control can be circumvented — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=AwvQrdE1Wtc
Purpose: In this video, we cover Lab #5 in the Access Control Vulnerabilities module of the Web Security Academy. This website has an unauthenticated admin panel at /admin, but a front-end system has been configured to block external access to that path. However, the back-end application is built on a framework that supports the X-Original-URL header. To solve the lab, we access the admin panel and delete the user carlos.
</details>

<details>
<summary>8. URL based access control can be circumvented  — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=Rj0B12Vsh_E
Purpose: This video shows the lab solution of "URL based access control can be circumvented" from Web Security Academy (Portswigger)
</details>

</details>

#### Broken access control resulting from platform misconfiguration- Continued

An alternative attack relates to the HTTP method used in the request. The front-end controls described in the previous sections restrict access based on the URL and HTTP method. Some websites tolerate different HTTP request methods when performing an action. If an attacker can use the `GET` (or another) method to perform actions on a restricted URL, they can bypass the access control that is implemented at the platform layer.

##### Lab: Method-based access control can be circumvented

This lab implements access controls based partly on the HTTP method of requests. You can familiarize yourself with the admin panel by logging in using the credentials `administrator:admin`.

<details>
<summary>Lab details, screenshots & walkthrough 0.6</summary>

To solve the lab, log in using the credentials `wiener:peter` and exploit the flawed access controls to promote yourself to become an administrator.

**Screenshots:**

![Login page — login as administrator](images/lab-0.6-method-based-access-control-bypass/01-login-administrator.png)

![My Account — administrator logged in](images/lab-0.6-method-based-access-control-bypass/02-account-administrator.png)

![Burp HTTP history — GET /admin & POST /admin-roles](images/lab-0.6-method-based-access-control-bypass/03-burp-proxy.png)

![Login page — login as wiener](images/lab-0.6-method-based-access-control-bypass/04-login-wiener.png)

![My Account — wiener with session cookie](images/lab-0.6-method-based-access-control-bypass/05-account-wiener.png)

![Burp Repeater — POST /admin-roles request](images/lab-0.6-method-based-access-control-bypass/06-burp-repeater.png)

![Burp Repeater — GET /admin-roles?username=wiener&action=upgrade → 302](images/lab-0.6-method-based-access-control-bypass/07-burp-upgrade.png)

![Lab solved — wiener promoted to admin (My Account)](images/lab-0.6-method-based-access-control-bypass/08-solved.png)

![Lab solved — admin panel accessible](images/lab-0.6-method-based-access-control-bypass/09-solved-admin-panel.png)


##### Tutorial

1. Login as administrator
2. Try upgrade user carlos and send to repeater
3. Try logout and login second users wiener
4. collect session cookie wiener
5. try change method `/admin/roles?username=wiener&action=upgrade`
6. send request and get success changes wiener as role admin
7. success solve labs

##### Reference

<details>
<summary>9. Broken Access Control - Lab #6 Method-based access control can be circumvented — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=0mWVYM_dqIg
Purpose: In this video, we cover Lab #6 in the Access Control Vulnerabilities module of the Web Security Academy. This lab implements access control based partly on the HTTP method of requests. You can familiarize yourself with the admin panel by logging in using the credentials administrator:admin. To solve the lab, we log in using the credentials wiener:peter and exploit the flawed access controls to promote ourselves to become an administrator.
</details>

<details>
<summary>10. Method based access control can be circumvented — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=H_xREdOq1yk
Purpose: This video shows the lab solution of "Method based access control can be circumvented" from Web Security Academy (Portswigger)
</details>

</details>

#### Broken access control resulting from URL-matching discrepancies

Websites can vary in how stricly they match the path of an incoming request to a defined endpoint. For example, they may tolerate inconsistent capitalization, so a request to `/ADMIN/DELETEUSER` may still be mapped to the `/admin/deleteUser` endpoint. If the access control mechanism is less tolerant, it may threat these as two different endpoints and fail to enforce the correct restrictions as a result.

Similar discrepancies can arise if developers using the Spring framework have enabled the `useSuffixPatternMatch` option. This allows paths with an arbitary file extension to be mapped to an equivalent endpoint with no file extension. In other words, a request to `/admin/deleteUser.anything` would still match the /admin/deleteUser` pattern. Prior to spring 5.3, this option is enabled by default.

On other systems, you may encounter discrepancies in whether `/admin/deleteUser` and `/admin/deleteUser/` are treated as distinct endpoints. In this case, you may be able to bypass access controls by appending a trailing slash to the path.

### Horizontal privilege escalation

Horizontal privilege escalation occurs if a user is able to gain access to resources belonging to another user, instead of their own resources of that type. For example, if an employee can access the records of other employees as well as their own, then this is horizontal privilege escalation.

Horizontal privilege escalation attacks may use similar types of exploit methods to vertical privilege escalation. For example, a user might access their own account page using the following URL:

```
https://insecure-website.com/myaccount?id=123
```
If an attacker modifies the `id` parameter value to that of another user, they might gain access to another user's account page, and the associated data and functions.

>Note: This is an example of an insecure direct object reference (IDOR) vulnerability.

##### Lab: User ID controlled by request parameter

This lab has a horizontal privilege escalation vulnerability on the user account page. To solve the lab, obtain the API key for the user `carlos` and submit it as the solution. You can log in to your own account using the following credentials: `wiener:peter`.

<details>
<summary>Lab details, screenshots & walkthrough 0.7</summary>

**Screenshots:**

![Login page — login as wiener](images/lab-0.7-user-id-request-parameter/01-login.png)

![My Account — wiener's own API key (baseline)](images/lab-0.7-user-id-request-parameter/02-my-account-wiener.png)

![Burp Repeater — GET /my-account?id=carlos returns carlos](images/lab-0.7-user-id-request-parameter/03-burp-idor.png)

![My Account — wiener account page (email form)](images/lab-0.7-user-id-request-parameter/04-my-account.png)

![Lab solved — carlos API key obtained](images/lab-0.7-user-id-request-parameter/05-solved.png)

##### Tutorial

1. Login users as wiener
2. send to repeater request my-account wiener
3. change parameter id as users carlos
4. submit API key carlos
5. Success solve labs

##### Reference

<details>
<summary>11. Broken Access Control - Lab #7 User ID controlled by request parameter — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=-VaKuNDMkR8
Purpose: In this video, we cover Lab # 7 the Access Control Vulnerabilities module of the Web Security Academy. This lab has a horizontal privilege escalation vulnerability on the user account page. To solve the lab, we obtain the API key for the user carlos and submit it as the solution.
</details>

<details>
<summary>12. Method based access control can be circumvented — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=pv5PfMbe_7k
Purpose: This video shows the lab solution of "User ID controlled by request parameter" from Web Security Academy (Portswigger)
</details>

</details>

### Horizontal privilege escalation - Continued 1

In some applications, the exploitable parameter does not have a predictable value. For example, instead of an incrementing number, an application might use globally unique identifiers (GUIDs) to identify users. This may prevent an attacker from guessing or predicting another user's identifier. However, the GUIDs belonging to other users might be disclosed elsewhere in the application where users are referenced, such as user messages or reviews.

##### Lab: User ID controlled by request parameter, with unpredictable user IDs

This lab has a horizontal privilege escalation vulnerability on the user account page, but identifies users with GUIDs.

<details>
<summary>Lab details, screenshots & walkthrough 0.8</summary>

**Screenshots:**

To solve the lab, find the GUID for `carlos`, then submit his API key as the solution.

You can log in to your own account using the following credentials: `wiener:peter`

![Login page — login as wiener](images/lab-0.8-user-id-unpredictable/01-login.png)
![My Account — wiener's API key (baseline)](images/lab-0.8-user-id-unpredictable/02-my-account-wiener.png)
![Blog post — find carlos's post](images/lab-0.8-user-id-unpredictable/03-blog-post.png)
![Blog — search for carlos's GUID](images/lab-0.8-user-id-unpredictable/04-blog-search-carlos.png)
![Burp HTTP history — GET /blogs?userId=<carlos GUID>](images/lab-0.8-user-id-unpredictable/05-burp-blogs.png)
![Burp HTTP history — GET /my-account?id=<wiener GUID>](images/lab-0.8-user-id-unpredictable/06-burp-myaccount.png)
![Burp Repeater — my-account with wiener's GUID](images/lab-0.8-user-id-unpredictable/07-burp-repeater-wiener.png)
![Burp Repeater — my-account with carlos's GUID returns carlos API key](images/lab-0.8-user-id-unpredictable/08-burp-repeater-carlos.png)
![My Account — submit carlos API key (Answer field)](images/lab-0.8-user-id-unpredictable/09-submit-solution.png)
![Lab solved — my-account after submit](images/lab-0.8-user-id-unpredictable/10-solved.png)

##### Tutorial

1. Login users as wiener
2. find blog post as name carlos
3. check and copy guid carlos
4. send to repeater my-account wiener and change guid carlos
5. Success get difference api key
6. Copy api carlos and submit
7. Success solve labs

##### Reference

<details>
<summary>13. Broken Access Control - Lab #8 UID controlled by parameter, with unpredictable UIDs  — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=aaIfsH-fP5c
Purpose: In this video, we cover Lab #8 in the Access Control Vulnerabilities module of the Web Security Academy. This lab has a horizontal privilege escalation vulnerability on the user account page, but identifies users with GUIDs. To solve the lab, we find the GUID for carlos, then we submit his API key as the solution.
</details>

<details>
<summary>14. User ID controlled by request parameter, with unpredictable user IDs — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=KMM4VkXVdjw
Purpose: This video shows the lab solution of "User ID controlled by request parameter, with unpredictable user IDs" from Web Security Academy (Portswigger)
</details>

</details>

### Horizontal privilege escalation - Continued 2

In some cases, an application does detect when the user is not permitted to access the resource, and returns a redirect to the login page. However, the response containing the redirect might still include some sensitive data belonging to targeted user, so the attack is still successful.

##### Lab: User ID controlled by request parameter with data leakage in redirect

This lab contains an access control vulnerability where sensitive information is leaked in the body of a redirect response.

<details>
<summary>Lab details, screenshots & walkthrough 0.9</summary>

To solve the lab, obtain the API key for the user `carlos` and submit it as the solution.

You can log in to your own account using the following credentials: `wiener:peter`

**Screenshots:**

![Login page — login as wiener](images/lab-0.9-user-id-data-leak-redirect/01-login.png)

![My Account — wiener's API key (baseline)](images/lab-0.9-user-id-data-leak-redirect/02-my-account-wiener.png)

![Burp HTTP history — login & my-account](images/lab-0.9-user-id-data-leak-redirect/03-burp-proxy.png)

![Burp Repeater — GET /my-account?id=carlos leaks data in redirect](images/lab-0.9-user-id-data-leak-redirect/04-burp-idor-redirect.png)

![My Account — submit carlos API key (Answer field)](images/lab-0.9-user-id-data-leak-redirect/05-submit-solution.png)

![Lab solved — my-account after submit](images/lab-0.9-user-id-data-leak-redirect/06-solved.png)


##### Tutorial

1. Login users as wiener
2. send to repeater /my-account?id=wiener
3. change as /my-account?id=carlos
4. Copy api and submit solution
5. Solved Labs

##### Reference

<details>
<summary>15. Broken Access Control - Lab #9 UID controlled by param with data leakage in redirect | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=aafn8BmHcIE
Purpose: In this video, we cover Lab #9 in the Access Control Vulnerabilities module of the Web Security Academy. This lab contains an access control vulnerability where sensitive information is leaked in the body of a redirect response. To solve the lab, we obtain the API key for the user carlos and submit it as the solution.
</details>

<details>
<summary>16. User ID controlled by request parameter with data leakage in redirect (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=nrly0jHYFqM
Purpose: This video shows the lab solution of "User ID controlled by request parameter with data leakage in redirect" from Web Security Academy (Portswigger)
</details>

</details>

#### Horizontal to vertical privilege escalation

Often, a horizontal privilege escalation attack can be turned into a vertical privilege escalation, by compromosing a more privileged user. For example, a horizontal escalation might allow an attacker to reset or capture the password belonging to another user. If the attacker targets an administrative user and compromises their account, then they can gain administrative access and so perform vertical privilege escalation.

An attacker might be able to gain access to another user's acccount page using the parameter tampering technique already described for horizontal privilege escalation:

```
https://insecure-website.com/myaccount?id=456
```
If the target user is an application administrator, then the attacker will gain access to an administrative account page. This page might disclose the administrator's password or provide a means of charnging it, or might provide direct access to privileged functionality.

##### Lab: User ID controlled by request parameter with password disclosure

This lab has user account page that contains the current user's existing password, prefilled in a masked input.

<details>
<summary>Lab details, screenshots & walkthrough 0.10</summary>

To solve the lab, retrieve the administrator's password, then use it to delete the user `carlos`.

You can log in to your own account using the following credentials: `wiener:peter`

**Screenshots:**

![Login page — login as wiener](images/lab-0.10-user-id-password-disclosure/01-login.png)

![My Account — wiener with password field](images/lab-0.10-user-id-password-disclosure/02-my-account-wiener.png)

![View source — my-account change-email form](images/lab-0.10-user-id-password-disclosure/03-view-source.png)

![My Account — administrator (view source, password disclosed)](images/lab-0.10-user-id-password-disclosure/04-account-administrator.png)

![My Account — /my-account?id=administrator](images/lab-0.10-user-id-password-disclosure/05-my-account-administrator.png)

![Login page — login as administrator](images/lab-0.10-user-id-password-disclosure/06-login-administrator.png)

![My Account — administrator (update password)](images/lab-0.10-user-id-password-disclosure/07-account-administrator-2.png)

![Admin panel — Users wiener & carlos](images/lab-0.10-user-id-password-disclosure/08-admin-panel.png)

![Lab solved — password disclosure](images/lab-0.10-user-id-password-disclosure/09-solved.png)


##### Tutorial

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

##### Reference

<details>
<summary>17. Broken Access Control - Lab #10 User ID controlled by param with password disclosure | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=tcPkT82pa6k
Purpose: In this video, we cover Lab #10 in the Access Control Vulnerabilities module of the Web Security Academy. This lab has user account page that contains the current user's existing password, prefilled in a masked input. To solve the lab, we retrieve the administrator's password, then use it to delete carlos.
</details>

<details>
<summary>18. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: This video shows the lab solution of "User ID controlled by request parameter with password disclosure" from Web Security Academy (Portswigger)
</details>

</details>

### Insecure direct object references

Insecure direct object references (IDORs) are a subcategory of access control vulnerabilities. IDORs occur if an application uses user-supplied input to access objects directly and an attacker can modify the input to obtain unauthorized access. It's just one example of many implementation mistakes that can provide a means to bypass access controls

### What are insecure direct object references (IDOR)?

Insecure direct object are a type of access control vulnerability that arises when an application uses user-supplied input to access objects directly. The term IDOR was popularized by its appearance in the OWASP 2007 Top Ten.

### IDOR examples

There are many examples of access control vulnerabilities where user-controlled parameter values are used to access resources or functions directly.

#### IDOR vulnerability with direct reference to database objects

Consider a website that uses the following URL to access the customer account page, by retrieving information from the back-end database:

```
https://insecure-website.com/customer_account?customer_number=132355
```
Here, the customer number is used directly as a record index in queries that are performed on the back-end database. If no other are in place, an attacker controls to view the records of other customers. This is an example of an IDOR vulnerability leading to horizontal privilege escalation.

An attacker might be able to perform horizontal and vertical privilege escalation by altering the user to one with additional privileges while bypassing access controls. Other possibilities include exploiting password leakage or modifying parameters once the attacker has landed in the user's accounts page, for example.

#### IDOR vulnerability with direct reference to static files

IDOR vulnerabilities often arise when sensitive resources are located in static files on the server-side filesystem. For example, a website might save chat message transcripts to disk using an incrementing filename, and allow users to retrieve these by visiting a URL like the following:

```
https://insecure-website.com/static/12144.txt
```
In this situation, an attacker can simply modify the filename to retrieve a transcript created by another user and potentially obtain user credentials and other sensitive data.

##### Lab: Insecure direct object references

This lab stores user chat logs directly on the server's file system, and retrieves them using static URLs.

<details>
<summary>Lab details, screenshots & walkthrough 0.11</summary>

To solve the lab by finding the password for the user `carlos`, and logging into their account.

**Screenshots:**

![Live chat — start conversation with Hal Pline](images/lab-0.11-insecure-direct-object-references/01-live-chat.png)

![Burp HTTP history — GET /download-transcript/2.txt](images/lab-0.11-insecure-direct-object-references/02-burp-history.png)

![Transcript 2.txt — own chat log](images/lab-0.11-insecure-direct-object-references/03-transcript-2.png)

![Enumerate /download-transcript/4.txt — 400 "No transcript"](images/lab-0.11-insecure-direct-object-references/04-transcript-4-no-transcript.png)

![Transcript 1.txt — carlos password disclosed](images/lab-0.11-insecure-direct-object-references/05-transcript-1-password.png)

![Login page — login as carlos](images/lab-0.11-insecure-direct-object-references/06-login-carlos.png)

![Lab solved — logged in as carlos](images/lab-0.11-insecure-direct-object-references/07-solved.png)


##### Tutorial

1. Open the live chat and send a message to Hal Pline
2. Check Burp HTTP history, notice the transcript download request `GET /download-transcript/2.txt`
3. Inspect `2.txt` — it is your own chat log (direct reference to a static file)
4. Enumerate the filename (IDOR) — try `/download-transcript/4.txt`, server returns `400 "No transcript"`
5. Try `/download-transcript/1.txt` — the transcript discloses carlos's password `n3ifhaceflodiuodvsco`
6. Log out, then log in as `carlos` using the disclosed password
7. Success solve labs

##### Reference

<details>
<summary>19. Broken Access Control - Lab #10 User ID controlled by param with password disclosure | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=tcPkT82pa6k
Purpose: In this video, we cover Lab #10 in the Access Control Vulnerabilities module of the Web Security Academy. This lab has user account page that contains the current user's existing password, prefilled in a masked input. To solve the lab, we retrieve the administrator's password, then use it to delete carlos.
</details>

<details>
<summary>20. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: This video shows the lab solution of "User ID controlled by request parameter with password disclosure" from Web Security Academy (Portswigger)
</details>

<details>
<summary>21. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: This video shows the lab solution of "User ID controlled by request parameter with password disclosure" from Web Security Academy (Portswigger)
</details>

</details>

### Access control vulnerabilities in multi-step processes

Many websites implement important functions over a series of steps. This is common when:

- A variety of inputs or options need to be captured.
- The user needs to review and confirm details before the action is performed.

For example, the administrative function to update user details might involve the following steps:

1. Load the form that contains details for a specific user.
2. Submit the changes.
3. Review the changes and confirm.

Sometimes, a website will implement rigorous access control over some of these steps, but ignore others. Imagine a website where access controls are correctly applied to the first and second steps, but not the third step. The website assumes that a user will only reach step 3 if they have already completed the first steps, which are properly controlled. An attacker can gain unauthorized access to the function by skipping the first two steps and directly submitting the request for the third step with the required parameters.

##### Lab: Multi-step process with no access control on one step

This lab has an admin panel with a flawed multi-step process for changing a user's role. You can familiarize yourself with the admin panel by logging in using the credentials `administrator:admin`

<details>
<summary>Lab details, screenshots & walkthrough 0.12</summary>

To solve the lab, log in using the credentials `wiener:peter` adn exploit the flawed access controls to promote yourself to become an administrator.

**Screenshots:**

![Login page — login as administrator](images/lab-0.12-multi-step-no-access-control/01-login-administrator.png)

![My Account — administrator logged in](images/lab-0.12-multi-step-no-access-control/02-my-account-administrator.png)

![Admin panel — Users list (carlos, Upgrade user)](images/lab-0.12-multi-step-no-access-control/03-admin-panel-users.png)

![Admin panel — "Are you sure?" confirmation step](images/lab-0.12-multi-step-no-access-control/04-confirm-upgrade.png)

![Burp HTTP history — POST /admin-roles (action=upgrade&confirmed=true&username=carlos)](images/lab-0.12-multi-step-no-access-control/05-burp-admin-roles-request.png)

![Login page — login as wiener](images/lab-0.12-multi-step-no-access-control/06-login-wiener.png)

![My Account — wiener logged in](images/lab-0.12-multi-step-no-access-control/07-my-account-wiener.png)

![Repeater — replay POST /admin-roles with username=wiener](images/lab-0.12-multi-step-no-access-control/08-repeater-upgrade-wiener.png)

![Lab solved — wiener promoted to administrator](images/lab-0.12-multi-step-no-access-control/09-solved.png)


##### Tutorial

1. Login as `administrator:admin` to explore the admin panel
2. Open My Account to confirm the administrator session
3. Open Admin panel — see the user list with the `Upgrade user` button
4. Click `Upgrade user` — the app shows a confirmation step ("Are you sure? Yes")
5. In Burp HTTP history, inspect the request: the upgrade is a two-step process, final request `POST /admin-roles` with body `action=upgrade&confirmed=true&username=carlos`
6. Log out, then log in as `wiener:peter`
7. Open My Account to confirm the wiener session
8. Send the final step directly (skip the first step): `POST /admin-roles` with `action=upgrade&confirmed=true&username=wiener` — access control is missing on this step
9. Refresh — wiener is now an administrator, lab solved

##### Reference

<details>
<summary>22. Broken Access Control - Lab#12 Multi-step process with no access control on one step | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=XhNzjdT0Azk
Purpose: In this video, we cover Lab #12 in the Access Control Vulnerabilities module of the Web Security Academy. This lab has an aadmin panel with a flawed multi-step process for changing a user's role. You can familiarize yourself with the admin panel by logging in using the credentials administrator:admin. To solve the lab, we log in using the credentials wiener:peter and exploit the flawed access controls to promote ourselves to become an administrator.
</details>

<details>
<summary>23. Multi step process with no access control on one step (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=PQUqFrsbmRA
Purpose: This video shows the lab solution of "Multi step process with no access control on one step" from Web Security Academy (Portswigger)
</details>

</details>

### Referer-based access control

Some websites base access controls on the `Referer` header submitted in the HTTP request. The `Referer` header can be added to requests by browsers to indicate which page initiated a request.

For example, an application robustly enforces access control over the main administrative page at `/admin`, but for sub-pages such as `/admin/deleteUser` only inspects the `Referer` header. If the `Referer` header contains the main `/admin` URL, then the request is allowed.

In this case, the `Referer` header can be fully controlled by an attacker. This means that they can forge direct requests to sensitive sub-pages by supplying the required `Referer` header, and gain unauthrorized access.

##### Lab: Referer-based access control

This lab controls access to certain admin functionality on the Referer header. You can familiarize yourself with the admin panel by logging in using the credentials `administrator:admin`.

<details>
<summary>Lab details, screenshots & walkthrough 0.13</summary>

To solve the lab, log in using the credentials `wiener:peter` and exploit the flawed access controls to promote yourself to become an administrator.

**Screenshots:**

![Login page — login as administrator](images/lab-0.13-referer-based-access-control/01-login-administrator.png)

![My Account — administrator logged in](images/lab-0.13-referer-based-access-control/02-my-account-administrator.png)

![Admin panel — Users list (carlos)](images/lab-0.13-referer-based-access-control/03-admin-panel-users.png)

![Burp HTTP history — GET /admin-roles?username=carlos&action=upgrade (Referer-based)](images/lab-0.13-referer-based-access-control/04-burp-referer-request.png)

![Login page — login as wiener](images/lab-0.13-referer-based-access-control/05-login-wiener.png)

![My Account — wiener logged in](images/lab-0.13-referer-based-access-control/06-my-account-wiener.png)

![Burp HTTP history — my-account?id=wiener with Referer header](images/lab-0.13-referer-based-access-control/07-burp-wiener-referer.png)

![Repeater — GET /admin-roles?username=wiener&action=upgrade with Referer /admin](images/lab-0.13-referer-based-access-control/08-repeater-upgrade-wiener.png)

![Lab solved — wiener promoted to administrator](images/lab-0.13-referer-based-access-control/09-solved.png)


##### Tutorial

1. Login as `administrator:admin` to explore the admin panel
2. Open My Account to confirm the administrator session
3. Open Admin panel — see the user list with the `Upgrade user` button
4. In Burp HTTP history, inspect the upgrade request: `GET /admin-roles?username=carlos&action=upgrade` — access is enforced by the `Referer` header
5. Log out, then log in as `wiener:peter`
6. Open My Account to confirm the wiener session
7. Observe the `Referer` header is user-controlled (attacker can set it)
8. Replay the request with a forged `Referer: .../admin`: `GET /admin-roles?username=wiener&action=upgrade` — the flawed access control only checks the Referer
9. Refresh — wiener is now an administrator, lab solved

##### Reference

<details>
<summary>24. Broken Access Control - Lab # 13 Referer-based access control  | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=DjZ_WHlYOq0
Purpose: In this video, we cover Lab #13 in the Access Control Vulnerabilities module of the Web Security Academy. This lab controls access to certain admin functionality based on the Referer header. You can familiarize yourself with the admin panel by logging in using the credentials administrator:admin. To solve the lab, we log in using the credentials wiener:peter and exploit the flawed access controls to promote ourselves to become an administrator.
</details>

</details>

### Location-based access control

Some websites enforce access controls based on the user's geographical location. This can apply, for example, to banking applications or media services where state legislation or business restrictions apply. These access controls can often be circumvented by the use of web proxies, VPNs, or manipulation of client-side geolocation mechanisms.

## How to prevent access control vulnerabilities

Access control vulnerabilities can be prevented by taking a defense-in-depth approach and applying the following principles:

- Never rely on obfuscation alone access control.
- Unless a resource is intended to be publicly accessible, deny access by default.
- Wherever possible, use a single application-wide mechanism for enforcing access controls.
- At the code level, make it mandatory for developers to declare the access that is allowed for each resource, and deny access by default.
- Throughly audit and test access controls to ensure they work as designed.

## Well done! You've completed Access Control.

**Access Control**

This learning path introduces access control vulnerabilities, one of the most common and critical web security issues. You have learned how to identify and exploit broken access controls, including vertical and horizontal privilege escalation, IDOR, and multi-step and Referer-based flaws, along with essential techniques for securing applications against them.

[PortSwigger – Access Control Learning Path](https://portswigger.net/web-security/access-control)

**Status:** Completed ✓