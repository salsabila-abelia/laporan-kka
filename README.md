# Laporan Praktikum OOP Python

Dokumen ini berisi laporan hasil praktikum **Object Oriented Programming (OOP)** menggunakan bahasa **Python**.  
Materi yang dipelajari mencakup konsep **Class, Object, Inheritance, Encapsulation, Abstraction, Interface, dan Polymorphism**, serta dilanjutkan dengan **Tugas Proyek Integrasi (Challenge)** berupa sistem inventaris barang elektronik **TechMaster**.

---

## C. Kegiatan Praktikum

Skenario Praktikum: Membuat **Sistem Pertarungan Game (Battle System)** sederhana.  
Praktikum dilakukan dengan mengetik kode, menjalankan program, serta melakukan analisis dari hasil output.

---

# Latihan 1: Membuat Class Hero

## Tujuan

Memahami cara membuat **class**, atribut instance, serta instansiasi object.

## Langkah Kerja

1. Buka Text Editor (VS Code / PyCharm).
2. Buat file baru bernama `game_rpg.py`.
3. Buat class `Hero` dengan constructor `__init__`.
4. Tambahkan atribut:
   - `name`
   - `hp`
   - `attack_power`
5. Buat method `info()` untuk menampilkan informasi hero.
6. Buat object `hero1` dan `hero2`.
7. Jalankan program untuk melihat output.

## Output Program

Bukti:  
![Latihan 1](screenshoot/Screenshot%202026-02-06%20224627.png)

---

## Tugas Analisis 1

### Pertanyaan

Apa yang terjadi jika kamu mengubah `hero1.hp` menjadi 500 setelah baris `hero1 = Hero(...)` lalu melakukan `print(hero1.hp)`?

### Jawaban

Nilai HP hero akan berubah menjadi **500**, karena atribut `hp` bersifat **public** sehingga dapat diakses dan diubah langsung dari luar class.

### Kesimpulan

Atribut public mudah diubah, namun hal ini berisiko jika ingin menjaga data agar tidak dimodifikasi sembarangan.

---

# Latihan 2: Interaksi Antar Objek (Method)

## Tujuan

Membuat object dapat saling berinteraksi (contoh: saling menyerang).

## Langkah Kerja

1. Tambahkan method `serang()` ke dalam class Hero.
2. Tambahkan method `diserang()` ke dalam class Hero.
3. Jalankan serangan antar object:
   - `hero1.serang(hero2)`
   - `hero2.serang(hero1)`

## Output Program

Bukti:  
![Latihan 2](screenshoot/Screenshot%202026-02-06%20224910.png)

---

## Tugas Analisis 2

### Pertanyaan

Mengapa parameter `lawan` pada method serang harus berupa object, bukan string?

### Jawaban

Karena jika `lawan` berupa object, maka method `serang()` bisa mengakses atribut dan method lawan seperti `lawan.hp` atau memanggil `lawan.diserang(...)`.  
Jika hanya string nama, program tidak bisa mengurangi HP lawan karena tidak memiliki akses ke object lawan.

### Kesimpulan

Menggunakan object sebagai parameter membuat interaksi antar object berjalan nyata dan terstruktur.

---

# Latihan 3: Pewarisan (Inheritance)

## Tujuan

Membuat role khusus (Mage) yang mewarisi sifat Hero namun memiliki kemampuan tambahan.

## Langkah Kerja

1. Buat class `Mage(Hero)` sebagai turunan dari Hero.
2. Tambahkan atribut tambahan `mana`.
3. Gunakan `super().__init__()` untuk mengambil atribut parent.
4. Buat method `skill_fireball()` sebagai skill khusus Mage.
5. Buat object `eudora` dan `balmond`.
6. Jalankan serangan biasa dan skill fireball.

## Output Program

Bukti:  
![Latihan 3.1](screenshoot/Screenshot%202026-02-06%20224953.png)

---

## Tugas Analisis 3

### Eksperimen

Hapus baris `super().__init__(name, hp, attack_power)` lalu jalankan program.

### Pertanyaan

Error apa yang muncul? Mengapa muncul error `Mage object has no attribute 'name'`?

### Jawaban

Error muncul karena tanpa `super()`, constructor parent (`Hero`) tidak dijalankan sehingga atribut `name`, `hp`, dan `attack_power` tidak pernah dibuat pada object Mage.

### Peran `super()`

`super()` berfungsi menghubungkan constructor class anak ke constructor class induk agar atribut dan setup dari parent tetap terbentuk.

### Kesimpulan

Tanpa `super()`, data penting dari parent tidak diwariskan secara benar walaupun class-nya tetap turunan.

---

# Latihan 4: Enkapsulasi (Encapsulation)

## Tujuan

Mencegah HP diubah sembarangan (misalnya negatif atau cheat jadi sangat besar).

## Langkah Kerja

1. Ubah atribut `hp` menjadi private `__hp`.
2. Buat Getter `get_hp()` untuk melihat HP.
3. Buat Setter `set_hp()` untuk mengubah HP dengan validasi.
4. Tambahkan validasi agar:
   - HP tidak boleh negatif
   - HP tidak boleh melebihi batas (1000)

## Output Program

Bukti:  
![Latihan 4.1](screenshoot/Screenshot%202026-02-06%20225023.png)

---

## Tugas Analisis 4

### 1) Percobaan Hacking

Tambahkan kode (di luar class) berikut:

    print(f"Mencoba akses paksa: {hero1._Hero__hp}")

#### Pertanyaan

Apakah nilai HP muncul atau Error?

#### Jawaban

Nilai HP bisa muncul karena Python menggunakan **Name Mangling**. Attribute `__hp` akan “diubah nama”-nya menjadi `_Hero__hp` di belakang layar.

#### Kesimpulan

Walaupun bisa diakses, cara ini tidak dianjurkan karena melanggar Encapsulation dan tidak sesuai praktik pemrograman yang baik.

---

### 2) Uji Validasi Setter

Hapus logika validasi pada `set_hp()` sehingga hanya:

    self.__hp = nilai_baru

Lalu jalankan:

    hero1.set_hp(-100)

#### Jawaban

HP akan menjadi **-100** (negatif) karena tidak ada validasi.

#### Kesimpulan

Setter penting untuk menjaga integritas data game agar HP tidak rusak/curang.

---

# Latihan 5: Abstraction & Interface (Kontrak/Standar)

## Tujuan

Memastikan semua unit (Hero & Monster) wajib memiliki method `serang()` dan `info()`.

## Langkah Kerja

1. Import `ABC` dan `abstractmethod` dari modul `abc`.
2. Buat abstract class `GameUnit(ABC)` sebagai kontrak.
3. Buat abstract method:
   - `serang(self, target)`
   - `info(self)`
4. Buat class konkret `Hero(GameUnit)` dan `Monster(GameUnit)` yang mengimplementasikan method tersebut.
5. Jalankan `h.info()` dan `m.info()`.

## Output Program

Bukti:  
![Latihan 5.1](screenshoot/Screenshot%202026-02-06%20225050.png)

---

## Tugas Analisis 5

### 1) Melanggar Kontrak

Hapus method `serang()` pada class Hero lalu jalankan.

#### Jawaban

Akan muncul error seperti:

    TypeError: Can't instantiate abstract class Hero with abstract method serang

#### Penjelasan

Artinya class Hero belum memenuhi kontrak dari `GameUnit`, sehingga masih dianggap abstract dan tidak boleh dibuat object.

#### Kesimpulan

Kalau method wajib tidak dibuat, program tidak bisa membuat object dan sistem gagal berjalan.

---

### 2) Mencetak Cetakan (Instansiasi Abstract Class)

Aktifkan baris:

    unit = GameUnit()

#### Jawaban

Akan error karena abstract class tidak boleh diinstansiasi.

#### Kesimpulan

Abstract class dipakai sebagai blueprint/standar, bukan object nyata.

---

# Latihan 6: Polymorphism (Fleksibilitas Interaksi)

## Tujuan

Menjalankan perintah yang sama (`serang`) ke berbagai object berbeda dan hasilnya menyesuaikan masing-masing object.

## Langkah Kerja

1. Buat parent class `Hero` dengan method `serang()`.
2. Buat child class `Mage`, `Archer`, `Fighter` yang override method `serang()`.
3. Buat list campuran `pasukan`.
4. Jalankan loop:

   for pahlawan in pasukan:
   pahlawan.serang()

## Output Program

Bukti:  
![Latihan 6.1](screenshoot/Screenshot%202026-02-06%20225327.png)

---

## Tugas Analisis 6

### 1) Uji Skalabilitas (Menambah Class Baru Healer)

Tanpa mengubah satu huruf pun pada loop:

    for pahlawan in pasukan:
        pahlawan.serang()

Buat class baru `Healer(Hero)` dengan method:

    print(f"{self.name} tidak menyerang, tapi menyembuhkan teman!")

Lalu masukkan object Healer ke list `pasukan`.

#### Pertanyaan

Apakah program berjalan lancar?

#### Jawaban

Ya, program berjalan lancar karena Healer tetap memiliki method `serang()` sehingga kompatibel dengan loop yang sama.

#### Kesimpulan

Polymorphism memudahkan penambahan karakter baru tanpa mengubah sistem utama.

Bukti:  
![Analisis 6.1](screenshoot/Screenshot%202026-02-06%20225500.png)

---

### 2) Konsistensi Penamaan Method

Ubah method `serang()` pada Archer menjadi `tembak_panah()`, lalu jalankan.

#### Jawaban

Program akan error karena loop tetap memanggil `serang()`.

Error yang biasanya muncul:

    AttributeError: 'Archer' object has no attribute 'serang'

#### Kesimpulan

Dalam Polymorphism, nama method harus konsisten karena sistem memanggil method yang sama untuk semua object. Kalau namanya beda, object tersebut tidak kompatibel.

Bukti:  
![Analisis 6.2](screenshoot/Screenshot%202026-02-06%20225543.png)

---

# D. Tugas Proyek Integrasi (Challenge)

## Judul Proyek

Sistem Manajemen Inventaris **"TechMaster"**

## Deskripsi Proyek

TechMaster adalah sistem backend sederhana untuk mengelola stok barang elektronik dan transaksi pembelian.  
Sistem ini dirancang agar data penting seperti stok dan harga terlindungi (tidak bisa diubah sembarangan) serta mendukung perhitungan pajak berbeda untuk setiap jenis barang.

Jenis barang yang didukung:

- Laptop
- Smartphone

---

## Penerapan 4 Pilar OOP

### Abstraction

Menggunakan abstract class `BarangElektronik` yang:

- tidak boleh diinstansiasi langsung,
- memiliki abstract method `tampilkan_detail()` dan `hitung_harga_total(jumlah)`.

### Encapsulation

Atribut sensitif disimpan di parent class:

- `nama`
- `__stok`
- `__harga_dasar`

Stok hanya bisa dilihat via getter dan diubah lewat method yang memiliki validasi (stok tidak boleh negatif).

### Inheritance

Class `Laptop` dan `Smartphone` mewarisi `BarangElektronik` dan menambahkan atribut:

- Laptop: `processor`, pajak 10%
- Smartphone: `kamera`, pajak 5%

### Polymorphism

Laptop dan Smartphone meng-override:

- `tampilkan_detail()`
- `hitung_harga_total(jumlah)`

Sehingga transaksi bisa memproses campuran objek tanpa mengecek tipe secara manual.

---

## Alur Program TechMaster

1. Admin membuat data produk (1 Laptop, 1 Smartphone).
2. Admin mencoba menambah stok negatif (program menolak/memberi peringatan).
3. Admin menambah stok valid.
4. User membeli 2 Laptop dan 1 Smartphone.
5. Program menampilkan detail pembelian dan total harga akhir (termasuk pajak).

---

## Output Program TechMaster

Bukti:  
![TechMaster](screenshoot/Screenshot%202026-02-06%20231948.png)

---

# Kesimpulan Akhir

Dengan menerapkan konsep OOP, program menjadi lebih terstruktur, aman, fleksibel, dan mudah dikembangkan.  
OOP sangat penting dalam pembuatan aplikasi maupun game karena memudahkan pengelolaan kode yang kompleks.

---
