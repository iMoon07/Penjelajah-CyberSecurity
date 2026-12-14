# Web Cache Deception — PortSwigger Web Security Academy

![Web Cache Deception](images/overview/web-cache-deception.png)

﷽

## Concept

Two machines read the same URL and tell two different stories about it. The cache squints at the ending `.js` and files the request away as a harmless static asset. The origin ignores that ending, shrugs, and serves the visitor their private account page. The victim walks through the mangled URL in full logged-in regalia, the cache quietly photocopies the personalized response and archives it under the innocent name — and later, the attacker requests that innocent name with no session at all and receives the victim's photocopy. Neither machine misbehaved. They simply disagreed about what the address meant.

- **The test** mangles one authenticated page (`/account/profile`) with static-looking baggage — `.js`, `;.js`, `%3bfoo` — and watches for the tell: `Age` / `X-Cache` headers announcing the response was stored. Re-request the mangled URL unauthenticated and look for someone else's data staring back.
- **Where the disagreement breeds:** path-mapping rules that ignore trailing extensions on one side only; delimiters (`;`, `\`, `?`, `#`, and their encoded forms) that split the path for one machine but not the other; normalization — decoding, collapsing `//` or `/./` — applied by one reader and not the other; and cache rules that match the path or extension by exact string, satisfied by precisely the mangling the origin tolerates.
- **Fix:** cacheability is decided by the route and the response — `Cache-Control: private/no-store` on anything personalized, `Vary` on the headers that change the answer — never by what the URL happens to end with; and the URL gets normalized identically at cache and origin before either of them acts on it.

---

<details>
<summary>1. Path mapping exploitation</summary>

**What i did**:

1. 
2. 

</details>

---

<details>
<summary>2. Path delimiter exploitation</summary>

Status: Todo (not done yet).

Screenshots: none yet.

</details>

---

<details>
<summary>3. Origin server normalization</summary>

Status: Todo (not done yet).

Screenshots: none yet.

</details>

---

<details>
<summary>4. Cache server normalization</summary>

Status: Todo (not done yet).

Screenshots: none yet.

</details>

---

<details>
<summary>5. Exact-match cache rule exploitation</summary>

Status: Todo (not done yet).

Screenshots: none yet.

</details>
