class Araba:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil
        
    def bilgi(self):
        print(f"Araba Bilgisi: {self.yil} {self.marka} {self.model}")

araba1 = Araba("Tesla", "Cybertruck", 2024)
araba2 = Araba("BYD", "Seal", 2022)

araba1.bilgi()
araba2.bilgi()
