class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"

class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama} (NIM: {self.nim}), Umur: {self.umur} tahun"

# Instansiasi objek
p = Person("Budi Santoso", 35)
m = Mahasiswa("Andi Pratama", 20, "202512001")

print(p.info())
print(m.info())