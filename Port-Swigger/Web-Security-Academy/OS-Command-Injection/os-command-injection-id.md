# OS Command Injection — PortSwigger Web Security Academy

[🇬🇧 English](os-command-injection-en.md)

﷽

## Apa itu OS command injection?

![OS command injection](images/overview/command-injection.png)

## Menyuntikkan command OS

### Lab: OS command injection, kasus sederhana

Lab ini berisi kerentanan OS command injection pada fitur pengecekan stok produk. Aplikasi mengeksekusi shell command yang berisi product ID dan store ID buatan pengguna, dan mengembalikan output mentah dari command tersebut di responsnya.

Untuk menyelesaikan lab, jalankan command `whoami` dan ambil output-nya.

<details>
<summary>Detail lab, screenshot & walkthrough 0.1</summary>

**Screenshots:**

![Halaman produk — cek stok](images/lab-0.1-os-command-injection-simple-case/01-product-page-stock-check.png)

![Burp Suite — request/response cek stok normal](images/lab-0.1-os-command-injection-simple-case/02-burp-stock-request-response.png)

![Burp Suite — test karakter pipe syntax error](images/lab-0.1-os-command-injection-simple-case/03-test-pipe-character-syntax-error.png)

![Burp Suite — injeksi command baca /etc/passwd](images/lab-0.1-os-command-injection-simple-case/04-command-injection-etc-passwd.png)

![Lab selesai — whoami mengembalikan academy](images/lab-0.1-os-command-injection-simple-case/05-lab-solved.png)

![Overview halaman produk](images/lab-0.1-os-command-injection-simple-case/06-product-page-overview.png)

##### Tutorial

1. Buka halaman produk, klik "Check stock"
2. Intercept di Burp: `POST /product/stock` dengan `productId=2&storeId=1`
3. Test injeksi: `storeId=1|` → syntax error konfirmasi eksekusi shell
4. Injeksi `storeId=1|cat /etc/passwd` → mengembalikan daftar user
5. Untuk solusi: `storeId=1|whoami` → mengembalikan `academy`
6. Submit `academy` untuk menyelesaikan lab

##### Referensi

## Command yang berguna

## Kerentanan blind OS command injection

### Mendeteksi blind OS command injection menggunakan time delay

### Lab: Blind OS command injection dengan time delay

<details>
<summary>Detail lab, screenshot & walkthrough 0.2</summary>

Untuk menyelesaikan lab, eksploitasi kerentanan blind OS command injection untuk menyebabkan delay 10 detik.

**Screenshots:**

![Halaman feedback](images/lab-0.2-blind-time-delays/01-feedback-page.png)

![Burp Suite — submit feedback normal](images/lab-0.2-blind-time-delays/02-burp-normal-feedback-submit.png)

![Burp Suite — test injeksi sleep 10](images/lab-0.2-blind-time-delays/03-test-injection-sleep-10.png)

![Burp Suite — test injeksi sleep 10 spasi](images/lab-0.2-blind-time-delays/04-test-injection-sleep-10-spaced.png)

![Burp Suite — response delay 10 detik](images/lab-0.2-blind-time-delays/05-response-10-sec-delay.png)

![Lab selesai](images/lab-0.2-blind-time-delays/06-lab-solved.png)

##### Tutorial

1. Buka halaman feedback, isi form, submit normal
2. Intercept di Burp: `POST /feedback/submit` dengan `email=iMoon07@portswigger.com`
3. Test injeksi: `email=iMoon07@portswigger.com||sleep 10||` — response butuh ~10 detik
4. Konfirmasi dengan payload spasi: `email=iMoon07@portswigger.com|| sleep 10 ||` — delay 10 detik sama
5. Burp menampilkan "Done 114 bytes | 10.195 millis" konfirmasi blind RCE via time delay
6. Lab selesai

##### Referensi

### Mengeksploitasi blind OS command injection dengan redirect output

### Lab: Blind OS command injection dengan redirect output

<details>
<summary>Detail lab, screenshot & walkthrough 0.3</summary>

**Screenshots:**

##### Tutorial

##### Referensi

</details>

### Mengeksploitasi blind OS command injection menggunakan teknik out-of-band (OAST)

### Lab: Blind OS command injection dengan interaksi out-of-band

<details>
<summary>Detail lab, screenshot & walkthrough 0.4</summary>

Lab ini berisi kerentanan blind OS command injection pada fungsi feedback.

Aplikasi mengeksekusi shell command yang berisi detail buatan pengguna. Command dieksekusi secara asynchronous dan tidak berpengaruh pada respons aplikasi. Tidak memungkinkan untuk me-redirect output ke lokasi yang bisa kamu akses. Namun, kamu bisa memicu interaksi out-of-band dengan domain eksternal.

Untuk menyelesaikan lab, eksploitasi kerentanan blind OS command injection untuk mengeluarkan DNS lookup ke Burp Collaborator.

> Catatan: Untuk mencegah platform Academy dipakai menyerang pihak ketiga, firewall kami memblokir interaksi antara lab dan sistem eksternal sembarang. Untuk menyelesaikan lab, kamu harus memakai server public default Burp Collaborator.

##### Tutorial

1. Lab ini membutuhkan **Burp Collaborator** (Burp Suite Professional).
2. **Tidak dikerjakan** — dilewati karena butuh server public default Burp Collaborator.

##### Referensi

<details>
<summary>4. Command Injection - Lab #4 Blind OS command injection with out-of-band interaction — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=GUT03VBj7Vc
Purpose: Lab ini berisi kerentanan blind OS command injection pada fungsi feedback. Untuk menyelesaikan lab, eksploitasi kerentanan untuk mengeluarkan DNS lookup ke Burp Collaborator.
</details>

<details>
<summary>Blind OS command injection with out-of-band interaction — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=ocqIy3zsZgo
Purpose: Solusi video "Blind OS command injection with out-of-band interaction".
</details>

</details>

### Lab: Blind OS command injection dengan eksfiltrasi data out-of-band

<details>
<summary>Detail lab, screenshot & walkthrough 0.5</summary>

Lab ini berisi kerentanan blind OS command injection pada fungsi feedback.

Aplikasi mengeksekusi shell command yang berisi detail buatan pengguna. Command dieksekusi secara asynchronous dan tidak berpengaruh pada respons aplikasi. Tidak memungkinkan untuk me-redirect output ke lokasi yang bisa kamu akses. Namun, kamu bisa memicu interaksi out-of-band dengan domain eksternal.

Untuk menyelesaikan lab, jalankan command `whoami` dan eksfiltrasi output-nya via DNS query ke Burp Collaborator. Kamu perlu memasukkan nama user saat ini untuk menyelesaikan lab.

> Catatan: Untuk mencegah platform Academy dipakai menyerang pihak ketiga, firewall kami memblokir interaksi antara lab dan sistem eksternal sembarang. Untuk menyelesaikan lab, kamu harus memakai server public default Burp Collaborator.

##### Tutorial

1. Lab ini membutuhkan **Burp Collaborator** (Burp Suite Professional).
2. **Tidak dikerjakan** — dilewati karena butuh server public default Burp Collaborator.

##### Referensi

<details>
<summary>5. Command Injection - Lab #5 Blind OS command injection with out-of-band data exfiltration — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=oAYwt19DlGw
Purpose: Lab ini berisi kerentanan blind OS command injection. Untuk menyelesaikan lab, jalankan `whoami` dan eksfiltrasi output via DNS query ke Burp Collaborator.
</details>

<details>
<summary>Blind OS command injection with out-of-band data exfiltration — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=SliqOK3RgEA
Purpose: Solusi video "Blind OS command injection with out-of-band data exfiltration".
</details>

</details>

## Cara menyuntikkan command OS

## Cara mencegah serangan OS command injection

## Selamat! Kamu telah menyelesaikan OS Command Injection.

**OS Command Injection**

Learning path ini mencakup OS command injection — dari menyuntikkan shell metacharacter & command yang berguna sampai deteksi blind via time delay, redirect output, dan teknik out-of-band (OAST) — plus cara mencegahnya.

[PortSwigger – OS Command Injection Learning Path](https://portswigger.net/web-security/os-command-injection)

**Status:** Selesai ✓