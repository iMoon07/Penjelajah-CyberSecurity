# Web Cache Deception - PortSwigger Web Security Academy

![Web Cache Deception](images/overview/web-cache-deception.png)

﷽

## Concept

Web cache deception is a vulnerability that causes a cache to store sensitive, user-specific responses and serve them to other users. It happens when the application returns a personalized page (e.g. a user's account page containing an API key) for a request whose URL looks like a static resource (e.g. `/my-account/abc.js`). The cache, keyed on the URL path, treats the response as cacheable because of its file extension or path, and stores it. A subsequent request to the same URL from an attacker retrieves the cached, victim-specific content.

The root cause is usually a mismatch between how the application handles the path (treating the suffix as ignorable and serving the account page) and how the cache classifies the response (treating it as a static, cacheable asset). Prevention involves configuring the cache to not store responses with `Set-Cookie` or sensitive content, disabling caching for dynamic endpoints, and ensuring the application returns `404` for malformed paths rather than serving content.

---

<details>
<summary>1. Path mapping exploitation</summary>

**Screenshots:**

![Baseline my-account wiener API key](images/01-path-mapping-exploitation/01-baseline-my-account-wiener-api-key.png)
![Path mapping request my-account abc js](images/01-path-mapping-exploitation/02-path-mapping-request-my-account-abc-js.png)
![Path mapping response cacheable](images/01-path-mapping-exploitation/03-path-mapping-response-cacheable.png)
![Exploit server redirect my-account abc js](images/01-path-mapping-exploitation/04-exploit-server-redirect-my-account-abc-js.png)
![Access log victim visit](images/01-path-mapping-exploitation/05-access-log-victim-visit.png)
![Leaked carlos my-account unauthenticated](images/01-path-mapping-exploitation/06-leaked-carlos-my-account-unauthenticated.png)

Requesting `/my-account/abc.js` returns the user's account page (`200 OK`) containing wiener's API key, with `cache-control: max-age=30` and `x-cache: miss`. The response is cacheable because of the `.js` extension. An exploit server redirects the victim to `/my-account/abc.js`, populating the cache with the victim's account data. The attacker then retrieves the cached response and reads carlos's API key (`k394AIQbAwGJ200T2SFLQO1yYpSaTui7`).

</details>

---

<details>
<summary>2. Path delimiter exploitation</summary>

**Screenshots:**

![Baseline my-account wiener API key](images/02-path-delimiter-exploitation/01-baseline-my-account-wiener-api-key.png)
![Subpath test request my-account abc 404](images/02-path-delimiter-exploitation/02-subpath-test-request-my-account-abc-404.png)
![Subpath test response my-account abc not found](images/02-path-delimiter-exploitation/03-subpath-test-response-my-account-abc-not-found.png)
![Python output delimiters 200](images/02-path-delimiter-exploitation/04-python-output-delimiters-200.png)
![Delimiter test request my-account semicolon abc js](images/02-path-delimiter-exploitation/05-delimiter-test-request-my-account-semicolon-abc-js.png)
![Delimiter test response cacheable semicolon abc js](images/02-path-delimiter-exploitation/06-delimiter-test-response-cacheable-semicolon-abc-js.png)
![Exploit server redirect my-account semicolon abc js](images/02-path-delimiter-exploitation/07-exploit-server-redirect-my-account-semicolon-abc-js.png)
![Access log victim visit](images/02-path-delimiter-exploitation/08-access-log-victim-visit.png)
![Leaked carlos my-account unauthenticated](images/02-path-delimiter-exploitation/09-leaked-carlos-my-account-unauthenticated.png)

The application treats `/my-account;abc.js` as the account page (`200 OK`), while a subpath test of `/my-account/abc` returns `404 Not Found`. A delimiter-test script confirms `;` produces `200`. The response for `/my-account;abc.js` includes `cache-control: max-age=30` and `x-cache: miss`, making it cacheable. An exploit server redirects the victim to `/my-account;abc.js`, and the attacker retrieves carlos's API key (`CMUJSMDdtFoRzyo0rl9QuStvpLvBy5hJ`) from the cached response.

</details>

---

<details>
<summary>3. Origin server normalization</summary>

**Screenshots:**

![Login wiener form](images/03-origin-server-normalization/01-login-wiener-form.png)
![Baseline my-account wiener API key](images/03-origin-server-normalization/02-baseline-my-account-wiener-api-key.png)
![Home page and mitmproxy flows overview](images/03-origin-server-normalization/03-home-page-and-mitmproxy-flows-overview.png)
![Static request resources images blog svg](images/03-origin-server-normalization/04-static-request-resources-images-blog-svg.png)
![Static response blog svg cacheable](images/03-origin-server-normalization/05-static-response-blog-svg-cacheable.png)
![Prefix test request imoon07 resources blog svg 404](images/03-origin-server-normalization/06-prefix-test-request-imoon07-resources-blog-svg-404.png)
![Prefix test response 404 not found](images/03-origin-server-normalization/07-prefix-test-response-404-not-found.png)
![Normalization test request imoon07 dotdot encoded resources blog svg](images/03-origin-server-normalization/08-normalization-test-request-imoon07-dotdot-encoded-resources-blog-svg.png)
![Normalization test response blog svg 200](images/03-origin-server-normalization/09-normalization-test-response-blog-svg-200.png)
![Inverted payload request resources dotdot slash encoded my-account](images/03-origin-server-normalization/10-inverted-payload-request-resources-dotdot-slash-encoded-my-account.png)
![Inverted payload response cacheable](images/03-origin-server-normalization/11-inverted-payload-response-cacheable.png)
![Mitmproxy edit request menu](images/03-origin-server-normalization/12-mitmproxy-edit-request-menu.png)
![Mitmproxy edit cookies wiener session](images/03-origin-server-normalization/13-mitmproxy-edit-cookies-wiener-session.png)
![Mitmproxy edit cookies session removed](images/03-origin-server-normalization/14-mitmproxy-edit-cookies-session-removed.png)
![Unauthenticated request resources dotdot slash encoded my-account 302](images/03-origin-server-normalization/15-unauthenticated-request-resources-dotdot-slash-encoded-my-account-302.png)
![Unauthenticated response 302 login cacheable](images/03-origin-server-normalization/16-unauthenticated-response-302-login-cacheable.png)
![Exploit server redirect resources dotdot encoded my-account](images/03-origin-server-normalization/17-exploit-server-redirect-resources-dotdot-encoded-my-account.png)
![Access log victim visit](images/03-origin-server-normalization/18-access-log-victim-visit.png)
![Retrieve request resources dotdot encoded my-account](images/03-origin-server-normalization/19-retrieve-request-resources-dotdot-encoded-my-account.png)
![Retrieve response x-cache hit](images/03-origin-server-normalization/20-retrieve-response-x-cache-hit.png)
![Retrieve response body carlos API key](images/03-origin-server-normalization/21-retrieve-response-body-carlos-api-key.png)
![Leaked carlos my-account browser](images/03-origin-server-normalization/22-leaked-carlos-my-account-browser.png)

The origin server normalizes path traversal sequences, so `/resources/..%2fmy-account` resolves to `/my-account` and returns the account page (`200 OK`) with wiener's API key. A direct prefix test (`/imoon07/resources/images/blog.svg`) returns `404`, but the dotdot-encoded variant returns `200`. The response is cacheable (`cache-control: max-age=30`, `x-cache: miss`). After removing the session cookie, an unauthenticated request to `/resources/..%2fmy-account` returns `302` to `/login`, which is also cached. An exploit server redirects the victim, and the attacker retrieves carlos's API key (`ATLSZWBSIIVAz4Sr3jCeYbGZCESqwuni`) from the cached response.

</details>

---

<details>
<summary>4. Cache server normalization</summary>

**Screenshots:**

![Login wiener form](images/04-cache-server-normalization/01-login-wiener-form.png)
![Baseline wiener API key](images/04-cache-server-normalization/02-baseline-wiener-api-key.png)
![Flow resources header css 200](images/04-cache-server-normalization/03-flow-resources-header-css-200.png)
![Flow response cacheable miss](images/04-cache-server-normalization/04-flow-response-cacheable-miss.png)
![Exploit server body script redirect](images/04-cache-server-normalization/16-exploit-server-body-script-redirect.png)
![Retrieved carlos API key leaked](images/04-cache-server-normalization/26-retrieved-carlos-api-key-leaked.png)

The cache server normalizes path delimiters, so a request to `/my-account%23/resources` or `/my-account%3f/resources` is treated as the account page (`200 OK`) containing wiener's API key. The response is cacheable (`cache-control: max-age=30`, `x-cache: miss`). An exploit server delivers a script that redirects the victim to the normalized URL, populating the cache with the victim's data. The attacker retrieves carlos's API key (`AtSWz2bntQokENABpbP7s2hCyKzoX0rD`) from the cached response.

</details>
