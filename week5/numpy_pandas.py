import numpy as np
import pandas as pd

adimlar = np.array([7254, 10243, 6503, 10000, 16040, 2000, 9400])

toplam_adim = np.sum(adimlar)
ortalama_adim = np.mean(adimlar)

print(f"Toplam Adım: {toplam_adim}")
print(f"Ortalama Adım: {ortalama_adim:.2f}\n")

gunler = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']

df = pd.DataFrame({
    'Gün': gunler,
    'Adım Sayısı': adimlar
})

basarili_gunler = df[df['Adım Sayısı'] > 10000]

print("---- 10.000 adımı geçtiğiniz günler ----")
print(basarili_gunler)