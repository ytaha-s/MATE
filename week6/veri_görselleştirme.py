import matplotlib.pyplot as plt

gunler = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
sicaklik = [25, 29, 22, 27, 24, 28, 23]

plt.plot(gunler, sicaklik, color="red", marker='o')

plt.title("Haftalik sicaklik Değişimi")
plt.xlabel("Günler")
plt.ylabel("Sicaklik (°C)")

plt.show()