# OS Command Injection — PortSwigger Web Security Academy

[🇬🇧 English](os-command-injection-en.md)

﷽

## Apa itu OS command injection?

![OS command injection](images/overview/command-injection.png)

## Menyuntikkan command OS

### Lab: OS command injection, kasus sederhana

<details>
<summary>Detail lab, screenshot & walkthrough 0.1</summary>

**Screenshots:**

##### Tutorial

##### Referensi

</details>

## Command yang berguna

## Kerentanan blind OS command injection

### Mendeteksi blind OS command injection menggunakan time delay

### Lab: Blind OS command injection dengan time delay

<details>
<summary>Detail lab, screenshot & walkthrough 0.2</summary>

**Screenshots:**

##### Tutorial

##### Referensi

</details>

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