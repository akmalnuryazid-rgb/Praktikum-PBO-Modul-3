# 1. Parent Class
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Karyawan: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,.0f}"


# 2. Child Class: Manager
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.tunjangan
        return (
            f"[Manager] {self.nama} | "
            f"Pokok: Rp{self.gaji_pokok:,.0f} + Tunjangan: Rp{self.tunjangan:,.0f} | "
            f"Total Gaji: Rp{gaji_total:,.0f}"
        )


# 3. Child Class: Programmer
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.bonus
        return (
            f"[Programmer] {self.nama} | "
            f"Pokok: Rp{self.gaji_pokok:,.0f} + Bonus: Rp{self.bonus:,.0f} | "
            f"Total Gaji: Rp{gaji_total:,.0f}"
        )


# 4. Composition: Class Departemen
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # List of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_departemen} ===")
        for karyawan in self.daftar_karyawan:
            # Polymorphism: memanggil info_gaji() sesuai tipe objek masing-masing
            print(karyawan.info_gaji())


# 5. Instansiasi
if __name__ == "__main__":
    # Membuat 2 Manager dan 2 Programmer
    mgr1 = Manager("Rina Wijaya", 8000000, 3000000)
    mgr2 = Manager("Dimas Pratama", 8500000, 3500000)

    prg1 = Programmer("Siti Nurhaliza", 6000000, 1500000)
    prg2 = Programmer("Fajar Nugroho", 6500000, 2000000)

    # Membuat objek Departemen dan menambahkan karyawan
    dept_it = Departemen("Teknologi Informasi")
    dept_it.tambah_karyawan(mgr1)
    dept_it.tambah_karyawan(mgr2)
    dept_it.tambah_karyawan(prg1)
    dept_it.tambah_karyawan(prg2)

    # Menampilkan info gaji semua karyawan
    dept_it.tampilkan_karyawan()