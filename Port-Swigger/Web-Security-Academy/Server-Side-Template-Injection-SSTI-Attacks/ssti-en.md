# Server-side Template Injection — PortSwigger Web Security Academy

![Server Side Template Injection](images/overview/ssti.png)

﷽

## Concept

Server-side template injection (SSTI) is a vulnerability that occurs when an application places user input directly into a server-side template instead of passing it as data. Because the input becomes part of the template, an attacker can inject template syntax that the engine evaluates — for example, disclosing information, reaching objects the application never intended to expose, or, in serious cases, executing arbitrary code on the server.

- **What it is / detection:** SSTI = user input concatenated into a template instead of bound as a variable. Probe with `{{7*7}}` or `${7*7}` and check whether `49` is reflected instead of the raw expression.
- **Plaintext context:** user input is inserted directly into the template text (e.g. a greeting or thank-you message), so injected expressions are evaluated as-is.
- **Code context:** user input is already inside an existing template expression (e.g. `{{name}}`), so the payload must close that context first (`}}` / `}`) before injecting new logic.
- **Identifying the engine:** each engine has different syntax — `{{}}` for Jinja2/Twig, `${}` for Freemarker, `<%= %>` for ERB — so error messages, probing, and the engine's own documentation are used to fingerprint it before exploiting.
- **Exploiting unknown languages:** when the engine is not named, its documentation reveals the functions and objects it exposes; those are chained to climb from the template to sensitive data.
- **User-supplied objects:** if the application renders a user-supplied object (e.g. parsed from JSON), the template can be tricked into disclosing properties of that object which were never meant to be shown.
- **Sandbox escape:** restricted templates block the direct route to dangerous attributes/functions, but alternate ways to reach the same objects bypass the filter.
- **Custom exploit:** sometimes the intended function simply is not available in the template; a custom chain through allowed objects has to be built to reach it.
- **Prevention:** pass user input as data variables, never concatenate it into templates; separate logic from presentation, sandbox the engine, and run with least privilege. Input filtering alone is not protection.

---

<details>
<summary>1. Basic SSTI</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>2. SSTI in code context</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>3. Identifying template engines through documentation</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>4. Exploiting unknown template languages</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>5. Information disclosure through user-supplied objects</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>6. SSTI sandbox escape</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>

---

<details>
<summary>7. Custom SSTI exploit development</summary>

Status: Todo — not solved yet.

Screenshots: none yet.

</details>
