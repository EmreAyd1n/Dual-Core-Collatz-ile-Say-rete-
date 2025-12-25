from collatz_rng import CollatzRNG
import time

class DebugCollatzRNG(CollatzRNG):
    def generate_with_log(self, min_val, max_val):
        """
        Sayı üretirken arka planda neler olduğunu (3x+1 ve x/2 kullanıldığını)
        adım adım ekrana yazar.
        """
        print(f"\n--- Yeni Sayı Üretimi Başlıyor ---")
        print(f"Mevcut İç Durumlar: StateA={self.state_a}, StateB={self.state_b}")
        
        # State A için işlem
        old_a = self.state_a
        is_odd_a = (old_a % 2 != 0)
        rule_a = "3x+1" if is_odd_a else "x/2"
        
        # Collatz adımı (Orijinal sınıftan çağırıyoruz)
        self.state_a = self._collatz_step(self.state_a)
        
        print(f"StateA ({old_a}): {'Tek' if is_odd_a else 'Çift'} -> {rule_a} uygulandı -> Yeni StateA: {self.state_a}")
        
        # State B için işlem
        old_b = self.state_b
        is_odd_b = (old_b % 2 != 0)
        rule_b = "3x+1" if is_odd_b else "x/2"
        
        self.state_b = self._collatz_step(self.state_b)
        
        print(f"StateB ({old_b}): {'Tek' if is_odd_b else 'Çift'} -> {rule_b} uygulandı -> Yeni StateB: {self.state_b}")

        # Karıştırma (Varsa)
        if self.state_a <= 5 or self.state_b <= 5:
             print("! Uyarı: Sayılar çok küçüldü/döngüye girdi, karıştırma (mixing) yapılıyor...")
             self._mix_states()
             print(f"Karışım Sonrası: StateA={self.state_a}, StateB={self.state_b}")
        
        raw_val = self.state_a + self.state_b
        range_size = max_val - min_val + 1
        result = min_val + (raw_val % range_size)
        
        print(f"Hesap: ({self.state_a} + {self.state_b}) % {range_size} + {min_val} = {result}")
        return result

def main():
    print("Algoritmanın 3x+1 (Tek) ve x/2 (Çift) kurallarını nasıl kullandığının kanıtı:\n")
    rng = DebugCollatzRNG(seed=12345)
    
    for i in range(3):
        rng.generate_with_log(1, 100)

if __name__ == "__main__":
    main()
