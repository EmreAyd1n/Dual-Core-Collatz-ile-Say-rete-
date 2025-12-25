# Collatz RNG Project

Bu proje, Collatz hipotezi kurallarını (3x+1) kullanarak özgün bir yöntemle rastgele sayı üreten bir Python kütüphanesidir.

## Özellikler
- **Algoritma:** Çift Çekirdekli Collatz Kaosu (Dual-Core Collatz Chaos)
- **Kurallar:** Tek sayılar için $3x+1$, çift sayılar için $x/2$.
- **Benzersizlik:** İki iç durum değişkeni birbirini besleyerek döngüye girmeyi engeller.

## Nasıl Çalıştırılır?

Bu projeyi çalıştırmak için bilgisayarınızda Python yüklü olmalıdır. Ekstra bir kütüphane kurulumuna gerek yoktur.

1. Terminali açın.
2. Proje dizinine gidin (Aşağıdaki komutu kopyalayıp yapıştırabilirsiniz):
   ```powershell
   cd C:\Users\emree\.gemini\antigravity\scratch\collatz_rng
   ```
3. Demo scriptini çalıştırın:
   ```powershell
   python demo_usage.py
   ```

## Kullanım Örneği

Kendi kodunuzda kullanmak isterseniz:

```python
from collatz_rng import CollatzRNG

# Başlat
rng = CollatzRNG() # veya seed verin: CollatzRNG(seed=123)

# Sayı üret (1 ile 100 arası)
sayi = rng.generate(1, 100)
print(sayi)
```
