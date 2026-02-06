# =========================================================
# LATIHAN 1-2: CLASS HERO DASAR + SERANG / DISERANG
# =========================================================
class HeroDasar:
    # Constructor: Dijalankan saat Hero baru dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    # Method untuk menampilkan info hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

    # Method menyerang: menyerang objek lain (lawan)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method diserang: menerima damage
    def diserang(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")


# -- Main Program --
hero1 = HeroDasar("Layla", 100, 15)
hero2 = HeroDasar("Zilong", 120, 20)

hero1.info()
hero2.info()

print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)  # Layla menyerang Zilong
hero2.serang(hero1)  # Zilong membalas


# =========================================================
# LATIHAN 3: PEWARISAN (MAGE TURUNAN HERO)
# =========================================================
class MageDasar(HeroDasar):
    def __init__(self, name, hp, attack_power, mana):
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.hp} | Power: {self.attack_power} | Mana: {self.mana}")

    # Mage punya skill khusus
    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)  # Damage 2x lipat
            print(f"Mana {self.name} sekarang: {self.mana}")
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")


print("\n--- Update Class Hero (Inheritance Mage) ---")
eudora = MageDasar("Eudora", 80, 30, 100)
balmond = HeroDasar("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond)          # Serangan biasa (warisan dari HeroDasar)
eudora.skill_fireball(balmond)  # Skill khusus Mage

# =========================================================
# LATIHAN 4: ENKAPSULASI (HP PRIVATE, GETTER/SETTER)
# =========================================================
class HeroEncap:
    def __init__(self, nama, hp_awal):
        self.nama = nama
        self.__hp = hp_awal  # private

    # GETTER
    def get_hp(self):
        return self.__hp

    # SETTER + validasi
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")


print("\n--- Uji Coba Enkapsulasi ---")
hero_encap = HeroEncap("Layla", 100)
hero_encap.set_hp(-50)
print(hero_encap.get_hp())  # Output: 0


# =========================================================
# LATIHAN 5: ABSTRACT CLASS / INTERFACE (KONTRAK)
# =========================================================
from abc import ABC, abstractmethod

class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass


class HeroUnit(GameUnit):
    def __init__(self, nama):
        self.nama = nama

    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")


class MonsterUnit(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")


print("\n--- Uji Coba Abstract Class ---")
h = HeroUnit("Alucard")
m = MonsterUnit("Serigala")
h.info()
m.info()
h.serang("Monster")
m.serang("Hero")



# =========================================================
# LATIHAN 6: POLYMORPHISM (SERANG BERBEDA UNTUK TIAP TIPE)
# =========================================================
# Parent Class
class HeroPoly:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")

# Child Class 1
class MagePoly(HeroPoly):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")

# Child Class 2
class ArcherPoly(HeroPoly):
    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")

# Child Class 3
class FighterPoly(HeroPoly):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")


print("\n--- PERANG DIMULAI (Polymorphism) ---")
pasukan = [
    MagePoly("Eudora"),
    ArcherPoly("Miya"),
    FighterPoly("Zilong"),
    MagePoly("Gord")
]

for pahlawan in pasukan:
    pahlawan.serang()
    

# =========================================================
# TUGAS ANALISIS 6 - POLYMORPHISM
# =========================================================

# Parent Class
class Hero:
    def __init__(self, name):
        self.name = name

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")


# Child Class 1
class Mage(Hero):
    def serang(self):
        print(f"{self.name} (Mage) menembakkan Bola Api! Boom!")


# Child Class 2 (Normal: konsisten pakai serang)
class Archer(Hero):
    def serang(self):
        print(f"{self.name} (Archer) memanah dari jauh! Jleb!")


# Child Class 3
class Fighter(Hero):
    def serang(self):
        print(f"{self.name} (Fighter) memukul dengan pedang! Slash!")


# =========================================================
# 1) UJI SKALABILITAS: TAMBAH HERO BARU HEALER TANPA UBAH LOOP
# =========================================================
class Healer(Hero):
    def serang(self):
        print(f"{self.name} tidak menyerang, tapi menyembuhkan teman!")


print("=== SKENARIO 1: TAMBAH HEALER (HARUSNYA LANCAR) ===")

pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Mage("Gord"),
    Healer("Estes")   # <- Tambah karakter baru
]

print("--- PERANG DIMULAI ---")
# Jangan ubah baris looping ini:
for pahlawan in pasukan:
    pahlawan.serang()

print("\nJawaban Pertanyaan 1:")
print("- Apakah program berjalan lancar? YA, berjalan lancar.")
print("- Keuntungan Polimorfisme: programmer bisa menambah karakter/fitur baru")
print("  (misalnya Healer) tanpa mengubah kode loop/fitur utama. Cukup tambah class baru")
print("  yang punya method bernama sama ('serang'), maka sistem langsung kompatibel.")


# =========================================================
# 2) KONSISTENSI PENAMAAN: UBAH serang -> tembak_panah DI ARCHER
#    (INI DISENGAJA BIKIN ERROR UNTUK MELIHAT APA YANG TERJADI)
# =========================================================
class ArcherSalah(Hero):
    # sengaja diganti namanya jadi tembak_panah
    def tembak_panah(self):
        print(f"{self.name} (Archer) memanah dari jauh! Jleb!")


print("\n=== SKENARIO 2: METHOD ARCHER DIUBAH JADI tembak_panah (AKAN ERROR) ===")

pasukan_error = [
    Mage("Eudora"),
    ArcherSalah("Miya"),  # <- Archer versi salah
    Fighter("Zilong")
]

print("--- PERANG DIMULAI ---")
try:
    # Jangan ubah baris looping ini:
    for pahlawan in pasukan_error:
        pahlawan.serang()
except Exception as e:
    print("TERJADI ERROR:", repr(e))

print("\nJawaban Pertanyaan 2:")
print("- Apa yang terjadi? Program error saat giliran ArcherSalah dipanggil serang().")
print("- Kenapa? Karena loop memanggil method serang() untuk semua objek.")
print("  ArcherSalah tidak punya serang(), jadi Python akan mencari method itu dan gagal (AttributeError).")
print("- Kenapa nama method harus sama? Karena Polimorfisme mengandalkan 'interface' yang konsisten:")
print("  perintah yang sama (serang) dipakai ke banyak objek. Jika namanya beda, objek itu tidak kompatibel")
print("  dengan sistem yang sudah mengandalkan method serang().")
