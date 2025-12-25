from collatz_rng import CollatzRNG
import time

def main():
    print("--- Collatz Tabanlı RNG Testi ---")
    
    # Kullanıcıdan veya otomatik seed
    seed_val = int(time.time())
    rng = CollatzRNG(seed=seed_val)
    print(f"Seed kullaniliyor: {seed_val}")

    print("\n[1-100] arası 20 adet sayı üretiliyor:")
    numbers = []
    for i in range(20):
        num = rng.generate(1, 100)
        numbers.append(num)
        durum = "Tek" if num % 2 != 0 else "Çift"
        # Daha düzenli bir çıktı için:
        print(f"{i+1}. Sayı: {num} -> {durum}")
    print("\n")

    print(f"Ortalama: {sum(numbers)/len(numbers):.2f}")
    print(f"Min: {min(numbers)}")
    print(f"Max: {max(numbers)}")
    
    # Basit Dağılım Kontrolü
    print("\nTekrar Testi (İlk 5):")
    first_five = numbers[:5]
    print(f"İlk 5 sayı: {first_five}")
    
    print("\n--- Test Bitti ---")

if __name__ == "__main__":
    main()
