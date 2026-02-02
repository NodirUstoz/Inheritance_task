class Kurs:
    def __init__(self, nom, davomiylik_hafta, narx):
        self.nom = nom
        self.davomiylik_hafta = davomiylik_hafta
        self.narx = narx
    
    def malumot(self):
        return f"Kurs: {self.nom}, Davomiylik: {self.davomiylik_hafta} hafta, Narx: {self.narx}"

class OnlaynKurs(Kurs):
    def __init__(self, nom, davomiylik_hafta, narx, platforma):
        super().__init__(nom, davomiylik_hafta, narx)
        self.platforma = platforma
    
    def malumot(self):
        m = super().malumot()
        return f"{m}, Platforma: {self.platforma}"

class OfflineKurs(Kurs):
    def __init__(self, nom, davomiylik_hafta, narx, manzil):
        super().__init__(nom, davomiylik_hafta, narx)
        self.manzil = manzil
    
    def malumot(self):
        x = super().malumot()
        return f"{x}, Manzil: {self.manzil}"

kurslar = [
    OnlaynKurs("Python", 12, 1_800_000, "Coursera"),
    OfflineKurs("Kiberxavfsizlik", 40, 25_000_000, "Toshkent")
]

for kurs in kurslar:
    print(kurs.malumot())