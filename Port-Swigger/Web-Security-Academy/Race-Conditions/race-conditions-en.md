# Race Conditions - PortSwigger Web Security Academy

![Race Conditions](images/overview/race-conditions.png)

﷽

## Concept

Hallo semua, kembali lagi sama saya iMoon07. Race conditions terjadi pas server ngurus banyak request sekaligus tanpa ngunci keadaan yang shared. Celah klasiknya time-of-check to time-of-use (TOCTOU): aplikasi verifikasi kondisi di satu langkah, baru bertindak di langkah setelahnya, dan attacker kirim request bersamaan jadi beberapa lolos verifikasi sebelum yang satupun ngeupdate keadaan.

Batasan terlampaui, aksi diduplikasi, resource dibaca atau diubah saat setengah selesai. Lab ini ngasih limit overrun, meledak rate check, baling antar beberapa endpoint dan satu endpoint, kalahin jendela waktu pendek, dan nge-exploit resource yang kelihatan sebelum selesai dibangun.

---

<details>
<summary>1. Limit overrun race conditions</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>2. Bypassing rate limits via race conditions</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>3. Multi-endpoint race conditions</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>4. Single-endpoint race conditions</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>5. Exploiting time-sensitive vulnerabilities</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>

---

<details>
<summary>6. Partial construction race conditions</summary>

**Screenshots:**

*No screenshots available yet for this section, maybe next time*

</details>
