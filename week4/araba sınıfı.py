class Araba:
    # Sınıfın niteliklerini (attribute) tanımladığımız yapıcı (constructor) metot
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil
        
    # Arabanın tüm bilgilerini ekrana yazdıran metot
    def bilgi(self):
        print(f"Araba Bilgisi: {self.yil} {self.marka} {self.model}")

# Sınıftan 2 farklı araba nesnesi türetme
araba1 = Araba("Tesla", "Cybertruck", 2024)
araba2 = Araba("BYD", "Seal", 2022)

# Her iki nesne için bilgi_ver() metodunu çalıştırma
araba1.bilgi()
araba2.bilgi()
