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

1. **Baseline.** Logged in as `wiener`, `/my-account` shows my own API key — the page content is per-session, it changes with whoever asks.
2. **Mapping test.** `/my-account/abc.js` while logged in returns the same personalized page, and the response is cacheable (`Cache-Control: max-age=30`, `X-Cache: miss`). The origin maps the whole `/my-account/*` subtree to the account handler — extra subpath is ignored for routing. (`/my-account.js` is a `404`: subpath works, suffix doesn't.)
3. **Poison.** A redirect on the exploit server sends the victim's logged-in browser to `/my-account/abc.js`. The victim's authenticated response gets cached under that URL — to the cache, `.js` means a harmless static file. The access log confirms the victim visit.
4. **Retrieve.** Asking for the same `/my-account/abc.js` with no session at all returns the victim's page from cache, API key included. Submit that key.

**Why it worked**: the origin and the cache read the same URL differently — origin by subtree (extra segment ignored, personalized page served), cache by ending (`.js` filed as static). The victim's private response ends up stored under a public-looking name and served to anyone who asks, login or not.

**Screenshots:**

![Baseline — wiener's own API key on /my-account](images/01-path-mapping-exploitation/01-baseline-my-account-wiener-api-key.png)

![Path mapping test — authenticated request to /my-account/abc.js](images/01-path-mapping-exploitation/02-path-mapping-request-my-account-abc-js.png)

![Response is cacheable — max-age=30, X-Cache miss](images/01-path-mapping-exploitation/03-path-mapping-response-cacheable.png)

![Exploit server redirects victim to /my-account/abc.js](images/01-path-mapping-exploitation/04-exploit-server-redirect-my-account-abc-js.png)

![Access log — victim visited the exploit](images/01-path-mapping-exploitation/05-access-log-victim-visit.png)

![Leaked — carlos's page and API key without a session](images/01-path-mapping-exploitation/06-leaked-carlos-my-account-unauthenticated.png)

</details>

---

<details>
<summary>2. Path delimiter exploitation</summary>

**What i did**:

1. **Baseline.** Logged in as `wiener`, `/my-account` shows my own API key — the page content is per-session.
2. **Subpath fails.** Unlike Lab 1, `/my-account/abc` returns `404 Not Found`. The origin does not ignore an extra subpath here, so a path delimiter is needed instead.
3. **Fuzz delimiters.** While logged in, tested every character in `delimiters.txt` (plain ASCII punctuation and `%XX` encoded forms) as `/my-account<D>abc`. Only `#`, `;`, and `?` returned `200`; everything else was `404`. `#` is a fragment (never sent to the server) and `?` starts a query string, leaving `;` as the usable path delimiter.
4. **Delimiter + `.js` test.** `/my-account;abc.js` while logged in returns the personalized page and is cacheable (`Cache-Control: max-age=30`, `X-Cache: miss`). The origin treats `;abc.js` as a path parameter and drops it; the cache sees a URL ending in `.js`.
5. **Poison.** A redirect on the exploit server sends the victim's logged-in browser to `/my-account;abc.js`. The access log confirms the victim visit (`GET /exploit/`, Chrome `(Victim)`).
6. **Retrieve.** Asking for the same `/my-account;abc.js` with no session returns the victim's cached page, API key included. Submit that key.

**Python — `tools/identify-path-delimiters.py`** (host/session replaced with placeholders):

```python
import requests

base_url = "https://<id>.web-security-academy.net/"
cookies = {"session": "<wiener-session>"}

for karakter in open("delimiters.txt").read().splitlines():
    r = requests.get(base_url + "/my-account" + karakter + "abc", cookies=cookies)
    print(karakter, r.status_code)
```

**Why it worked**: the origin and the cache split the URL at different places — the origin reads `;abc.js` as a path parameter, strips it, and serves `/my-account`, while the cache reads the whole URL by its ending and files `.js` as a harmless static asset. The victim's authenticated response is therefore stored under a public-looking name and later served to anyone who asks, login or not. `#` and `?` cannot carry the `.js` trick: the fragment never reaches the server, and after `?` the `.js` sits in the query string, not in the cached path.

**Screenshots:**

![Baseline — wiener's own API key on /my-account](images/02-path-delimiter-exploitation/01-baseline-my-account-wiener-api-key.png)

![Subpath test request — /my-account/abc returns 404](images/02-path-delimiter-exploitation/02-subpath-test-request-my-account-abc-404.png)

![Subpath test response — 404 Not Found](images/02-path-delimiter-exploitation/03-subpath-test-response-my-account-abc-not-found.png)

![Python output — only ; (with # and ?) returns 200](images/02-path-delimiter-exploitation/04-python-output-delimiters-200.png)

![Delimiter test request — /my-account;abc.js](images/02-path-delimiter-exploitation/05-delimiter-test-request-my-account-semicolon-abc-js.png)

![Delimiter test response — cacheable, max-age=30, X-Cache miss](images/02-path-delimiter-exploitation/06-delimiter-test-response-cacheable-semicolon-abc-js.png)

![Exploit server redirects victim to /my-account;abc.js](images/02-path-delimiter-exploitation/07-exploit-server-redirect-my-account-semicolon-abc-js.png)

![Access log — victim visited the exploit (IPs censored)](images/02-path-delimiter-exploitation/08-access-log-victim-visit.png)

![Leaked — carlos's page and API key without a session](images/02-path-delimiter-exploitation/09-leaked-carlos-my-account-unauthenticated.png)

</details>

---

<details>
<summary>3. Origin server normalization</summary>

**What i did**:

1. **Baseline.** Logged in as `wiener`; `/my-account` shows my own API key — the page content is per-session.
2. **Static baseline.** `/resources/images/blog.svg` returns `200` and is cacheable (`Cache-Control: max-age=30`, `X-Cache: miss`). Under `/resources/`, the front cache treats responses as static.
3. **Prefix alone fails.** `/imoon07/resources/images/blog.svg` returns `404 Not Found` — simply putting a junk segment in front of a static path gets nowhere.
4. **Origin normalization found.** `/imoon07/..%2fresources/images/blog.svg` returns `200` with the same `blog.svg`. The origin decodes `%2f` to `/` and collapses the `..` segment, cancelling `imoon07` and landing back on `/resources/images/blog.svg`.
5. **Invert the payload.** Authenticated, `/resources/../%2fmy-account` returns `200` with the personalized page and is cacheable (`max-age=30`, `X-Cache: miss`). Unauthenticated (session cookie cleared in mitmproxy's Edit Cookies), the same URL returns `302` to `/login`, still cacheable — proof the origin normalizes the mangled path to `/my-account` (the `..` cancels `resources`, `%2fmy-account` becomes `/my-account`) and the account handler answers, while the cache still sees a `/resources/` request.
6. **Poison.** The exploit server (`301 Location` plus a script redirect) sends the victim's logged-in browser to `/resources/..%2fmy-account`. The victim's authenticated response is cached under that URL; the access log confirms the victim visit.
7. **Retrieve.** Requesting `/resources/..%2fmy-account` again returns `200` from cache (`X-Cache: hit`, `age: 9`) with carlos's page and API key in the body, even with no carlos session. Submit that key.

**Why it worked**: the cache and the origin normalize the path differently — the cache decides cacheability from the raw path, which starts with `/resources/` and looks static, and stores the response under that raw mangled URL. The origin decodes `%2f` and collapses the `..` segment before routing, so `resources` is cancelled and the request lands on `/my-account`, serving personalized content. Normalization applied on one side only turns a private page into a publicly cached static-looking URL.

**Screenshots:**

![Login — wiener](images/03-origin-server-normalization/01-login-wiener-form.png)

![Baseline — wiener's own API key on /my-account](images/03-origin-server-normalization/02-baseline-my-account-wiener-api-key.png)

![Home page in browser beside mitmproxy flows list](images/03-origin-server-normalization/03-home-page-and-mitmproxy-flows-overview.png)

![Static request — GET /resources/images/blog.svg](images/03-origin-server-normalization/04-static-request-resources-images-blog-svg.png)

![Static response — blog.svg cacheable (max-age=30, X-Cache: miss)](images/03-origin-server-normalization/05-static-response-blog-svg-cacheable.png)

![Prefix test request — /imoon07/resources/images/blog.svg returns 404](images/03-origin-server-normalization/06-prefix-test-request-imoon07-resources-blog-svg-404.png)

![Prefix test response — 404 Not Found](images/03-origin-server-normalization/07-prefix-test-response-404-not-found.png)

![Normalization test request — /imoon07/..%2fresources/images/blog.svg returns 200](images/03-origin-server-normalization/08-normalization-test-request-imoon07-dotdot-encoded-resources-blog-svg.png)

![Normalization test response — same blog.svg served (200)](images/03-origin-server-normalization/09-normalization-test-response-blog-svg-200.png)

![Inverted payload request — /resources/../%2fmy-account while logged in (200)](images/03-origin-server-normalization/10-inverted-payload-request-resources-dotdot-slash-encoded-my-account.png)

![Inverted payload response — personalized page, cacheable (max-age=30, X-Cache: miss)](images/03-origin-server-normalization/11-inverted-payload-response-cacheable.png)

![mitmproxy edit menu on the duplicated request](images/03-origin-server-normalization/12-mitmproxy-edit-request-menu.png)

![mitmproxy Edit Cookies — wiener session value](images/03-origin-server-normalization/13-mitmproxy-edit-cookies-wiener-session.png)

![mitmproxy Edit Cookies — session value cleared](images/03-origin-server-normalization/14-mitmproxy-edit-cookies-session-removed.png)

![Unauthenticated request — /resources/../%2fmy-account (302, no session cookie)](images/03-origin-server-normalization/15-unauthenticated-request-resources-dotdot-slash-encoded-my-account-302.png)

![Unauthenticated response — 302 to /login, still cacheable (max-age=30, X-Cache: miss)](images/03-origin-server-normalization/16-unauthenticated-response-302-login-cacheable.png)

![Exploit server redirects victim to /resources/..%2fmy-account](images/03-origin-server-normalization/17-exploit-server-redirect-resources-dotdot-encoded-my-account.png)

![Access log — victim visited the exploit (IPs censored)](images/03-origin-server-normalization/18-access-log-victim-visit.png)

![Retrieve request — /resources/..%2fmy-account](images/03-origin-server-normalization/19-retrieve-request-resources-dotdot-encoded-my-account.png)

![Retrieve response — X-Cache: hit, age 9](images/03-origin-server-normalization/20-retrieve-response-x-cache-hit.png)

![Retrieve response body — carlos's username and API key](images/03-origin-server-normalization/21-retrieve-response-body-carlos-api-key.png)

![Leaked — carlos's page and API key in browser](images/03-origin-server-normalization/22-leaked-carlos-my-account-browser.png)

</details>

---

<details>
<summary>4. Cache server normalization</summary>

**What i did**:

1. **Baseline.** Logged in as `wiener`; `/my-account` shows my own API key — the page content is per-session.
2. **Static cache behavior.** `/resources/labheader/css/academyLabHeader.css` returns `200` and is cacheable (`Cache-Control: max-age=30`, `X-Cache: miss`). Under `/resources/`, the front cache treats responses as static.
3. **Delimiter + traversal probe.** Tested `/my-account<D>/../resources` for every character in `delimiters.txt`. `#`, `?`, `%23` (`#` encoded), and `%3F` (`?` encoded) all returned `200` with `Cache-Control: max-age=30` and `X-Cache: miss` — the origin ignores everything after the fragment/query delimiter and resolves `/my-account`, while the cache stores the response under the raw URL. Everything else was `404`.
4. **Session removed.** Cleared the session cookie in mitmproxy's Edit Cookies, then re-requested `/my-account%23/../resources` — now `302` to `/login`, still cacheable (`X-Cache: miss`). Proof the origin normalizes the fragment away (`/my-account`) and the account handler answers, while the cache still files the response under the raw mangled URL.
5. **Poison.** The exploit server body contains a redirect script to `/my-account%23/../resources`. Delivered to victim `carlos`; the victim's authenticated response is cached under that URL (`X-Cache: miss`). The access log confirms the victim visit.
6. **Retrieve.** Requesting `/my-account%23/../resources` again with no session returns `200` from cache (`X-Cache: hit`) with carlos's page and API key in the body. Submit that key.

**Payload**: `/my-account%23/../resources` (decodes to `/my-account#/../resources`).

**Why it worked**: the cache and origin normalize differently — the origin strips the `#` fragment before routing, landing on `/my-account` and serving personalized content, while the cache keys on the raw URL which includes the fragment and looks like a `/my-account`-prefixed page. Storing a per-session response under a publicly reachable raw URL turns wiener's (then carlos's) private page into a publicly cached asset.

**Screenshots:**

![Login — wiener](images/04-cache-server-normalization/01-login-wiener-form.png)

![Baseline — wiener's own API key on /my-account](images/04-cache-server-normalization/02-baseline-wiener-api-key.png)

![Static request — GET /resources/labheader/css/academyLabHeader.css returns 200](images/04-cache-server-normalization/03-flow-resources-header-css-200.png)

![Static response — cacheable (max-age=30, X-Cache: miss)](images/04-cache-server-normalization/04-flow-response-cacheable-miss.png)

![Delimiter probe request — /my-account#/../resources returns 200](images/04-cache-server-normalization/05-delimiter-hash-request-my-account-hash-resources.png)

![Delimiter probe response — cacheable (max-age=30, X-Cache: miss)](images/04-cache-server-normalization/06-delimiter-hash-response-cacheable-miss.png)

![Delimiter probe — /my-account?/../resources returns 200](images/04-cache-server-normalization/07-delimiter-question-mark-request-my-account-question-resources.png)

![Delimiter probe response — ? variant](images/04-cache-server-normalization/08-delimiter-question-mark-response.png)

![Encoded delimiter — /my-account%23/../resources returns 200](images/04-cache-server-normalization/09-delimiter-hash-encoded-request-my-account-23-resources.png)

![Encoded delimiter — /my-account%3F/../resources returns 200](images/04-cache-server-normalization/10-delimiter-question-mark-encoded-request-my-account-3f-resources.png)

![Encoded delimiter response — %3F variant](images/04-cache-server-normalization/11-delimiter-question-mark-encoded-response.png)

![Repeater — /my-account%23/../resources with Set-Cookie header](images/04-cache-server-normalization/12-repeater-my-account-23-resources-set-cookie.png)

![Terminal — urllib.parse.unquote of %23%2f%2e%2e%2fresources](images/04-cache-server-normalization/13-terminal-decode-23-resources.png)

![Session cleared — /my-account%23/../resources returns 302 to /login](images/04-cache-server-normalization/14-delimiter-hash-encoded-response-302-login.png)

![Session cleared response — 302 headers (X-Cache: miss)](images/04-cache-server-normalization/15-delimiter-hash-encoded-response-302-headers.png)

![Exploit server body — redirect script to /my-account%23/../resources](images/04-cache-server-normalization/16-exploit-server-body-script-redirect.png)

![Wiener's API key again before poisoning](images/04-cache-server-normalization/17-baseline-wiener-api-key-2.png)

![Terminal — unquote command output](images/04-cache-server-normalization/18-terminal-unquote-command.png)

![Exploit delivered — victim request /my-account%23/../resources returns 200](images/04-cache-server-normalization/19-exploit-delivery-request-my-account-23-resources-200.png)

![Exploit delivery response — cacheable, X-Cache: miss](images/04-cache-server-normalization/20-exploit-delivery-response-cacheable-miss.png)

![Exploit delivery response body — wiener's page, LAB: Not solved yet](images/04-cache-server-normalization/21-exploit-delivery-response-body-wiener-not-solved.png)

![Exploit delivery flow overview in mitmproxy](images/04-cache-server-normalization/22-exploit-delivery-flow-overview.png)

![Exploit server view — blank after delivery](images/04-cache-server-normalization/23-blank-exploit-server-view.png)

![Unauthenticated request — /my-account%23/../resources (302 to /login, no session cookie)](images/04-cache-server-normalization/24-unauthenticated-request-302-login.png)

![Unauthenticated response — 302 headers (X-Cache: miss)](images/04-cache-server-normalization/25-unauthenticated-response-302-headers.png)

![Leaked — carlos's username and API key retrieved from cache](images/04-cache-server-normalization/26-retrieved-carlos-api-key-leaked.png)

![Access log — attacker + victim visits (IPs censored)](images/04-cache-server-normalization/27-access-log-victim-and-attacker.png)

![Terminal — identify-path-delimiters.py output (# and ? return 200)](images/04-cache-server-normalization/28-terminal-identify-path-delimiters-output.png)

</details>

---

<details>
<summary>5. Exact-match cache rule exploitation</summary>

Status: Todo (not done yet).

Screenshots: none yet.

</details>
