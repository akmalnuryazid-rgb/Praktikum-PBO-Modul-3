class Laptop:
    def nyalakan(self):
        return "Laptop booting sistem operasi..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala dengan layar kunci..."

def tes_nyala(obj):
    print(obj.nyalakan())

# Duck typing dalam aksi
laptop = Laptop()
hp = Smartphone()

tes_nyala(laptop)
tes_nyala(hp)