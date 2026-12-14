# How to Setup mitmproxy from the Terminal

[🇮🇩 Read in Bahasa Indonesia](Setup-MITM-id.md)

﷽

## Install

Download the Linux binaries from [mitmproxy.org](https://mitmproxy.org/downloads/) — the file lands in `~/Downloads`:

![download linux binaries](01-download-linux-binaries.png)

```bash
cd ~/Downloads
tar -xzf mitmproxy-*.tar.gz
sudo install -m 755 mitmproxy mitmdump mitmweb /usr/local/bin/
mitmproxy --version
mitmdump --version
mitmweb --version
```

![terminal install and version check](02-terminal-install-cek-versi.png)

## Run on port 8081

Plain `mitmproxy` tries port `8080`. Already in use? The error suggests switching ports:

```bash
mitmproxy --mode regular@8081
```

![port 8080 already in use error](03-port-8080-error.png)

![mitmproxy running on port 8081](04-mitmproxy-jalan-8081.png)

## Firefox through FoxyProxy

Install [FoxyProxy](https://addons.mozilla.org/en-US/firefox/addon/foxyproxy-standard/), add a proxy: host `127.0.0.1`, port `8081`, turn it on:

![FoxyProxy settings port 8081](05-foxyproxy-port-8081.png)

![Firefox with FoxyProxy enabled](06-firefox-foxyproxy-mitm.png)

## Certificate

Open [mitm.it](http://mitm.it) in Firefox — the certificate warning is normal:

![Firefox certificate warning](07-firefox-cert-warning-mitm-it.png)

Pick Linux, download the certificate — the file lands in `~/Downloads/mitmproxy-ca-cert.pem`:

![mitm.it choose Linux](08-mitm-it-pilih-linux.png)

![download cert Ubuntu/Debian](09-download-cert-ubuntu-debian.png)

Copy it into the system certificates:

```bash
sudo cp ~/Downloads/mitmproxy-ca-cert.pem /usr/local/share/ca-certificates/mitmproxy.crt
sudo update-ca-certificates
```

![cp cert and update-ca-certificates](10-cp-cert-update-ca.png)

Not imported into Firefox yet, HTTPS sites get rejected (HSTS can't be bypassed):

![Google HSTS warning before cert import](13-warning-hsts-google-sebelum-import-cert.png)

Firefox → Settings → Privacy & Security → Certificates → View Certificates → Authorities tab:

![Certificate Manager Authorities tab](14-certificate-manager-authorities-firefox.png)

Import, pick the `mitmproxy.crt` file:

![import cert pick mitmproxy.crt](15-import-cert-pilih-mitmproxy-crt.png)

Tick Trust, OK:

![mitmproxy trust dialog](16-trust-dialog-mitmproxy-ok.png)

HTTPS sites open right away through the proxy:

![Google works after cert import](17-google-kebuka-setelah-import-cert.png)

## Test

```bash
curl -x http://127.0.0.1:8081 https://example.com -I
```

It must answer `HTTP 200`, and the request shows up in mitmproxy's events panel:

![example.com test returns 200](11-tes-example-com-200.png)

![example.com events in mitmproxy](12-events-example-com.png)

## mitmdump

Same proxy, plain-text output in the terminal — this is the one that runs scripts:

```bash
mitmdump --listen-port 8081
```

![mitmdump running on port 8081](18-mitmdump-listen-8081.png)

## mitmweb

Same proxy, flows shown in a web UI at `http://127.0.0.1:8082`:

```bash
mitmweb --listen-port 8081 --web-port 8082
```

![mitmweb flow list on 8082](19-mitmweb-web-port-8082.png)

Full docs: [docs.mitmproxy.org](https://docs.mitmproxy.org/stable/)

