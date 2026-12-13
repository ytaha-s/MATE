import pandas as pd
import numpy as np

veri = {
    'Musteri': ['Ahmet', 'Ayşe', 'Mehmet', 'Fatma', 'Ali'],
    'Yas': [25, np.nan, 30, 22, np.nan],
    'Harcama': [1200, 850, np.nan, 3000, 1500]
}

df = pd.DataFrame(veri)

print("Eksik veri sayilari:")
print(df.isnull().sum())

df['Yas'] = df['Yas'].fillna(df['Yas'].mean())

df['Harcama'] = df['Harcama'].fillna(df['Harcama'].median())

print("\nTemizlenmiş tablo:")
print(df)