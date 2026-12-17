# SSRF - PortSwigger Web Security Academy

![SSRF](images/overview/ssrf.png)

﷽

## Concept

Server-Side Request Forgery (SSRF) is a vulnerability that allows an attacker to induce the server to make HTTP requests to internal or external resources. The server acts as a proxy, fetching content from URLs the attacker controls or specifies. SSRF can be used to access internal services not exposed to the internet (e.g. `localhost`, `192.168.x.x`, cloud metadata endpoints at `169.254.169.254`), perform port scanning, read internal files via `file://` schemes, or exfiltrate data.

SSRF can be blind (no response returned) or non-blind (response returned). Prevention involves validating and whitelisting target URLs, disabling unused URI schemes (`file://`, `gopher://`, `dict://`), and blocking access to internal IP ranges and metadata endpoints.

---

<details>
<summary>1. Basic SSRF against local server</summary>

**Screenshots:**

![Stock check result](images/01-basic-ssrf-against-local-server/02-stock-check-result.png)
![Intercept stock request](images/01-basic-ssrf-against-local-server/03-intercept-stock-request.png)
![Original stock API request](images/01-basic-ssrf-against-local-server/04-original-stock-api-request.png)
![Test localhost](images/01-basic-ssrf-against-local-server/05-test-localhost.png)
![Localhost request in Burp](images/01-basic-ssrf-against-local-server/06-localhost-request-in-burp.png)
![Show response in browser](images/01-basic-ssrf-against-local-server/07-show-response-in-browser.png)
![Admin access restriction](images/01-basic-ssrf-against-local-server/08-admin-access-restriction.png)
![Direct admin request 401](images/01-basic-ssrf-against-local-server/09-direct-admin-request-401.png)
![SSRF access admin panel](images/01-basic-ssrf-against-local-server/11-ssrf-access-admin-panel.png)
![Admin user list](images/01-basic-ssrf-against-local-server/12-admin-user-list.png)
![Admin response in browser](images/01-basic-ssrf-against-local-server/13-admin-response-in-browser.png)
![Admin panel users](images/01-basic-ssrf-against-local-server/14-admin-panel-users.png)
![Direct admin restriction](images/01-basic-ssrf-against-local-server/15-direct-admin-restriction.png)
![Carlos delete endpoint](images/01-basic-ssrf-against-local-server/16-carlos-delete-endpoint.png)
![Direct delete request 401](images/01-basic-ssrf-against-local-server/17-direct-delete-request-401.png)
![SSRF delete request](images/01-basic-ssrf-against-local-server/18-ssrf-delete-request.png)
![Completed](images/01-basic-ssrf-against-local-server/19-completed.png)

The lab has an SSRF vulnerability in the stock check feature (`/product/stock`). The server fetches a URL supplied by the user.

Baseline request:

```http
POST /product/stock HTTP/2
Host: 0aa50026049968008243f147004400e9.web-security-academy.net
Cookie: session=xxvzt4teimGrigi1n03217i7oTyGd19H
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:153.0) Gecko/20100101 Firefox/153.0
```

Testing `localhost`:

```http
POST /product/stock HTTP/2
... stockApi=http://localhost/ ...
```

Direct access to `/admin` returns `401 Unauthorized` ("Admin interface only available if logged in as an administrator, or if requested from loopback").

Using SSRF to access `/admin` from the server itself (loopback):

```http
POST /product/stock HTTP/2
... stockApi=http://localhost/admin ...
```

Response returns `200 OK` with the admin panel showing users (`wiener`, `carlos`).

The `/admin/delete?username=carlos` endpoint returns `401 Unauthorized` when accessed directly, but via SSRF returns `302 Found` (`Location: /admin`), deleting carlos.

</details>

---

<details>
<summary>2. Basic SSRF against another back-end system</summary>

**Screenshots:**

![Product check stock](images/02-basic-ssrf-against-another-back-end-system/01-product-check-stock.png)
![Intercept post product stock](images/02-basic-ssrf-against-another-back-end-system/02-intercept-post-product-stock.png)
![Repeater original request 200](images/02-basic-ssrf-against-another-back-end-system/03-repeater-original-request-200.png)
![Localhost test 500](images/02-basic-ssrf-against-another-back-end-system/04-localhost-test-500.png)
![Test 192.168.0.1 admin 400](images/02-basic-ssrf-against-another-back-end-system/05-test-192-168-0-1-admin-400.png)
![Intruder scan 192.168.0.x 8080](images/02-basic-ssrf-against-another-back-end-system/06-intruder-scan-192-168-0-x-8080.png)
![Intruder result payload 48 admin panel](images/02-basic-ssrf-against-another-back-end-system/07-intruder-result-payload-48-admin-panel.png)
![Burp show response in browser](images/02-basic-ssrf-against-another-back-end-system/08-burp-show-response-in-browser.png)
![Browser delete request line](images/02-basic-ssrf-against-another-back-end-system/09-browser-delete-request-line.png)
![SSRF delete carlos 302](images/02-basic-ssrf-against-another-back-end-system/10-ssrf-delete-carlos-302.png)
![Completed](images/02-basic-ssrf-against-another-back-end-system/11-completed.png)

The stock check feature fetches user-supplied URLs. Testing `localhost` returns `500`. Scanning internal IPs with Intruder:

```http
stockApi=http://192.168.0.X:8080/admin
```

Payload `192.168.0.48:8080` returns `200 OK` (admin panel), while others return `500` or `400`.

The admin panel at `http://192.168.0.48:8080/admin` is accessed via SSRF. A `DELETE` request to `http://192.168.0.48:8080/admin/delete?username=carlos` returns `302 Found` (`Location: http://192.168.0.48:8080/admin`), deleting carlos.

</details>

---

<details>
<summary>4. SSRF with blacklist-based input filter</summary>

**Screenshots:**

![Product check stock](images/04-ssrf-with-blacklist-based-input-filter/01-product-check-stock.png)
![Intercept post product stock](images/04-ssrf-with-blacklist-based-input-filter/02-intercept-post-product-stock.png)
![Repeater original request 200](images/04-ssrf-with-blacklist-based-input-filter/03-repeater-original-request-200.png)
![Localhost blocked 400](images/04-ssrf-with-blacklist-based-input-filter/04-localhost-blocked-400.png)
![Double encode h localhost root](images/04-ssrf-with-blacklist-based-input-filter/05-double-encode-h-localhost-root.png)
![Double encode localhost admin blocked 400](images/04-ssrf-with-blacklist-based-input-filter/06-double-encode-h-admin-blocked-400.png)
![Double encode localhost admin panel](images/04-ssrf-with-blacklist-based-input-filter/07-double-encode-localhost-admin-panel.png)
![Burp show response in browser](images/04-ssrf-with-blacklist-based-input-filter/08-burp-show-response-in-browser.png)
![Direct admin restriction](images/04-ssrf-with-blacklist-based-input-filter/09-direct-admin-restriction.png)
![SSRF delete carlos 302](images/04-ssrf-with-blacklist-based-input-filter/10-ssrf-delete-carlos-302.png)
![Completed](images/04-ssrf-with-blacklist-based-input-filter/11-completed.png)

The lab has a blacklist-based input filter blocking `localhost` in the stock API URL. Direct `http://localhost/admin` returns `400 Bad Request`.

Bypass via double URL encoding:

```http
stockApi=http://local%2568ost/%2561dmin
```

`%2568` decodes to `h` and `%2561` decodes to `a`, so after one decode the URL becomes `http://localhost/admin`, bypassing the blacklist that only checks the raw input.

The admin panel is accessed, showing users (`wiener`, `carlos`). A `DELETE` request to `/admin/delete?username=carlos` via SSRF returns `302 Found` (`Location: /admin`), deleting carlos.

</details>

---

<details>
<summary>5. SSRF with filter bypass via open redirection vulnerability</summary>

**Screenshots:**

![Product page com tool](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/01-product-page-com-tool.png)
![Burp proxy product request](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/02-burp-proxy-product-request.png)
![Repeater next product redirect 192.168.0.12](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/03-repeater-next-product-redirect-192-168-0-12.png)
![Repeater 192.168.0.12 network unreachable](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/04-repeater-192-168-0-12-network-unreachable.png)
![Repeater next product redirect imoon07 github](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/05-repeater-next-product-redirect-imoon07-github.png)
![Imoon07 github 301 redirect](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/06-imoon07-github-301-redirect.png)
![Product page pest control](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/07-product-page-pest-control.png)
![Burp proxy stock api](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/08-burp-proxy-stock-api.png)
![Repeater stock api imoon07 github](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/09-repeater-stock-api-imoon07-github.png)
![Repeater stock api error](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/10-repeater-stock-api-error.png)
![Repeater ssrf admin panel](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/11-repeater-ssrf-admin-panel.png)
![Burp delete carlos 404](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/12-burp-delete-carlos-404.png)
![Repeater delete carlos success](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/13-repeater-delete-carlos-success.png)
![Final state after SSRF delete carlos](images/05-ssrf-with-filter-bypass-via-open-redirection-vulnerability/14-lab-completed.png)

The lab has an open redirection vulnerability at `/product/nextProduct?currentProductId=1&path=http://imoon07.github.io/`. The server follows redirects to external domains.

`http://192.168.0.12/` is unreachable ("Network is unreachable"), but `http://imoon07.github.io/` returns `301 Moved Permanently` redirecting to `http://imoon07.github.io/`.

The stock API (`/product/stock`) is used to make a request to the open redirect URL, which then redirects to an internal admin panel. The SSRF follows the redirect, accessing internal systems via the trusted external domain.

The admin panel is reached and `carlos` is deleted via `DELETE /admin/delete?username=carlos`.

</details>
