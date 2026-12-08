# Path Traversal — PortSwigger Web Security Academy

[🇬🇧 Read in English](path-traversal-en.md)

﷽

## Apa itu Path Traversal?

![Path Traversal](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/overview/Path-Traversal.png)

Path Traversal juga dikenal sebagai Directory Traversal. Kerentanan ini memungkinkan penyerang membaca file sembarang pada server yang menjalankan aplikasi. 

Hal ini dapat mencakup:

- Kode dan data aplikasi.
- Kredensial untuk sistem back-end.
- File sistem operasi yang sensitif.

Dalam beberapa kasus, penyerang dapat menulis file sembarang pada server, yang memungkinkan mereka memodifikasi data atau perilaku aplikasi, dan pada akhirnya mengambil kontrol penuh atas server.

## Membaca file sembarang melalui Path Traversal

Bayangkan aplikasi belanja online yang menampilkan gambar barang dijual. Aplikasi ini dapat memuat gambar menggunakan HTML berikut:

```html
<img src="/loadImage?filename=218.png">
```

URL `loadImage` mengambil parameter `filename` dan mengembalikan isi file yang ditentukan. File gambar disimpan di disk pada lokasi `/var/www/images/`. Untuk mengembalikan gambar, aplikasi menambahkan nama file yang diminta ke direktori dasar dan menggunakan API sistem file untuk membaca isi file. Dengan kata lain, aplikasi membaca dari jalur file berikut:

```
/var/www/images/218.png
```

Aplikasi ini tidak memiliki perlindungan terhadap serangan path traversal. Akibatnya, penyerang dapat meminta URL berikut untuk mengambil file `/etc/passwd` dari sistem file server:

```
https://insecure-website.com/loadImage?filename=../../../etc/passwd
```

Hal ini menyebabkan aplikasi membaca dari jalur file berikut:

```
/var/www/images/../../../etc/passwd
```

Urutan `../` valid dalam jalur file, dan berarti naik satu level dalam struktur direktori. Tiga urutan `../` berturut-turat naik dari `/var/www/images` ke root sistem file, sehingga file yang sebenarnya dibaca adalah:

```
/etc/passwd
```

Pada sistem operasi berbasis Unix, ini adalah file standar yang berisi detail pengguna yang terdaftar di server, namun penyerang dapat mengambil file sembarang lain menggunakan teknik yang sama.

Pada Windows, baik `../` dan `..\` adalah urutan traversal direktori yang valid. Berikut adalah contoh serangan setara terhadap server berbasis Windows.

```
https://insecure-website.com/loadImage?filename=..\..\..\windows\win.ini
```

#### Lab: File path traversal, simple case

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.1</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.1 — Buka halaman lab file path traversal kasus sederhana](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-open-lab-page.png)
![Lab 0.1 — Riwayat Burp Proxy menunjukkan parameter filename=10.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-burp-history-filename-10.jpg.png)
![Lab 0.1 — Respons gambar asli Repeater filename=10.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-repeater-original-image-10.jpg.png)
![Lab 0.1 — Repeater filename=../../../etc/passwd bocorkan isi /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-repeater-traversal-etc-passwd-leaked.png)
![Lab 0.1 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.1-file-path-traversal-simple-case/lab-0.1-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=10.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=../../../etc/passwd` dan dapatkan response bocor
5. Selesai lab.

##### Referensi

<details>
<summary>1. Directory Traversal - Lab #1 File path traversal, simple case — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=XhieEh9BlGc
Tujuan: Dalam video ini, kami membahas Lab #1 dalam modul Kerentanan Directory Traversal dari Web Security Academy. Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi memvalidasi bahwa nama file yang disediakan diakhiri dengan ekstensi file yang diharapkan. Untuk menyelesaikan lab ini, kami mengambil isi file /etc/passwd.

</details>

<details>
<summary>2. Apa itu Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat beberapa strategi dasar untuk menguji masalah directory traversal.

</details>

<details>
<summary>3. Apa itu File Path Traversal? Mencuri isi file /etc/passwd... - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=Wt0gk05MBz0
Tujuan: Ini adalah jenis kerentanan keamanan web yang memungkinkan akses baca sembarang pada direktori yang seharusnya tidak tersedia bagi pengguna akhir. Dalam lab ini, kami mengeksploitasi gambar web yang rentan untuk mencuri isi file /etc/passwd sebagai bukti konsep.

</details>

<details>
<summary>4. File path traversal, simple case — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=3CyrBt0E8AA
Tujuan: Video ini menunjukkan solusi lab "File path traversal, simple case" dari Web Security Academy (Portswigger)

</details>

</details>

## Hambatan umum dalam mengeksploitasi kerentanan Path Traversal

Banyak aplikasi yang memasukkan masukan pengguna ke jalur file memiliki perlindungan terhadap serangan path traversal. Perlindungan ini seringkali dapat dilewati.

Jika aplikasi menghapus atau memblokir urutan traversal direktori dari nama file yang dimasukkan pengguna, mungkin mungkin untuk melewati perlindungan menggunakan berbagai teknik.

Anda mungkin dapat menggunakan jalur absolut dari root sistem file, seperti `filename=/etc/passwd`, untuk mereferensikan file secara langsung tanpa menggunakan urutan traversal apa pun.

#### Lab: File path traversal, traversal sequences blocked with absolute path bypass

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk. Aplikasi memblokir urutan traversal tetapi memperlakukan nama file yang disediakan sebagai relatif terhadap direktori kerja default.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.2</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.2 — Buka halaman lab file path traversal absolute path bypass](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-open-lab-page.png)
![Lab 0.2 — Riwayat Burp Proxy menunjukkan parameter filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-burp-history-filename-1.jpg.png)
![Lab 0.2 — Respons gambar asli Repeater filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-original-image-1.jpg.png)
![Lab 0.2 — Repeater filename=../../../etc/passwd diblokir 400 No such file](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-traversal-blocked-no-such-file.png)
![Lab 0.2 — Repeater filename=/etc/passwd absolute path bypass bocorkan /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-repeater-absolute-path-etc-passwd-leaked.png)
![Lab 0.2 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.2-absolute-path-bypass/lab-0.2-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=1.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=../../../etc/passwd` dan dapatkan traversal diblokir
5. Coba ubah `filename=/etc/passwd` untuk mendapatkan jalur sebenarnya
6. Selesai lab.

##### Referensi

<details>
<summary>5. Directory Traversal - Lab #2 File path traversal, traversal sequences blocked — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=Gt92eIZjkvw
Tujuan: Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi memblokir urutan traversal tetapi memperlakukan nama file yang disediakan sebagai relatif terhadap direktori kerja default. Untuk menyelesaikan lab ini, kami mengambil isi file /etc/passwd.

</details>

<details>
<summary>6. Apa itu Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat beberapa strategi dasar untuk menguji masalah directory traversal.

</details>

<details>
<summary>7. Cara Menjalankan Eksploitasi Directory Traversal Ketika Urutan Traversal Diblokir...- Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=RtpIbtf7ReY
Tujuan: Dalam video ini kita mempertimbangkan cara menjalankan eksploitasi directory traversal meskipun urutan traversal diblokir oleh server.

</details>

<details>
<summary>8. File path traversal, traversal sequences blocked with absolute path bypass (Video solusi, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=jGyse5X9ltA
Tujuan: Video ini menunjukkan solusi lab "File path traversal, traversal sequences blocked with absolute path bypass" dari Web Security Academy (Portswigger)

</details>

</details>

### Hambatan umum dalam mengeksploitasi kerentanan Path Traversal — Lanjutan 1

Anda mungkin dapat menggunakan urutan traversal bersarang, seperti `....//` atau `...\/`. Ini kembali menjadi urutan traversal sederhana ketika urutan internal dihapus.

#### Lab: File path traversal, traversal sequences stripped non-recursively

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk. Aplikasi menghapus urutan traversal direktori dari nama file yang dimasukkan pengguna sebelum menggunakannya.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.3</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.3 — Buka halaman lab file path traversal non-recursive stripping](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-open-lab-page.png)
![Lab 0.3 — Riwayat Burp Proxy menunjukkan parameter filename=18.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-burp-history-filename-18.jpg.png)
![Lab 0.3 — Respons gambar asli Repeater filename=18.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-repeater-original-image-18.jpg.png)
![Lab 0.3 — Repeater traversal bersarang bocorkan isi /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-repeater-nested-traversal-etc-passwd-leaked.png)
![Lab 0.3 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.3-non-recursive-stripping/lab-0.3-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=18.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=..//..//..//etc/passwd` dan dapatkan response bocor.
5. Selesai lab.

##### Referensi

<details>
<summary>9. Directory Traversal - Lab #3 File path traversal, traversal sequences stripped — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=_6ADm32rENs
Tujuan: Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi menghapus urutan traversal direktori dari nama file yang dimasukkan pengguna sebelum menggunakannya. Untuk menyelesaikan lab ini, kami mengambil isi file /etc/passwd.

</details>

<details>
<summary>10. Apa itu Directory Traversal? — Intigriti </summary>

Video: https://www.youtube.com/watch?v=17KYOIf5ZbU
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat beberapa strategi dasar untuk menguji masalah directory traversal.

</details>

<details>
<summary>11. Directory Traversal Exploting Non-Recursive Sanitization - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=n0M-nOEB6a8
Tujuan: Dalam video ini kita menjalankan serangan directory traversal dengan mengeksploitasi sanitasi non rekursif. Apa itu sanitasi non rekursif dan mengapa ini merupakan masalah keamanan yang potensial?, Kami menggunakan web security lab dari Burp Suite - "File path traversal, traversal sequences stripped non-recursively".

</details>

<details>
<summary>12. File path traversal, traversal sequences stripped non-recursively (Video solusi, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=bydjunJhZaE
Tujuan: Video ini menunjukkan solusi lab "File path traversal, traversal sequences stripped non-recursively" dari Web Security Academy (Portswigger)

</details>

</details>

### Hambatan umum dalam mengeksploitasi kerentanan Path Traversal — Lanjutan 2

Dalam beberapa konteks, seperti dalam jalur URL atau parameter `filename` dari permintaan `multipart/form-data`, server web dapat menghapus urutan traversal direktori sebelum mengirim masukan Anda ke aplikasi. Anda terkadang dapat melewati sanitasi jenis ini dengan mengenkode, atau bahkan melakukan double URL encoding, karakter `../`. Ini menghasilkan `%2e%2e%2f` dan `%252e%252e%252f` masing-masing. Enkode non standar yang berbeda, seperti `../%c0%af` atau `..%ef%bc%8f`, juga dapat bekerja.

Untuk pengguna Burp Suite Professional, Burp Intruder menyediakan daftar payload bawaan *Fuzzing - path traversal*. Ini berisi beberapa urutan traversal direktori yang dienkode yang dapat Anda coba.

#### Lab: File path traversal, traversal sequences stripped with superfluous URL-decode

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk. Aplikasi memblokir masukan yang berisi urutan traversal direktori. Kemudian ia melakukan URL-decode pada masukan sebelum menggunakannya.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.4</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.4 — Buka halaman lab file path traversal superfluous URL-decode](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-open-lab-page.png)
![Lab 0.4 — Riwayat Burp Proxy menunjukkan parameter filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-history-filename-1.jpg.png)
![Lab 0.4 — Respons gambar asli Repeater filename=1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-original-image-1.jpg.png)
![Lab 0.4 — Burp Decoder URL-encode garis miring sebagai %2f](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-decoder-slash-%2f.png)
![Lab 0.4 — Repeater ..%2f..%2f..%2fetc/passwd single encoded diblokir 400 No such file](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-single-encoded-blocked-no-such-file.png)
![Lab 0.4 — Burp Decoder double URL-encode garis miring sebagai %25%32%66](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-burp-decoder-double-encoded-%25%32%66.png)
![Lab 0.4 — Repeater ..%25%32%66..%25%32%66..%25%32%66etc/passwd double encoded bocorkan /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-repeater-double-encoded-etc-passwd-leaked.png)
![Lab 0.4 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.4-superfluous-url-decode/lab-0.4-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=1.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=../../../etc/passwd` dan dapatkan response tidak ada file
5. Coba enkode `/` sebagai URL `%2f` lalu enkode `%2f` lagi sebagai URL dengan hasil `%25%32%66`
6. Coba ubah `filename=..%25%32%66..%25%32%66..%25%32%66etc/passwd` dan dapatkan response bocor
7. Selesai lab.

##### Referensi

<details>
<summary>13. Directory Traversal - Lab #4 Path traversal sequences stripped w/ URL-decode — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=IldKjJLnRdA
Tujuan: Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi memblokir masukan yang berisi urutan traversal direktori. Kemudian ia melakukan URL-decode pada masukan sebelum menggunakannya. Untuk menyelesaikan lab ini, kami mengambil isi file /etc/passwd.

</details>

<details>
<summary>14. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat strategi lanjutan untuk menguji masalah directory traversal.

</details>

<details>
<summary>15. Directory Traversal Using Double URL Encoding to Bypass Security Mechanisms for a Directory Traversal Attack - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=nclJPOL3PXc
Tujuan: Dalam video ini kita menjawab pertanyaan 'apa itu double encoding'. Kemudian kita menggunakan double URL encoding untuk melewati mekanisme keamanan pada aplikasi web yang rentan guna menjalankan serangan directory traversal yang berhasil.

</details>

<details>
<summary>16. File path traversal, traversal sequences stripped with superfluous ...(Video solusi, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=7slk8nYGtY0
Tujuan: Video ini menunjukkan solusi lab "File path traversal, traversal sequences stripped with superfluous" dari Web Security Academy (Portswigger)

</details>

</details>

### Hambatan umum dalam mengeksploitasi kerentanan Path Traversal — Lanjutan 3

Aplikasi mungkin mengharuskan nama file yang dimasukkan pengguna untuk dimulai dengan folder dasar yang diharapkan, seperti `/var/www/images`. Dalam hal ini, mungkin untuk menyertakan folder dasar yang diikuti oleh urutan traversal yang sesuai. Contohnya: `filename=/var/www/images/../../../etc/passwd`.

#### Lab: File path traversal, validation of start of path

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk. Aplikasi mengirimkan jalur file lengkap melalui parameter permintaan, dan memvalidasi bahwa jalur yang dimulai dimulai dengan folder yang diharapkan.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.5</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.5 — Buka halaman lab file path traversal validation of start of path](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-open-lab-page.png)
![Lab 0.5 — Riwayat Burp Proxy menunjukkan parameter filename=/var/www/images/1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-burp-history-filename-var-www-images-1.jpg.png)
![Lab 0.5 — Respons gambar asli Repeater /var/www/images/1.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-repeater-original-image-var-www-images-1.jpg.png)
![Lab 0.5 — Repeater /var/www/images/../../../etc/passwd bocorkan isi /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-repeater-var-www-images-traversal-etc-passwd-leaked.png)
![Lab 0.5 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.5-start-of-path-validation/lab-0.5-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=/var/www/images/1.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=/var/www/images/../../../etc/passwd`
5. Selesai lab.

##### Referensi

<details>
<summary>17. Directory Traversal - Lab #5 File path traversal, validation of start of path — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=36gLJH6BdUk
Tujuan: Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi mengirimkan jalur file lengkap melalui parameter permintaan, dan memvalidasi bahwa jalur dimulai dengan folder yang diharapkan. Untuk menyelesaikan lab ini, kami mengambil isi file /etc/passwd.

</details>

<details>
<summary>18. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat strategi lanjutan untuk menguji masalah directory traversal.

</details>

<details>
<summary>19. Directory Traversal Attack With Root Path Validation Bypass - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=lB_GEPEb_iw
Tujuan: Dalam sesi ini kita menjalankan serangan directory traversal terhadap server yang melakukan validasi jalur dasar sederhana dengan memastikan root jalur file memenuhi kriteria tertentu. Kami akan melihat cara melewati mekanisme perlindungan ini dan menjalankan serangan directory traversal yang mengembalikan isi file etc/passwd.

</details>

<details>
<summary>20. File path traversal, validation of start of path ...(Video solusi, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=9ym9W88oS7w
Tujuan: Video ini menunjukkan solusi lab "File path traversal, validation of start of path" dari Web Security Academy (Portswigger)

</details>

</details>

### Hambatan umum dalam mengeksploitasi kerentanan Path Traversal — Lanjutan 4

Aplikasi mungkin mengharuskan nama file yang dimasukkan pengguna untuk diakhiri dengan ekstensi file yang diharapkan, seperti `.png`. Dalam hal ini, mungkin untuk menggunakan null byte untuk secara efektif mengakhiri jalur file sebelum ekstensi yang diharapkan. Contohnya: `filename=../../../etc/passwd%00.png`.

#### Lab: File path traversal, validation of file extension with null bytes bypass

Lab ini berisi kerentanan path traversal dalam tampilan gambar produk. Aplikasi memvalidasi bahwa nama file yang dimasukkan diakhiri dengan ekstensi file yang diharapkan.

<details>
<summary>Rincian lab, screenshot & walkthrough 0.6</summary>

Untuk menyelesaikan lab ini, ambil isi file `/etc/passwd`.

**Screenshots:**

![Lab 0.6 — Buka halaman lab file path traversal null byte bypass](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-open-lab-page.png)
![Lab 0.6 — Riwayat Burp Proxy menunjukkan parameter filename=2.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-burp-history-filename-2.jpg.png)
![Lab 0.6 — Respons gambar asli Repeater filename=2.jpg](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-repeater-original-image-2.jpg.png)
![Lab 0.6 — Repeater filename=../../../etc/passwd%00.png bocorkan isi /etc/passwd](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-repeater-null-byte-etc-passwd-leaked.png)
![Lab 0.6 — Selamat lab selesai](https://raw.githubusercontent.com/iMoon07/Penjelajah-CyberSecurity/main/Port-Swigger/Web-Security-Academy/Path-Traversal/images/images/lab-0.6-null-byte-bypass/lab-0.6-congratulations-solved.png)

##### Tutorial

1. Refresh url web
2. Kumpulkan dan cari parameter `filename=2.jpg`
3. Kirim ke repeater
4. Coba ubah `filename=../../../etc/passwd%00.png`
5. Selesai lab.

##### Referensi

<details>
<summary>21. Directory Traversal - Lab #6 Validation of file extension with null byte bypass — Rana Khalil </summary>

Video: https://www.youtube.com/watch?v=szfkxDCUgOw
Tujuan: Lab ini berisi kerentanan file path traversal dalam tampilan gambar produk. Aplikasi memvalidasi bahwa nama file yang dimasukkan diakhiri dengan ekstensi file yang diharapkan. Untuk menyelesaikan lab ini, ambil isi file /etc/passwd.

</details>

<details>
<summary>22. Advanced Directory Traversal Techniques! — Intigriti </summary>

Video: https://www.youtube.com/watch?v=nvITajiF3rs
Tujuan: Pelajari tentang kerentanan Directory Traversal. Dalam video ini, kita akan melihat strategi lanjutan untuk menguji masalah directory traversal.

</details>

<details>
<summary>23. Directory Traversal Attack Using Null Byte Injection Security Bypass - Simple Case by z3nsh3ll</summary>

Video: https://www.youtube.com/watch?v=HqsmzPMAPc8
Tujuan: Dalam sesi ini kita menjalankan serangan directory traversal pada server yang menjalankan validasi ekstensi file dasar pada nama file yang disediakan.

</details>

<details>
<summary>24. File path traversal, validation of file extension with null byte bypass(Video solusi, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=vFkrWxsWnoY
Tujuan: Video ini menunjukkan solusi lab "File path traversal, validation of file extension with null byte bypass" dari Web Security Academy (Portswigger)

</details>

</details>

## Cara mencegah serangan Path Traversal

Cara paling efektif untuk mencegah kerentanan path traversal adalah dengan tidak mengirimkan masukan yang dimasukkan pengguna ke API sistem file secara keseluruhan. Banyak fungsi aplikasi yang melakukan ini dapat ditulis ulang untuk memberikan perilaku yang sama dengan cara yang lebih aman.

Jika Anda tidak dapat menghindari mengirimkan masukan yang dimasukkan pengguna ke API sistem file, kami merekomendasikan penggunaan dua lapis pertahanan untuk mencegah serangan:

- Validasi masukan pengguna sebelum memprosesnya. Ideally, bandingkan masukan pengguna dengan daftar putih nilai yang diizinkan. Jika itu tidak memungkinkan, verifikasi bahwa masukan hanya berisi konten yang diizinkan, seperti karakter alfanumerik saja.
- Setelah memvalidasi masukan yang disediakan, tambahkan masukan ke direktori dasar dan gunakan API sistem file platform untuk mengkanonisasi jalur. Verifikasi bahwa jalur yang dikanonkan dimulai dengan direktori dasar yang diharapkan.

Berikut adalah contoh kode Java sederhana untuk memvalidasi jalur kanonik file berdasarkan masukan pengguna:

```java
File file = new File(BASE_DIRECTORY, userInput);
if (file.getCanonicalPath().startsWith(BASE_DIRECTORY)) {
    // process file
}
```

## Selamat! Anda telah menyelesaikan Path Traversal.

**Path Traversal**

Jalur pembelajaran ini memperkenalkan kerentanan Path Traversal, yang juga dikenal sebagai Directory Traversal. Anda telah mempelajari cara mengidentifikasi dan mengeksploitasi kerentanan Path Traversal untuk mengakses file dan direktori di luar direktori aplikasi yang seharusnya, melewati pembatasan keamanan, serta memahami teknik penting untuk mengamankan aplikasi dari serangan Path Traversal.

[PortSwigger – Jalur Pembelajaran Path Traversal](https://portswigger.net/web-security/file-path-traversal)

**Status:** Selesai ✓
