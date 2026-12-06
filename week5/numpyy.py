import numpy as np

notlar = np.array([50, 75, 90, 60, 85])
ortalama = np.mean(notlar)
max = np.max(notlar)
min = np.min(notlar)

print(f"Sınıf Ortalaması: {ortalama}")
print(f"En Yüksek Not: {max}")
print(f"En Düşük Not: {min}")