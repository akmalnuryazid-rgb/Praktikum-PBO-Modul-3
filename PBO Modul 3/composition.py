class Penulis:
    def __init__(self, nama):
        self.nama = nama

class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info_buku(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"

# Instansiasi dan akses data penulis dari objek buku
penulis1 = Penulis("Tere Liye")
buku1 = Buku("Bumi", penulis1)

print(buku1.info_buku())
print(f"Akses langsung nama penulis: {buku1.penulis.nama}")