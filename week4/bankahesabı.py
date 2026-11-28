class BankaHesabi:
    def __init__(self, hesap_sahibi, bakiye=0):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye
        
    def para_yatir(self, miktar):
        self.bakiye += miktar
        print(f"{self.hesap_sahibi} hesabına {miktar} TL yatırıldı. Güncel bakiye: {self.bakiye} TL")
        
    def para_cek(self, miktar):
        if self.bakiye >= miktar:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Kalan bakiye: {self.bakiye} TL")
        else:
            print("Yetersiz bakiye!")

hesap = BankaHesabi("Orhun Akçay") 
hesap.para_yatir(8000)  # Bakiyeye 500 ekler
hesap.para_cek(3500)    # Bakiyeden 200 düşer
hesap.para_cek(5000)    # Bakiye 300 kaldığı için "Yetersiz bakiye!" uyarısı verir