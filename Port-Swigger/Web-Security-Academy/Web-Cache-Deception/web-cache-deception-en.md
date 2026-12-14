# Web Cache Deception — PortSwigger Web Security Academy

![Web Cache Deception](images/overview/web-cache-deception.png)

﷽

## Concept

Web cache deception occurs when a front-end cache and the origin server interpret the same URL path differently — because of path mapping, delimiters, normalization, or exact-match caching rules. An attacker lures a victim's authenticated browser to a mangled URL of a sensitive page; the cache stores that personalized response under the mangled URL as if it were a harmless static resource, and the attacker later requests the same mangled URL unauthenticated and receives the victim's cached data.

- **What it is / detection:** cache deception = cache/origin disagreement over what a URL path means. Probe an authenticated sensitive page (e.g. `/account/profile`) with an added static suffix or delimiter (`/account/profile.js`, `/account/profile;.js`, `/account/profile%3bfoo`) and check whether `Age`/`X-Cache` headers show it being cached, then re-request the mangled URL without the victim's session and look for personalized data.
- **Path mapping exploitation:** the origin maps the request to its handler ignoring a trailing extension or mapping segment, while the cache applies its static caching rules based on that extension (`.js`, `.css`). The personalized page is served for `/account/profile.js` and cached under that static-looking key.
- **Path delimiter exploitation:** characters such as `;`, `\`, `?`, `#`, or their encoded forms (`%3b`, `%3f`) are treated as path delimiters by one side only — e.g. the origin treats `;name` as a path parameter and keeps routing to the sensitive page, while the cache treats everything after the delimiter as not part of the cacheable path (or vice versa), splitting one URL into two interpretations.
- **Origin server normalization:** the origin normalizes the path before routing — decoding `%2e`-style encodings, collapsing `//` or `/./` segments, stripping trailing delimiters — and lands on the sensitive route, while the cache does not apply the same normalization before deciding cacheability or building its key, so the mangled URL is stored as a distinct, harmless-looking entry.
- **Cache server normalization:** the discrepancy is in the cache instead — it normalizes the path (decoding, stripping delimiters/extensions) when keying or storing, while the origin routes the raw or differently-normalized path. A URL variant the cache collapses onto the sensitive entry can then retrieve or store personalized content the attacker does not own.
- **Exact-match cache rule exploitation:** cache eligibility is decided by exact string matching on the path or extension (e.g. only URLs ending exactly in `.js`, or exactly under `/static/`, are cached). A crafted URL that exactly satisfies the static rule at the cache while the origin's looser routing still serves the dynamic, personalized page gets stored under the rule-matching key.
- **Prevention:** decide cacheability from the route and response (`Cache-Control: private/no-store` for authenticated or personalized responses, `Vary` on `Cookie`/`Authorization`), never from the URL extension alone. Normalize the URL consistently at both cache and origin before keying and routing (decoding, dot-segments, delimiters), and treat any path discrepancy between the two as a routing bug. Filtering suffixes alone is not protection.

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
