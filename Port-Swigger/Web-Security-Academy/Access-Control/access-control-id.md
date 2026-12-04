# Access Control — PortSwigger Web Security Academy

[🇬🇧 Read in English](access-control-en.md)

﷽

## Apa itu access control?

![access-control](images/overview/access-control.png)

Apa itu access control?
Access control adalah penerapan batasan atas siapa atau apa yang berwenang melakukan aksi atau mengakses sumber daya. Dalam konteks aplikasi web, access control bergantung pada autentikasi dan manajemen sesi:

- **Autentikasi** memastikan pengguna adalah orang yang mengklaim dirinya.
- **Manajemen sesi** mengidentifikasi request HTTP berikutnya yang dibuat oleh pengguna yang sama.
- **Access control** menentukan apakah pengguna diizinkan melakukan aksi yang sedang dia coba lakukan.

Broken access control umum terjadi dan seringkali menimbulkan kerentanan keamanan yang kritis. Desain dan manajemen access control adalah masalah yang kompleks dan dinamis, yang menerapkan batasan bisnis, organisasi, dan hukum ke sebuah implementasi teknis. Keputusan desain access control harus dibuat oleh manusia, sehingga potensi kesalahan tinggi.

### Model keamanan access control

Di bagian ini kami menjelaskan apa itu model keamanan access control dan membahas model-model yang paling umum ditemui.

### Apa itu model keamanan access control?

Model keamanan access control adalah definisi formal dari seperangkat aturan access control yang independen dari teknologi atau platform implementasi. Model keamanan access control diimplementasikan di dalam sistem operasi, jaringan, sistem manajemen basis data, serta perangkat lunak back office, aplikasi, dan server web. Berbagai model keamanan access control telah dirancang selama bertahun-tahun untuk mencocokkan kebijakan access control dengan aturan bisnis atau organisasi serta perubahan teknologi.

### Programmatic access control

Dengan programmatic access control, sebuah matriks hak istimewa pengguna disimpan di basis data dan access control diterapkan secara programatik dengan merujuk ke matriks ini. Pendekatan ini dapat mencakup role atau grup atau pengguna individual, koleksi atau workflow proses, dan bisa sangat granular.

### Discretionary access control (DAC)

Dengan discretionary access control, akses ke sumber daya atau fungsi dibatasi berdasarkan pengguna atau kelompok pengguna. Pemilik sumber daya atau fungsi memiliki kemampuan untuk menetapkan atau mendelegasikan izin akses ke pengguna. Model ini sangat granular dengan hak akses yang didefinisikan ke sumber daya atau fungsi individual dan pengguna. Akibatnya model ini bisa menjadi sangat kompleks untuk dirancang dan dikelola.

### Mandatory access control (MAC)

Mandatory access control adalah sistem access control yang dikendalikan secara terpusat, di mana akses ke suatu objek (file atau sumber daya lain) oleh suatu subjek dibatasi. Secara signifikan, berbeda dengan DAC, pengguna dan pemilik sumber daya tidak memiliki kemampuan untuk mendelegasikan atau memodifikasi hak akses atas sumber daya mereka. Model ini sering dikaitkan dengan sistem berbasis clearance militer.

### Role-based access control (RBAC)

Dengan role-based access control, role bernama didefinisikan yang kepadanya hak istimewa access control ditetapkan. Pengguna kemudian ditetapkan ke satu atau beberapa role. RBAC memberikan manajemen yang lebih baik dibanding model access control lain, dan jika dirancang dengan benar, cukup granular untuk memberikan access control yang dapat dikelola di aplikasi kompleks. Contohnya, purchase clerk mungkin didefinisikan sebagai role dengan izin akses untuk sebagian tugas purchase clerk. RBAC paling efektif ketika ada cukup role untuk menerapkan access control dengan benar, tetapi tidak terlalu banyak sampai membuat model terlalu kompleks dan sulit dikelola.

### Vertical access controls

Vertical access controls adalah mekanisme yang membatasi akses ke fungsi sensitif hanya untuk tipe pengguna tertentu.

Dengan vertical access controls, tipe pengguna berbeda memiliki akses ke fungsi aplikasi yang berbeda. Contohnya, administrator mungkin bisa memodifikasi atau menghapus akun pengguna mana pun, sedangkan pengguna biasa tidak punya akses ke aksi tersebut. Vertical access controls bisa jadi implementasi yang lebih halus dari model keamanan yang dirancang untuk menegakkan kebijakan bisnis seperti separation of duties dan least privilege.

### Horizontal access controls

Horizontal access controls adalah mekanisme yang membatasi akses ke sumber daya hanya untuk pengguna tertentu.

Dengan horizontal access controls, pengguna berbeda memiliki akses ke sebagian sumber daya dari tipe yang sama. Contohnya, aplikasi perbankan akan mengizinkan pengguna melihat transaksi dan melakukan pembayaran dari akun mereka sendiri, tetapi bukan akun pengguna lain.

### Context-dependent access controls

Context-dependent access control membatasi akses ke fungsi dan sumber daya berdasarkan keadaan aplikasi atau interaksi pengguna dengannya.

Context-dependent access controls mencegah pengguna melakukan aksi dalam urutan yang salah. Contohnya, situs ritel mungkin mencegah pengguna memodifikasi isi keranjang belanja mereka setelah mereka melakukan pembayaran.

## Contoh broken access controls

Kerentanan broken access control ada ketika pengguna bisa mengakses sumber daya atau melakukan aksi yang seharusnya tidak bisa mereka lakukan.

### Vertical privilege escalation

Jika pengguna bisa mendapatkan akses ke fungsi yang tidak diizinkan untuk mereka akses, maka ini adalah vertical privilege escalation. Contohnya, jika pengguna non-administratif bisa mendapatkan akses ke halaman admin di mana mereka bisa menghapus akun pengguna, maka ini adalah vertical privilege escalation.

#### Unprotected functionality

Pada tingkat paling dasar, vertical privilege escalation muncul ketika aplikasi tidak menerapkan perlindungan apa pun untuk fungsi sensitif. Contohnya, fungsi administratif mungkin ditautkan dari halaman sambutan administrator tetapi tidak dari halaman sambutan pengguna. Namun, pengguna mungkin bisa mengakses fungsi administratif dengan menjelajah ke URL admin yang relevan.

Contohnya, sebuah situs mungkin menempatkan fungsi sensitif di URL berikut:

```
https://insecure-website.com/admin
```
Ini mungkin bisa diakses oleh pengguna mana pun, bukan hanya pengguna administratif yang punya tautan ke fungsi itu di antarmuka pengguna mereka. Dalam beberapa kasus, URL administratif mungkin diungkap di lokasi lain, seperti file `robots.txt`:

```
https://insecure-website.com/robots.txt
```
Bahkan jika URL tidak diungkap di mana pun, penyerang mungkin bisa memakai wordlist untuk brute-force lokasi fungsi sensitif.

##### Lab: Unprotected admin functionality

Lab ini punya admin panel yang tidak terlindungi.

<details>
<summary>Lab details, screenshots & walkthrough 0.1</summary>

Selesaikan lab dengan menghapus pengguna `carlos`.

**Screenshots:**

![Halaman lab — Unprotected admin functionality (belum solved)](images/lab-0.1-unprotected-admin-functionality/01-lab-page.png)

![Burp HTTP history — GET /robots.txt](images/lab-0.1-unprotected-admin-functionality/02-burp-proxy.png)

![Burp Repeater — robots.txt membocorkan /administrator-panel](images/lab-0.1-unprotected-admin-functionality/03-burp-robots.png)

![Burp Repeater — GET /administrator-panel menampilkan Users](images/lab-0.1-unprotected-admin-functionality/04-burp-admin-panel.png)

![Burp Repeater — GET /administrator-panel/delete?username=carlos](images/lab-0.1-unprotected-admin-functionality/05-burp-delete.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.1-unprotected-admin-functionality/06-solved.png)

##### Tutorial

1. Buka robots.txt
2. Lihat respons dan dapatkan administrator-panel
3. Buka panel, coba hapus pengguna `carlos`
4. Berhasil, lab solved

##### Reference

<details>
<summary>1. Broken Access Control - Lab #1 Unprotected admin functionality — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=qJ8mtm_G40E
Purpose: Lab ini punya admin panel yang tidak terlindungi. Untuk menyelesaikan lab, kami mengeksploitasi kerentanan access control untuk mengakses admin panel dan menghapus pengguna carlos.

</details>

<details>
<summary>2. Portswigger - Access Control - Lab #1 Unprotected admin functionality — Popo Hack</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=XF-SNuSyVNo
Purpose: Halo Hackers, di video Unprotected admin functionality ini kamu akan melihat cara mengeksploitasi, menemukan, dan mencari informasi sensitif berdasarkan alur logika aplikasi untuk bocor yang berpotensi jadi serangan dari Burp Suite di lab dari Web Security Academy powered by Portswigger.

</details>

</details>

#### Unprotected functionality - Lanjutan

Dalam beberapa kasus, fungsi sensitif disembunyikan dengan memberinya URL yang kurang dapat diprediksi. Ini contoh dari yang disebut "security by obscurity". Namun, menyembunyikan fungsi sensitif tidak memberikan access control yang efektif karena pengguna mungkin menemukan URL yang diobfuskasi itu dengan berbagai cara.

Bayangkan aplikasi yang menempatkan fungsi administratif di URL berikut:

```
https://insecure-website.com/administrator-panel-yb556
```
Ini mungkin tidak langsung bisa ditebak penyerang. Namun, aplikasi mungkin tetap membocorkan URL itu ke pengguna. URL mungkin diungkap di JavaScript yang membangun antarmuka pengguna berdasarkan role pengguna:

```html
<script>
	var isAdmin = false;
	if (isAdmin) {
		...
		var adminPanelTag = document.createElement('a');
		adminPanelTag.setAttribute('href', 'https://insecure-website.com/administrator-panel-yb556');
		adminPanelTag.innerText = 'Admin panel';
		...
	}
</script>
```
Script ini menambahkan tautan ke UI pengguna jika mereka admin. Namun, script yang berisi URL itu terlihat oleh semua pengguna terlepas dari role mereka.

##### Lab: Unprotected admin functionality with unpredictable URL

Lab ini punya admin panel yang tidak terlindungi. Lokasinya tidak dapat diprediksi, tetapi lokasinya diungkap di suatu tempat dalam aplikasi.

<details>
<summary>Lab details, screenshots & walkthrough 0.2</summary>

Selesaikan lab dengan mengakses admin panel, lalu menggunakannya untuk menghapus pengguna `carlos`.

**Screenshots:**

![Halaman lab — admin panel dengan URL tak dapat diprediksi](images/lab-0.2-unprotected-admin-unpredictable-url/01-lab-page.png)

![View source — JS membocorkan URL admin panel (var isAdmin)](images/lab-0.2-unprotected-admin-unpredictable-url/02-js-source.png)

![Admin panel — Users wiener & carlos](images/lab-0.2-unprotected-admin-unpredictable-url/03-admin-panel.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.2-unprotected-admin-unpredictable-url/04-solved.png)

##### Tutorial

1. Buka /login, lihat source code
2. Lihat kode javascript

```javascript
<!--LAB_HEADER_END-->
        <div theme="">
            <section class="maincontainer">
                <div class="container is-page">
                    <header class="navigation-header">
                        <section class="top-links">
                            <a href=/>Home</a><p>|</p>
                            <script>
var isAdmin = false;
if (isAdmin) {
   var topLinksTag = document.getElementsByClassName("top-links")[0];
   var adminPanelTag = document.createElement('a');
   adminPanelTag.setAttribute('href', '/admin-jufne8');
   adminPanelTag.innerText = 'Admin panel';
   topLinksTag.append(adminPanelTag);
   var pTag = document.createElement('p');
   pTag.innerText = '|';
   topLinksTag.appendChild(pTag);
}
</script>
```
3. Buka /admin-*

##### Reference

<details>
<summary>3. Broken Access Control - Lab#2 Unprotected admin functionality with unpredictable URL | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=7Jve11VySNU
Purpose: Lab ini punya admin panel yang tidak terlindungi. Lokasinya tidak dapat diprediksi, tetapi lokasinya diungkap di suatu tempat dalam aplikasi. Untuk menyelesaikan lab, kami mengakses admin panel dan menggunakannya untuk menghapus pengguna carlos.

</details>

<details>
<summary>4. Unprotected admin functionality with unpredictable URL — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=mml8SlN2Or4
Purpose: Video ini menunjukkan solusi lab "Unprotected admin functionality with unpredictable URL" dari Web Security Academy (Portswigger)

</details>

</details>

#### Parameter-based access control methods

Sebagian aplikasi menentukan hak akses atau role pengguna saat login, lalu menyimpan informasi itu di lokasi yang dapat dikontrol pengguna.

Ini bisa berupa:

- Hidden field.
- Cookie.
- Parameter query string yang telah ditetapkan.

Aplikasi membuat keputusan access control berdasarkan nilai yang dikirim. Contohnya:

```
https://insecure-website.com/login/home.jsp?admin=true
https://insecure-website.com/login/home.jsp?role=1
```
Pendekatan ini tidak aman karena pengguna bisa memodifikasi nilai dan mengakses fungsi yang tidak berwenang mereka akses, seperti fungsi administratif.

##### Lab: User role controlled by request parameter

Lab ini punya admin panel di /admin, yang mengidentifikasi administrator memakai cookie yang bisa dipalsukan.

<details>
<summary>Lab details, screenshots & walkthrough 0.3</summary>

Selesaikan lab dengan mengakses admin panel dan menggunakannya untuk menghapus pengguna `carlos`.

Kamu bisa login ke akun sendiri memakai kredensial berikut:
`wiener:peter`

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.3-user-role-request-parameter/01-login.png)

![Burp HTTP history — my-account dengan cookie Admin=false](images/lab-0.3-user-role-request-parameter/02-burp-proxy.png)

![GET /admin dengan Admin=false — 'Admin interface only available'](images/lab-0.3-user-role-request-parameter/03-admin-denied.png)

![Burp Repeater — ubah cookie jadi Admin=true](images/lab-0.3-user-role-request-parameter/04-burp-repeater.png)

![Burp Repeater — kirim ulang request dengan Admin=true](images/lab-0.3-user-role-request-parameter/05-burp-repeater-2.png)

![Burp — dialog 'Show response in browser'](images/lab-0.3-user-role-request-parameter/06-response-browser.png)

![Browser — 'Admin interface only available if logged in as an administrator'](images/lab-0.3-user-role-request-parameter/07-admin-denied-2.png)

![Admin panel — GET /admin 200, daftar Users](images/lab-0.3-user-role-request-parameter/08-admin-panel.png)

![Percobaan hapus carlos — Admin=false 401](images/lab-0.3-user-role-request-parameter/09-burp-request.png)

![Lab solved — hapus carlos dengan Admin=true](images/lab-0.3-user-role-request-parameter/10-solved.png)

##### Tutorial

1. Login sebagai `wiener:peter`
2. Coba lihat parameter `admin=false`
3. Ubah nilai jadi `admin=true`
4. Buka admin panel
5. Hapus pengguna `carlos`
6. Berhasil, lab solved

##### Reference

<details>
<summary>5. Broken Access Control - Lab #3 User role controlled by request parameter — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=e_jsPdEeSto
Purpose: Lab ini punya admin panel di /admin, yang mengidentifikasi administrator memakai cookie yang bisa dipalsukan. Untuk menyelesaikan lab, kami mengakses admin panel dan menggunakannya untuk menghapus pengguna carlos.

</details>

</details>

##### Lab: User role can be modified in user profile

Lab ini punya admin panel di `/admin`. Hanya bisa diakses pengguna yang login dengan `roleid` 2.

<details>
<summary>Lab details, screenshots & walkthrough 0.4</summary>

Selesaikan lab dengan mengakses admin panel dan menggunakannya untuk menghapus pengguna `carlos`.
Kamu bisa login ke akun sendiri memakai kredensial berikut:
`wiener:peter`

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.4-user-role-modifiable-profile/01-login.png)

![Burp HTTP history — GET /admin mengembalikan 401](images/lab-0.4-user-role-modifiable-profile/02-burp-proxy.png)

![Burp HTTP history — alur login & my-account](images/lab-0.4-user-role-modifiable-profile/03-burp-history.png)

![Burp Repeater — POST /my-account/change-email dengan roleid:1](images/lab-0.4-user-role-modifiable-profile/04-change-email.png)

![Admin panel — Users wiener & carlos](images/lab-0.4-user-role-modifiable-profile/05-admin-panel.png)

![Lab solved — 'User deleted successfully!'](images/lab-0.4-user-role-modifiable-profile/06-solved.png)

![Burp Repeater — change-email dengan roleid:2 (privilege escalation)](images/lab-0.4-user-role-modifiable-profile/07-burp-request.png)

##### Tutorial

1. Login sebagai `wiener:peter`
2. Coba cari my-account
3. Ubah email untuk melihat parameter
4. Coba buka parameter json di profil my-account
5. Lihat respons dan tambahkan `roleId=1` lalu ubah roleId administratif jadi `roleId=2`
6. Buka admin panel
7. Hapus pengguna carlos
8. Berhasil, lab solved

##### Reference

<details>
<summary>6. Broken Access Control - Lab #4 User role can be modified in user profile — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=jjfe7WRN76o
Purpose: Lab ini punya admin panel di /admin. Hanya bisa diakses pengguna yang login dengan roleid 2. Untuk menyelesaikan lab, kami mengakses admin panel dan menggunakannya untuk menghapus pengguna carlos.

</details>

<details>
<summary>7. User role can be modified in user profile — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=4AXJpx7F9YY
Purpose: Video ini menunjukkan solusi lab "User role can be modified in user profile" dari Web Security Academy (Portswigger)

</details>

</details>

#### Broken access control resulting from platform misconfiguration

Sebagian aplikasi menerapkan access control di layer platform. Mereka melakukannya dengan membatasi akses ke URL dan metode HTTP tertentu berdasarkan role pengguna. Contohnya, aplikasi mungkin mengonfigurasi aturan sebagai berikut:

```
DENY: POST, /admin/deleteUser, managers
```
Aturan ini menolak akses ke metode `POST` pada URL `/admin/deleteUser`, untuk pengguna di grup managers. Berbagai hal bisa salah dalam situasi ini, yang mengarah ke bypass access control.

Sebagian framework aplikasi mendukung berbagai header HTTP non-standar yang bisa dipakai untuk menimpa URL di request asli, seperti `X-Original-URL` dan `X-Rewrite-URL`. Jika situs memakai kontrol front-end yang ketat untuk membatasi akses berdasarkan URL, tetapi aplikasi mengizinkan URL ditimpa via header request, maka mungkin bisa melewati access control memakai request seperti berikut:

```
POST / HTTP/1.1
X-Original-URL: /admin/deleteUser
```
##### Lab: URL-based access control can be circumvented

Situs ini punya admin panel tanpa autentikasi di `/admin`, tetapi sistem front-end dikonfigurasi untuk memblokir akses eksternal ke path itu. Namun, aplikasi back-end dibangun di atas framework yang mendukung header `X-Original-URL`.

<details>
<summary>Lab details, screenshots & walkthrough 0.5</summary>

Untuk menyelesaikan lab, akses admin panel dan hapus pengguna `carlos`.

**Screenshots:**

![Burp Repeater — bypass X-Original-URL: /admin](images/lab-0.5-url-based-access-control-bypass/01-burp-repeater.png)

![Body respons — 'access denied'](images/lab-0.5-url-based-access-control-bypass/02-access-denied.png)

![Body respons — 'access denied' (ulangan)](images/lab-0.5-url-based-access-control-bypass/03-access-denied-2.png)

![Admin panel — Users wiener & carlos (bypass berhasil)](images/lab-0.5-url-based-access-control-bypass/04-admin-panel.png)

![Lab solved — 'Congratulations, you solved the lab!'](images/lab-0.5-url-based-access-control-bypass/05-solved.png)

##### Tutorial

1. Buka admin panel
2. Pasang `X-Original-Url: /admin`
3. Jika berhasil, coba hapus pengguna `carlos`.

```
GET /?username=carlos
X-Original-Url: /admin/delete
```
4. Pengguna berhasil dihapus
5. Berhasil, lab solved.

##### Reference

<details>
<summary>7. Broken Access Control - Lab #5 URL-based access control can be circumvented — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=AwvQrdE1Wtc
Purpose: Di video ini, kami membahas Lab #5 pada modul Access Control Vulnerabilities dari Web Security Academy. Situs ini punya admin panel tanpa autentikasi di /admin, tetapi sistem front-end dikonfigurasi untuk memblokir akses eksternal ke path itu. Namun, aplikasi back-end dibangun di atas framework yang mendukung header X-Original-URL. Untuk menyelesaikan lab, kami mengakses admin panel dan menghapus pengguna carlos.

</details>

<details>
<summary>8. URL based access control can be circumvented — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=Rj0B12Vsh_E
Purpose: Video ini menunjukkan solusi lab "URL based access control can be circumvented" dari Web Security Academy (Portswigger)

</details>

</details>

##### Lab: Method-based access control can be circumvented

Lab ini menerapkan access control yang sebagian berdasarkan metode HTTP request. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial `administrator:admin`.

<details>
<summary>Lab details, screenshots & walkthrough 0.6</summary>

Untuk menyelesaikan lab, login memakai kredensial `wiener:peter` dan eksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

**Screenshots:**

![Halaman login — login sebagai administrator](images/lab-0.6-method-based-access-control-bypass/01-login-administrator.png)

![My Account — administrator login](images/lab-0.6-method-based-access-control-bypass/02-account-administrator.png)

![Burp HTTP history — GET /admin & POST /admin-roles](images/lab-0.6-method-based-access-control-bypass/03-burp-proxy.png)

![Halaman login — login sebagai wiener](images/lab-0.6-method-based-access-control-bypass/04-login-wiener.png)

![My Account — wiener dengan cookie sesi](images/lab-0.6-method-based-access-control-bypass/05-account-wiener.png)

![Burp Repeater — request POST /admin-roles](images/lab-0.6-method-based-access-control-bypass/06-burp-repeater.png)

![Burp Repeater — GET /admin-roles?username=wiener&action=upgrade → 302](images/lab-0.6-method-based-access-control-bypass/07-burp-upgrade.png)

![Lab solved — wiener dipromosikan jadi admin (My Account)](images/lab-0.6-method-based-access-control-bypass/08-solved.png)

![Lab solved — admin panel bisa diakses](images/lab-0.6-method-based-access-control-bypass/09-solved-admin-panel.png)

##### Tutorial

1. Login sebagai administrator
2. Coba upgrade user carlos dan kirim ke repeater
3. Logout lalu login sebagai user kedua wiener
4. Ambil session cookie wiener
5. Coba ubah metode `/admin/roles?username=wiener&action=upgrade`
6. Kirim request dan dapat sukses mengubah wiener jadi role admin
7. Berhasil, lab solved

##### Reference

<details>
<summary>9. Broken Access Control - Lab #6 Method-based access control can be circumvented — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=0mWVYM_dqIg
Purpose: Di video ini, kami membahas Lab #6 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini menerapkan access control yang sebagian berdasarkan metode HTTP request. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial administrator:admin. Untuk menyelesaikan lab, kami login memakai kredensial wiener:peter dan mengeksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

</details>

<details>
<summary>10. Method based access control can be circumvented — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=H_xREdOq1yk
Purpose: Video ini menunjukkan solusi lab "Method based access control can be circumvented" dari Web Security Academy (Portswigger)

</details>

</details>

#### Broken access control resulting from URL-matching discrepancies

Situs bisa berbeda dalam seberapa ketat mereka mencocokkan path request masuk ke endpoint yang didefinisikan. Contohnya, mereka mungkin mentoleransi kapitalisasi tidak konsisten, jadi request ke `/ADMIN/DELETEUSER` masih dipetakan ke endpoint `/admin/deleteUser`. Jika mekanisme access control kurang toleran, ia mungkin menganggap keduanya sebagai dua endpoint berbeda dan gagal menerapkan pembatasan yang benar.

Discrepancy serupa bisa muncul jika developer memakai framework Spring dan mengaktifkan opsi `useSuffixPatternMatch`. Ini memungkinkan path dengan ekstensi file arbitrer dipetakan ke endpoint setara tanpa ekstensi. Artinya, request ke `/admin/deleteUser.anything` masih cocok dengan pola `/admin/deleteUser`. Sebelum Spring 5.3, opsi ini aktif secara default.

Di sistem lain, kamu mungkin menemui discrepancy apakah `/admin/deleteUser` dan `/admin/deleteUser/` diperlakukan sebagai endpoint berbeda. Dalam kasus ini, kamu mungkin bisa melewati access control dengan menambahkan trailing slash di path.

### Horizontal privilege escalation

Horizontal privilege escalation terjadi jika pengguna bisa mendapatkan akses ke sumber daya milik pengguna lain, bukan sumber daya mereka sendiri dari tipe itu. Contohnya, jika karyawan bisa mengakses catatan karyawan lain serta catatannya sendiri, maka ini horizontal privilege escalation.

Serangan horizontal privilege escalation mungkin memakai metode eksploitasi serupa dengan vertical privilege escalation. Contohnya, pengguna mungkin mengakses halaman akun sendiri memakai URL berikut:

```
https://insecure-website.com/myaccount?id=123
```
Jika penyerang memodifikasi nilai parameter `id` ke milik pengguna lain, mereka mungkin mendapat akses ke halaman akun pengguna lain, beserta data dan fungsi terkait.

> Catatan: Ini contoh kerentanan insecure direct object reference (IDOR).

##### Lab: User ID controlled by request parameter

Lab ini punya kerentanan horizontal privilege escalation di halaman akun pengguna. Untuk menyelesaikan lab, dapatkan API key pengguna `carlos` dan kirim sebagai solusi. Kamu bisa login ke akun sendiri memakai kredensial: `wiener:peter`.

<details>
<summary>Lab details, screenshots & walkthrough 0.7</summary>

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.7-user-id-request-parameter/01-login.png)
![My Account — API key wiener sendiri (baseline)](images/lab-0.7-user-id-request-parameter/02-my-account-wiener.png)
![Burp Repeater — GET /my-account?id=carlos mengembalikan carlos](images/lab-0.7-user-id-request-parameter/03-burp-idor.png)
![My Account — halaman akun wiener (form email)](images/lab-0.7-user-id-request-parameter/04-my-account.png)
![Lab solved — API key carlos didapat](images/lab-0.7-user-id-request-parameter/05-solved.png)

##### Tutorial

1. Login sebagai wiener
2. Kirim request my-account wiener ke repeater
3. Ubah parameter id jadi user carlos
4. Kirim API key carlos
5. Berhasil, lab solved

##### Reference

<details>
<summary>11. Broken Access Control - Lab #7 User ID controlled by request parameter — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=-VaKuNDMkR8
Purpose: Di video ini, kami membahas Lab #7 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini punya kerentanan horizontal privilege escalation di halaman akun pengguna. Untuk menyelesaikan lab, kami mendapatkan API key pengguna carlos dan mengirimnya sebagai solusi.

</details>

<details>
<summary>12. User ID controlled by request parameter — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=pv5PfMbe_7k
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter" dari Web Security Academy (Portswigger)

</details>

</details>

### Horizontal privilege escalation - Continued 1

Dalam sebagian aplikasi, parameter yang bisa dieksploitasi tidak punya nilai yang dapat diprediksi. Contohnya, alih-alih angka yang bertambah, aplikasi mungkin memakai globally unique identifier (GUID) untuk mengidentifikasi pengguna. Ini bisa mencegah penyerang menebak atau memprediksi identifier pengguna lain. Namun, GUID milik pengguna lain mungkin diungkap di tempat lain dalam aplikasi di mana pengguna direferensikan, seperti pesan atau ulasan pengguna.

##### Lab: User ID controlled by request parameter, with unpredictable user IDs

Lab ini punya kerentanan horizontal privilege escalation di halaman akun pengguna, tetapi mengidentifikasi pengguna dengan GUID.

<details>
<summary>Lab details, screenshots & walkthrough 0.8</summary>

Untuk menyelesaikan lab, temukan GUID untuk `carlos`, lalu kirim API key-nya sebagai solusi.

Kamu bisa login ke akun sendiri memakai kredensial: `wiener:peter`.

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.8-user-id-unpredictable/01-login.png)
![My Account — API key wiener (baseline)](images/lab-0.8-user-id-unpredictable/02-my-account-wiener.png)
![Postingan blog — cari post carlos](images/lab-0.8-user-id-unpredictable/03-blog-post.png)
![Blog — cari GUID carlos](images/lab-0.8-user-id-unpredictable/04-blog-search-carlos.png)
![Burp HTTP history — GET /blogs?userId=<GUID carlos>](images/lab-0.8-user-id-unpredictable/05-burp-blogs.png)
![Burp HTTP history — GET /my-account?id=<GUID wiener>](images/lab-0.8-user-id-unpredictable/06-burp-myaccount.png)
![Burp Repeater — my-account dengan GUID wiener](images/lab-0.8-user-id-unpredictable/07-burp-repeater-wiener.png)
![Burp Repeater — my-account dengan GUID carlos mengembalikan API key carlos](images/lab-0.8-user-id-unpredictable/08-burp-repeater-carlos.png)
![My Account — kirim API key carlos (field Answer)](images/lab-0.8-user-id-unpredictable/09-submit-solution.png)
![Lab solved — my-account setelah submit](images/lab-0.8-user-id-unpredictable/10-solved.png)

##### Tutorial

1. Login sebagai wiener
2. Cari blog post atas nama carlos
3. Cek dan copy GUID carlos
4. Kirim ke repeater my-account wiener dan ubah GUID jadi carlos
5. Berhasil dapat perbedaan API key
6. Copy API key carlos dan submit
7. Berhasil, lab solved

##### Reference

<details>
<summary>13. Broken Access Control - Lab #8 UID controlled by parameter, with unpredictable UIDs — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=aaIfsH-fP5c
Purpose: Di video ini, kami membahas Lab #8 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini punya kerentanan horizontal privilege escalation di halaman akun pengguna, tetapi mengidentifikasi pengguna dengan GUID. Untuk menyelesaikan lab, kami mencari GUID untuk carlos, lalu mengirim API key-nya sebagai solusi.

</details>

<details>
<summary>14. User ID controlled by request parameter, with unpredictable user IDs — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=KMM4VkXVdjw
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter, with unpredictable user IDs" dari Web Security Academy (Portswigger)

</details>

</details>

### Horizontal privilege escalation - Continued 2

Dalam beberapa kasus, aplikasi mendeteksi ketika pengguna tidak diizinkan mengakses sumber daya, dan mengembalikan redirect ke halaman login. Namun, respons yang berisi redirect itu mungkin masih menyertakan sebagian data sensitif milik pengguna yang ditarget, sehingga serangan tetap berhasil.

##### Lab: User ID controlled by request parameter with data leakage in redirect

Lab ini mengandung kerentanan access control di mana informasi sensitif bocor di body respons redirect.

<details>
<summary>Lab details, screenshots & walkthrough 0.9</summary>

Untuk menyelesaikan lab, dapatkan API key pengguna `carlos` dan kirim sebagai solusi.

Kamu bisa login ke akun sendiri memakai kredensial: `wiener:peter`.

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.9-user-id-data-leak-redirect/01-login.png)

![My Account — API key wiener (baseline)](images/lab-0.9-user-id-data-leak-redirect/02-my-account-wiener.png)

![Burp HTTP history — login & my-account](images/lab-0.9-user-id-data-leak-redirect/03-burp-proxy.png)

![Burp Repeater — GET /my-account?id=carlos membocorkan data di redirect](images/lab-0.9-user-id-data-leak-redirect/04-burp-idor-redirect.png)

![My Account — kirim API key carlos (field Answer)](images/lab-0.9-user-id-data-leak-redirect/05-submit-solution.png)

![Lab solved — my-account setelah submit](images/lab-0.9-user-id-data-leak-redirect/06-solved.png)

##### Tutorial

1. Login sebagai wiener
2. Kirim request `/my-account?id=wiener` ke repeater
3. Ubah jadi `/my-account?id=carlos`
4. Copy API key yang bocor di body redirect dan submit
5. Berhasil, lab solved

##### Reference

<details>
<summary>15. Broken Access Control - Lab #9 UID controlled by param with data leakage in redirect | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=aafn8BmHcIE
Purpose: Di video ini, kami membahas Lab #9 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini mengandung kerentanan access control di mana informasi sensitif bocor di body respons redirect. Untuk menyelesaikan lab, kami mendapatkan API key pengguna carlos dan mengirimnya sebagai solusi.

</details>

<details>
<summary>16. User ID controlled by request parameter with data leakage in redirect (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=nrly0jHYFqM
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter with data leakage in redirect" dari Web Security Academy (Portswigger)

</details>

</details>

#### Horizontal to vertical privilege escalation

Seringkali, serangan horizontal privilege escalation bisa diubah menjadi vertical privilege escalation, dengan cara mengkompromikan pengguna yang lebih berwenang. Contohnya, eskalasi horizontal mungkin memungkinkan penyerang me-reset atau menangkap password milik pengguna lain. Jika penyerang menargetkan pengguna administratif dan mengkompromikan akunnya, mereka bisa mendapat akses administratif dan melakukan vertical privilege escalation.

Penyerang mungkin bisa mendapat akses ke halaman akun pengguna lain memakai teknik tampering parameter yang sudah dijelaskan untuk horizontal privilege escalation:

```
https://insecure-website.com/myaccount?id=456
```
Jika pengguna target adalah administrator aplikasi, maka penyerang akan mendapat akses ke halaman akun administratif. Halaman ini mungkin membocorkan password administrator atau menyediakan cara untuk menggantinya, atau menyediakan akses langsung ke fungsi berwenang.

##### Lab: User ID controlled by request parameter with password disclosure

Lab ini punya halaman akun pengguna yang berisi password pengguna saat ini, terisi otomatis di input yang tersamarkan.

<details>
<summary>Lab details, screenshots & walkthrough 0.10</summary>

Untuk menyelesaikan lab, ambil password administrator, lalu gunakan untuk menghapus pengguna `carlos`.

Kamu bisa login ke akun sendiri memakai kredensial: `wiener:peter`.

**Screenshots:**

![Halaman login — login sebagai wiener](images/lab-0.10-user-id-password-disclosure/01-login.png)

![My Account — wiener dengan field password](images/lab-0.10-user-id-password-disclosure/02-my-account-wiener.png)

![View source — form change-email my-account](images/lab-0.10-user-id-password-disclosure/03-view-source.png)

![My Account — administrator (view source, password bocor)](images/lab-0.10-user-id-password-disclosure/04-account-administrator.png)

![My Account — /my-account?id=administrator](images/lab-0.10-user-id-password-disclosure/05-my-account-administrator.png)

![Halaman login — login sebagai administrator](images/lab-0.10-user-id-password-disclosure/06-login-administrator.png)

![My Account — administrator (update password)](images/lab-0.10-user-id-password-disclosure/07-account-administrator-2.png)

![Admin panel — Users wiener & carlos](images/lab-0.10-user-id-password-disclosure/08-admin-panel.png)

![Lab solved — password disclosure](images/lab-0.10-user-id-password-disclosure/09-solved.png)

##### Tutorial

1. Login sebagai wiener
2. Lihat form password dan fokus inspect
3. Dapat password hardcoded dari pengguna `wiener:peter`
4. Coba ubah my-account jadi `administrator`
5. Berhasil, coba inspect form password
6. Kumpulkan password administrator
7. Coba login
8. Buka admin panel
9. Hapus pengguna carlos
10. Berhasil, lab solved

##### Reference

<details>
<summary>17. Broken Access Control - Lab #10 User ID controlled by param with password disclosure | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=tcPkT82pa6k
Purpose: Di video ini, kami membahas Lab #10 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini punya halaman akun pengguna yang berisi password pengguna saat ini, terisi otomatis di input yang tersamarkan. Untuk menyelesaikan lab, kami mengambil password administrator, lalu menggunakannya untuk menghapus carlos.

</details>

<details>
<summary>18. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter with password disclosure" dari Web Security Academy (Portswigger)

</details>

</details>

### Insecure direct object references

Insecure direct object references (IDOR) adalah subkategori kerentanan access control. IDOR terjadi jika aplikasi memakai input dari pengguna untuk mengakses objek secara langsung dan penyerang bisa memodifikasi input untuk mendapat akses tidak sah. Ini hanya satu contoh dari banyak kesalahan implementasi yang bisa jadi sarana melewati access control.

### Apa itu insecure direct object references (IDOR)?

Insecure direct object adalah tipe kerentanan access control yang muncul ketika aplikasi memakai input dari pengguna untuk mengakses objek secara langsung. Istilah IDOR dipopulerkan oleh kemunculannya di OWASP 2007 Top Ten.

### Contoh IDOR

Ada banyak contoh kerentanan access control di mana nilai parameter yang dikontrol pengguna dipakai untuk mengakses sumber daya atau fungsi secara langsung.

#### Kerentanan IDOR dengan referensi langsung ke objek basis data

Bayangkan sebuah situs memakai URL berikut untuk mengakses halaman akun pelanggan, dengan mengambil informasi dari basis data back-end:

```
https://insecure-website.com/customer_account?customer_number=132355
```
Di sini, nomor pelanggan dipakai langsung sebagai indeks record dalam query yang dijalankan di basis data back-end. Jika tidak ada kontrol lain yang diterapkan, penyerang bisa melihat record pelanggan lain. Ini adalah contoh kerentanan IDOR yang mengarah ke horizontal privilege escalation.

Penyerang mungkin bisa melakukan horizontal dan vertical privilege escalation dengan mengubah pengguna ke yang punya hak lebih, sambil melewati access control. Kemungkinan lain termasuk mengeksploitasi kebocoran password atau memodifikasi parameter setelah penyerang mendarat di halaman akun pengguna, misalnya.

#### Kerentanan IDOR dengan referensi langsung ke file statis

Kerentanan IDOR sering muncul ketika sumber daya sensitif berada di file statis di sisi filesystem server. Contohnya, sebuah situs mungkin menyimpan transkrip pesan chat ke disk memakai nama file yang bertambah, dan mengizinkan pengguna mengambilnya dengan mengunjungi URL seperti berikut:

```
https://insecure-website.com/static/12144.txt
```
Dalam situasi ini, penyerang bisa cukup memodifikasi nama file untuk mengambil transkrip yang dibuat pengguna lain dan berpotensi mendapat kredensial pengguna serta data sensitif lainnya.

##### Lab: Insecure direct object references

Lab ini menyimpan log chat pengguna langsung di filesystem server, dan mengambilnya memakai URL statis.

<details>
<summary>Lab details, screenshots & walkthrough 0.11</summary>

Selesaikan lab dengan menemukan password pengguna `carlos`, lalu login ke akunnya.

**Screenshots:**

![Live chat — mulai percakapan dengan Hal Pline](images/lab-0.11-insecure-direct-object-references/01-live-chat.png)

![Burp HTTP history — GET /download-transcript/2.txt](images/lab-0.11-insecure-direct-object-references/02-burp-history.png)

![Transkrip 2.txt — log chat sendiri](images/lab-0.11-insecure-direct-object-references/03-transcript-2.png)

![Enumerasi /download-transcript/4.txt — 400 "No transcript"](images/lab-0.11-insecure-direct-object-references/04-transcript-4-no-transcript.png)

![Transkrip 1.txt — password carlos bocor](images/lab-0.11-insecure-direct-object-references/05-transcript-1-password.png)

![Halaman login — login sebagai carlos](images/lab-0.11-insecure-direct-object-references/06-login-carlos.png)

![Lab solved — login sebagai carlos](images/lab-0.11-insecure-direct-object-references/07-solved.png)

##### Tutorial

1. Buka live chat dan kirim pesan ke Hal Pline
2. Cek Burp HTTP history, perhatikan request unduh transkrip `GET /download-transcript/2.txt`
3. Periksa `2.txt` — itu log chat sendiri (referensi langsung ke file statis)
4. Enumerasi nama file (IDOR) — coba `/download-transcript/4.txt`, server mengembalikan `400 "No transcript"`
5. Coba `/download-transcript/1.txt` — transkrip membocorkan password carlos `n3ifhaceflodiuodvsco`
6. Logout, lalu login sebagai `carlos` memakai password yang bocor
7. Berhasil, lab solved

##### Reference

<details>
<summary>19. Broken Access Control - Lab #10 User ID controlled by param with password disclosure | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=tcPkT82pa6k
Purpose: Di video ini, kami membahas Lab #10 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini punya halaman akun pengguna yang berisi password pengguna saat ini, terisi otomatis di input yang tersamarkan. Untuk menyelesaikan lab, kami mengambil password administrator, lalu menggunakannya untuk menghapus carlos.

</details>

<details>
<summary>20. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter with password disclosure" dari Web Security Academy (Portswigger)

</details>

<details>
<summary>21. User ID controlled by request parameter with password disclosure (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=erLHrDmf2gE
Purpose: Video ini menunjukkan solusi lab "User ID controlled by request parameter with password disclosure" dari Web Security Academy (Portswigger)

</details>

</details>

### Access control vulnerabilities in multi-step processes

Banyak situs mengimplementasikan fungsi penting dalam serangkaian langkah. Ini umum ketika:

- Berbagai input atau opsi perlu ditangkap.
- Pengguna perlu meninjau dan mengonfirmasi detail sebelum aksi dilakukan.

Contohnya, fungsi administratif untuk memperbarui detail pengguna mungkin melibatkan langkah-langkah berikut:

1. Muat form yang berisi detail untuk pengguna tertentu.
2. Kirim perubahan.
3. Tinjau perubahan dan konfirmasi.

Kadang, sebuah situs menerapkan access control yang ketat atas sebagian langkah, tetapi mengabaikan langkah lain. Bayangkan situs di mana access control diterapkan dengan benar di langkah pertama dan kedua, tetapi tidak di langkah ketiga. Situs mengasumsikan pengguna hanya akan mencapai langkah 3 jika mereka sudah menyelesaikan langkah-langkah pertama yang dikontrol dengan benar. Penyerang bisa mendapat akses tidak sah ke fungsi itu dengan melewati dua langkah pertama dan langsung mengirim request untuk langkah ketiga dengan parameter yang dibutuhkan.

##### Lab: Multi-step process with no access control on one step

Lab ini punya admin panel dengan proses multi-step yang cacat untuk mengubah role pengguna. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial `administrator:admin`.

<details>
<summary>Lab details, screenshots & walkthrough 0.12</summary>

Untuk menyelesaikan lab, login memakai kredensial `wiener:peter` dan eksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

**Screenshots:**

![Halaman login — login sebagai administrator](images/lab-0.12-multi-step-no-access-control/01-login-administrator.png)

![My Account — administrator login](images/lab-0.12-multi-step-no-access-control/02-my-account-administrator.png)

![Admin panel — daftar Users (carlos, Upgrade user)](images/lab-0.12-multi-step-no-access-control/03-admin-panel-users.png)

![Admin panel — langkah konfirmasi "Are you sure? Yes"](images/lab-0.12-multi-step-no-access-control/04-confirm-upgrade.png)

![Burp HTTP history — POST /admin-roles (action=upgrade&confirmed=true&username=carlos)](images/lab-0.12-multi-step-no-access-control/05-burp-admin-roles-request.png)

![Halaman login — login sebagai wiener](images/lab-0.12-multi-step-no-access-control/06-login-wiener.png)

![My Account — wiener login](images/lab-0.12-multi-step-no-access-control/07-my-account-wiener.png)

![Repeater — replay POST /admin-roles dengan username=wiener](images/lab-0.12-multi-step-no-access-control/08-repeater-upgrade-wiener.png)

![Lab solved — wiener dipromosikan jadi administrator](images/lab-0.12-multi-step-no-access-control/09-solved.png)

##### Tutorial

1. Login sebagai `administrator:admin` untuk menjelajahi admin panel
2. Buka My Account untuk memastikan sesi administrator
3. Buka Admin panel — lihat daftar pengguna dengan tombol `Upgrade user`
4. Klik `Upgrade user` — aplikasi menampilkan langkah konfirmasi ("Are you sure? Yes")
5. Di Burp HTTP history, periksa request: proses upgrade dua langkah, request akhir `POST /admin-roles` dengan body `action=upgrade&confirmed=true&username=carlos`
6. Logout, lalu login sebagai `wiener:peter`
7. Buka My Account untuk memastikan sesi wiener
8. Kirim langkah terakhir langsung (lewati langkah pertama): `POST /admin-roles` dengan `action=upgrade&confirmed=true&username=wiener` — access control tidak ada di langkah ini
9. Refresh — wiener sekarang administrator, lab solved

##### Reference

<details>
<summary>22. Broken Access Control - Lab#12 Multi-step process with no access control on one step | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=XhNzjdT0Azk
Purpose: Di video ini, kami membahas Lab #12 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini punya admin panel dengan proses multi-step yang cacat untuk mengubah role pengguna. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial administrator:admin. Untuk menyelesaikan lab, kami login memakai kredensial wiener:peter dan mengeksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

</details>

<details>
<summary>23. Multi step process with no access control on one step (Video solution) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=PQUqFrsbmRA
Purpose: Video ini menunjukkan solusi lab "Multi step process with no access control on one step" dari Web Security Academy (Portswigger)

</details>

</details>

### Referer-based access control

Sebagian situs memakai header `Referer` yang dikirim dalam request HTTP sebagai dasar access control. Header `Referer` bisa ditambahkan ke request oleh browser untuk menunjukkan halaman mana yang memulai request.

Contohnya, sebuah aplikasi menegakkan access control dengan ketat atas halaman administratif utama di `/admin`, tetapi untuk sub-halaman seperti `/admin/deleteUser` hanya memeriksa header `Referer`. Jika header `Referer` berisi URL `/admin` utama, maka request diizinkan.

Dalam kasus ini, header `Referer` bisa dikontrol sepenuhnya oleh penyerang. Artinya, mereka bisa memalsukan request langsung ke sub-halaman sensitif dengan menyertakan header `Referer` yang dibutuhkan, dan mendapat akses tidak sah.

##### Lab: Referer-based access control

Lab ini mengontrol akses ke fungsi administratif tertentu berdasarkan header Referer. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial `administrator:admin`.

<details>
<summary>Lab details, screenshots & walkthrough 0.13</summary>

Untuk menyelesaikan lab, login memakai kredensial `wiener:peter` dan eksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

**Screenshots:**

![Halaman login — login sebagai administrator](images/lab-0.13-referer-based-access-control/01-login-administrator.png)

![My Account — administrator login](images/lab-0.13-referer-based-access-control/02-my-account-administrator.png)

![Admin panel — daftar Users (carlos)](images/lab-0.13-referer-based-access-control/03-admin-panel-users.png)

![Burp HTTP history — GET /admin-roles?username=carlos&action=upgrade (berbasis Referer)](images/lab-0.13-referer-based-access-control/04-burp-referer-request.png)

![Halaman login — login sebagai wiener](images/lab-0.13-referer-based-access-control/05-login-wiener.png)

![My Account — wiener login](images/lab-0.13-referer-based-access-control/06-my-account-wiener.png)

![Burp HTTP history — my-account?id=wiener dengan header Referer](images/lab-0.13-referer-based-access-control/07-burp-wiener-referer.png)

![Repeater — GET /admin-roles?username=wiener&action=upgrade dengan Referer /admin](images/lab-0.13-referer-based-access-control/08-repeater-upgrade-wiener.png)

![Lab solved — wiener dipromosikan jadi administrator](images/lab-0.13-referer-based-access-control/09-solved.png)

##### Tutorial

1. Login sebagai `administrator:admin` untuk menjelajahi admin panel
2. Buka My Account untuk memastikan sesi administrator
3. Buka Admin panel — lihat daftar pengguna dengan tombol `Upgrade user`
4. Di Burp HTTP history, periksa request upgrade: `GET /admin-roles?username=carlos&action=upgrade` — akses ditegakkan lewat header `Referer`
5. Logout, lalu login sebagai `wiener:peter`
6. Buka My Account untuk memastikan sesi wiener
7. Perhatikan header `Referer` bisa dikontrol pengguna (penyerang bisa menyetelnya)
8. Kirim ulang request dengan `Referer` palsu `.../admin`: `GET /admin-roles?username=wiener&action=upgrade` — access control yang cacat hanya memeriksa Referer
9. Refresh — wiener sekarang administrator, lab solved

##### Reference

<details>
<summary>24. Broken Access Control - Lab # 13 Referer-based access control  | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=DjZ_WHlYOq0
Purpose: Di video ini, kami membahas Lab #13 pada modul Access Control Vulnerabilities dari Web Security Academy. Lab ini mengontrol akses ke fungsi administratif tertentu berdasarkan header Referer. Kamu bisa berkenalan dengan admin panel dengan login memakai kredensial administrator:admin. Untuk menyelesaikan lab, kami login memakai kredensial wiener:peter dan mengeksploitasi access control yang cacat untuk mempromosikan diri jadi administrator.

</details>

</details>

### Location-based access control

Sebagian situs menegakkan access control berdasarkan lokasi geografis pengguna. Ini bisa berlaku, misalnya, untuk aplikasi perbankan atau layanan media di mana legislasi negara atau pembatasan bisnis berlaku. Access control ini sering bisa dilewati dengan memakai web proxy, VPN, atau manipulasi mekanisme geolokasi sisi klien.

## Cara mencegah kerentanan access control

Kerentanan access control bisa dicegah dengan mengambil pendekatan defense-in-depth dan menerapkan prinsip-prinsip berikut:

- Jangan pernah hanya mengandalkan obfuscation untuk access control.
- Kecuali suatu sumber daya memang dimaksudkan agar dapat diakses publik, tolak akses secara default.
- Jika memungkinkan, pakai satu mekanisme tingkat aplikasi untuk menegakkan access control.
- Di level kode, wajibkan developer untuk mendeklarasikan akses yang diizinkan bagi setiap sumber daya, dan tolak akses secara default.
- Audit dan uji access control secara menyeluruh untuk memastikan bekerja sesuai desain.

## Selamat! Anda telah menyelesaikan Access Control.

**Access Control**

Learning path ini memperkenalkan kerentanan access control, salah satu masalah keamanan web yang paling umum dan kritis. Anda telah mempelajari cara mengidentifikasi dan mengeksploitasi broken access control, termasuk vertical dan horizontal privilege escalation, IDOR, serta kelemahan multi-step dan berbasis Referer, beserta teknik-teknik penting untuk mengamankan aplikasi dari serangan tersebut.

[PortSwigger – Access Control Learning Path](https://portswigger.net/web-security/access-control)

**Status:** Selesai ✓