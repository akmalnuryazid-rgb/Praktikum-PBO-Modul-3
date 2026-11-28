import math

class Bentuk:
    def luas(self):
        return 0

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return round(math.pi * (self.jari_jari ** 2), 2)

# Demonstrasi pemanggilan method luas()
daftar_bentuk = [Bentuk(), Persegi(4), Lingkaran(7)]

for b in daftar_bentuk:
    print(f"Luas {type(b).__name__}: {b.luas()}")