import pandas as pd

veri = {
    'Meyve': ['Elma', 'Armut', 'Portakal', 'Çilek', 'Kiraz'],
    'Fiyat': [55, 35, 66, 32, 73],
    'Stok': [20, 30, 40, 80, 15]
}

df = pd.DataFrame(veri)

print("--- Tüm Meyve Tablosu ---")
print(df)
print("\n")

filtrelenmis_df = df[df['Fiyat'] > 40]

print("--- Fiyatı 40 TL'den Fazla Olan Meyveler ---")
print(filtrelenmis_df)