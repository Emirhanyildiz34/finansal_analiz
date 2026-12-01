import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. CSV dosyasından günlük getiri verilerini oku
daily_returns = pd.read_csv("gunluk_getiriler.csv", index_col=0, parse_dates=True)

# 2. Ortalama günlük getiri hesapla
mean_returns = daily_returns.mean()

# 3. Günlük volatiliteyi (standart sapma) hesapla
volatility = daily_returns.std()

# 4. Ortalama getiri ve volatiliteyi birleştirerek yeni bir DataFrame oluştur
summary = pd.DataFrame({
    'Ortalama Getiri': mean_returns,
    'Volatilite': volatility
})

# 5. Hesaplanan verileri terminalde göster
print("\n📊 Hisse Senetleri: Ortalama Günlük Getiri ve Volatilite\n")
print(summary)

# 6. Grafik çizimi (Scatter Plot)
plt.figure(figsize=(10, 6))  # Grafik boyutunu ayarla

# Volatilite (X) ve Ortalama Getiri (Y) noktaları
plt.scatter(summary['Volatilite'], summary['Ortalama Getiri'], color='blue')

# Her noktaya hisse adı yaz
for ticker in summary.index:
    plt.text(summary.loc[ticker, 'Volatilite'] + 0.0005,
             summary.loc[ticker, 'Ortalama Getiri'] + 0.0005,
             ticker, fontsize=9)

# Grafik başlığı ve etiketler
plt.title("📈 Hisse Senetleri: Ortalama Getiri vs. Volatilite", fontsize=14)
plt.xlabel("Volatilite (Standart Sapma)", fontsize=12)
plt.ylabel("Ortalama Günlük Getiri", fontsize=12)
plt.grid(True)

# Göster
plt.tight_layout()
plt.show()
