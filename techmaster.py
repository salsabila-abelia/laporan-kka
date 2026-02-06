from abc import ABC, abstractmethod


def rupiah(n: int) -> str:
    """Format integer ke Rupiah: 59750000 -> Rp 59.750.000"""
    return "Rp " + f"{n:,}".replace(",", ".")


class BarangElektronik(ABC):
    # Encapsulation: atribut sensitif di parent class
    def __init__(self, nama: str, stok: int, harga_dasar: int):
        self._nama = nama  # nama diatur di parent
        self.__stok = stok  # private
        self.__harga_dasar = harga_dasar  # private

    # Getter untuk stok
    def get_stok(self) -> int:
        return self.__stok

    # (opsional) Getter nama & harga dasar untuk kebutuhan tampilan/logic turunan
    def get_nama(self) -> str:
        return self._nama

    def _get_harga_dasar(self) -> int:
        return self.__harga_dasar

    # Setter/method ubah stok dengan validasi: stok tidak boleh negatif
    def tambah_stok(self, jumlah: int) -> bool:
        stok_baru = self.__stok + jumlah
        if stok_baru < 0:
            print(f"Gagal update stok {self._nama}! Stok tidak boleh negatif ({jumlah}).")
            return False
        self.__stok = stok_baru
        print(f"Berhasil menambahkan stok {self._nama}: {self.__stok} unit.")
        return True

    # Abstraction: wajib ada abstract method
    @abstractmethod
    def tampilkan_detail(self) -> str:
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah: int) -> dict:
        """
        Return dict minimal:
        {
          'pajak_persen': int,
          'pajak_per_unit': int,
          'subtotal': int
        }
        """
        pass


class Laptop(BarangElektronik):
    def __init__(self, nama: str, stok: int, harga_dasar: int, processor: str):
        super().__init__(nama, stok, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self) -> str:
        return f"[LAPTOP] {self.get_nama()} | Proc: {self.processor}"

    def hitung_harga_total(self, jumlah: int) -> dict:
        harga_dasar = self._get_harga_dasar()
        pajak_persen = 10
        pajak_per_unit = (harga_dasar * pajak_persen) // 100
        subtotal = (harga_dasar + pajak_per_unit) * jumlah
        return {
            "pajak_persen": pajak_persen,
            "pajak_per_unit": pajak_per_unit,
            "subtotal": subtotal,
        }


class Smartphone(BarangElektronik):
    def __init__(self, nama: str, stok: int, harga_dasar: int, kamera: str):
        super().__init__(nama, stok, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self) -> str:
        return f"[SMARTPHONE] {self.get_nama()} | Cam: {self.kamera}"

    def hitung_harga_total(self, jumlah: int) -> dict:
        harga_dasar = self._get_harga_dasar()
        pajak_persen = 5
        pajak_per_unit = (harga_dasar * pajak_persen) // 100
        subtotal = (harga_dasar + pajak_per_unit) * jumlah
        return {
            "pajak_persen": pajak_persen,
            "pajak_per_unit": pajak_per_unit,
            "subtotal": subtotal,
        }


# Polymorphism + Fitur Keranjang Belanja (fungsi di luar class)
def proses_transaksi(daftar_barang: list[tuple[BarangElektronik, int]]) -> int:
    print("\n--- STRUK TRANSAKSI ---")
    total = 0

    nomor = 1
    for barang, qty in daftar_barang:
        detail = barang.tampilkan_detail()
        info = barang.hitung_harga_total(qty)

        harga_dasar = barang._get_harga_dasar()  # dipakai untuk tampilan struk
        pajak_persen = info["pajak_persen"]
        pajak_per_unit = info["pajak_per_unit"]
        subtotal = info["subtotal"]

        # Kurangi stok (pakai method yang sama, validasi tetap berlaku)
        if not barang.tambah_stok(-qty):
            # kalau stok tidak cukup, lewati item (atau bisa raise error)
            continue

        print(f"{nomor}. {detail}")
        print(f"   Harga Dasar: {rupiah(harga_dasar)} | Pajak({pajak_persen}%): {rupiah(pajak_per_unit)}")
        print(f"   Beli: {qty} unit | Subtotal: {rupiah(subtotal)}\n")

        total += subtotal
        nomor += 1

    print("------------------------------")
    print(f"TOTAL TAGIHAN: {rupiah(total)}")
    print("------------------------------")
    return total


if __name__ == "__main__":
    # 3) Alur Program (User Story)
    print("Plaintext")
    print("--- SETUP DATA ---")

    # 1) Admin membuat data produk (1 Laptop, 1 Smartphone)
    laptop = Laptop("ROG Zephyrus", stok=0, harga_dasar=20_000_000, processor="Ryzen 9")
    hp = Smartphone("iPhone 13", stok=0, harga_dasar=15_000_000, kamera="12MP")

    # 2) Admin mengisi stok + coba negatif (harus ditolak/peringatan)
    laptop.tambah_stok(10)
    hp.tambah_stok(-5)   # harus gagal
    hp.tambah_stok(20)

    # 3) User membeli 2 Laptop dan 1 Smartphone
    keranjang = [
        (laptop, 2),
        (hp, 1),
    ]

    # 4) Program tampilkan struk detail + total akhir
    proses_transaksi(keranjang)
