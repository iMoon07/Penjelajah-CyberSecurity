# Cara Setup mitmproxy dari Terminal

[🇬🇧 Read in English](Setup-MITM-en.md)

﷽

## Install

Download Linux binaries dari [mitmproxy.org](https://mitmproxy.org/downloads/), file masuk `~/Downloads`:

![download linux binaries](01-download-linux-binaries.png)

```bash
cd ~/Downloads
tar -xzf mitmproxy-*.tar.gz
sudo install -m 755 mitmproxy mitmdump mitmweb /usr/local/bin/
mitmproxy --version
mitmdump --version
mitmweb --version
```

![terminal install dan cek versi](02-terminal-install-cek-versi.png)

## Jalanin di port 8081

`mitmproxy` biasa nyoba port `8080`. Sudah ada yang pakai? Errornya nyaranin ganti port:

```bash
mitmproxy --mode regular@8081
```

![error port 8080 sudah dipakai](03-port-8080-error.png)

![mitmproxy jalan di port 8081](04-mitmproxy-jalan-8081.png)

## Firefox lewat FoxyProxy

Install [FoxyProxy](https://addons.mozilla.org/en-US/firefox/addon/foxyproxy-standard/), tambah proxy: host `127.0.0.1`, port `8081`, aktifkan:

![setting FoxyProxy port 8081](05-foxyproxy-port-8081.png)

![Firefox dengan FoxyProxy aktif](06-firefox-foxyproxy-mitm.png)

## Sertifikat

Buka [mitm.it](http://mitm.it) di Firefox, warning sertifikat itu normal:

![warning sertifikat Firefox](07-firefox-cert-warning-mitm-it.png)

Pilih Linux, download sertifikat — file masuk `~/Downloads/mitmproxy-ca-cert.pem`:

![mitm.it pilih Linux](08-mitm-it-pilih-linux.png)

![download cert Ubuntu/Debian](09-download-cert-ubuntu-debian.png)

Copy ke sertifikat sistem:

```bash
sudo cp ~/Downloads/mitmproxy-ca-cert.pem /usr/local/share/ca-certificates/mitmproxy.crt
sudo update-ca-certificates
```

![cp cert dan update-ca-certificates](10-cp-cert-update-ca.png)

Belum di-import ke Firefox, situs HTTPS bakal ditolak (HSTS tidak bisa di-bypass):

![warning HSTS Google sebelum import cert](13-warning-hsts-google-sebelum-import-cert.png)

Firefox → Settings → Privacy & Security → Certificates → View Certificates → tab Authorities:

![Certificate Manager tab Authorities](14-certificate-manager-authorities-firefox.png)

Import, pilih file `mitmproxy.crt`:

![import cert pilih mitmproxy.crt](15-import-cert-pilih-mitmproxy-crt.png)

Centang Trust, OK:

![dialog trust mitmproxy](16-trust-dialog-mitmproxy-ok.png)

Situs HTTPS langsung kebuka lewat proxy:

![Google kebuka setelah import cert](17-google-kebuka-setelah-import-cert.png)

## Tes

```bash
curl -x http://127.0.0.1:8081 https://example.com -I
```

Balasnya harus `HTTP 200`, request-nya muncul di panel events mitmproxy:

![tes example.com balas 200](11-tes-example-com-200.png)

![events example.com di mitmproxy](12-events-example-com.png)

## mitmdump

Proxy yang sama, output teks polos di terminal — yang ini buat jalanin script:

```bash
mitmdump --listen-port 8081
```

![mitmdump jalan di port 8081](18-mitmdump-listen-8081.png)

## mitmweb

Proxy yang sama, flows tampil di web UI `http://127.0.0.1:8082`:

```bash
mitmweb --listen-port 8081 --web-port 8082
```

![mitmweb flow list di 8082](19-mitmweb-web-port-8082.png)

Docs lengkap: [docs.mitmproxy.org](https://docs.mitmproxy.org/stable/)

