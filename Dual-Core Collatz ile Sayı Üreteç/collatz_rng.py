import time

class CollatzRNG:
    def __init__(self, seed=None):
        """
        Başlangıç tohumunu (seed) kullanarak üreteci hazırlar.
        Eğer seed verilmezse şimdiki zamanı kullanır.
        """
        if seed is None:
            seed = int(time.time() * 1000)
        
        # Sıfır veya negatif seedleri pozitife çevirelim, çünkü Collatz genelde pozitif tamsayılarla tanımlıdır.
        seed = abs(seed)
        if seed == 0:
            seed = 123456789 # Yedek seed

        self.state_a = seed
        # state_b'yi state_a'dan biraz farklı başlatıyoruz ki aynı yörüngeye girmesinler (hemen).
        self.state_b = seed + 0xDEADBEEF 

    def _collatz_step(self, n):
        """Tekil bir Collatz adımı uygular."""
        if n % 2 == 1: # Tek ise 3x+1
            return 3 * n + 1
        else: # Çift ise x/2
            return n // 2

    def _mix_states(self):
        """
        İki durumu birbiriyle etkileşime sokar.
        Bu adım, döngülerin kırılmasını ve kaosun artmasını sağlar.
        """
        # Eğer sayılar çok küçüldüyse (Collatz döngüsüne girdiyse: 4-2-1)
        # Onları yeniden canlandır.
        if self.state_a <= 5:
            self.state_a += self.state_b + 7
        if self.state_b <= 5:
            self.state_b += self.state_a + 13

        # XOR tabanlı basit bir karıştırma (Collatz dışı ama RNG için gerekli entropi transferi)
        # Ancak kullanıcının 'algoritmalarımızın farklı olması gerekiyor' şartına uymak için
        # burada sadece toplama/çıkarma/mod gibi basit matematiksel işlemlerle gidelim.
        
        # Karşılıklı etkileşim:
        self.state_a = (self.state_a + self.state_b)
        # Sayıların aşırı büyümesini engellemek için isteğe bağlı bir üst sınır (Python integers sınırsızdır ama performans için kısıtlayabiliriz)
        # Şimdilik sınırsız bırakıyoruz, sadece çıktı alırken modlayacağız.

    def generate(self, min_val, max_val):
        """
        min_val (dahil) ve max_val (dahil) arasında rastgele bir sayı döndürür.
        """
        # Adım 1: Her iki state için Collatz kuralını uygula
        self.state_a = self._collatz_step(self.state_a)
        self.state_b = self._collatz_step(self.state_b)

        # Adım 2: Durumları karıştır ve gerekirse kurtar
        if self.state_a <= 5 or self.state_b <= 5:
             self._mix_states()
        
        # Eğer durumlar hala 1'e takıldıysa manuel müdahale (Collatz'ın doğası gereği kaçınılmaz)
        # Bu kısım "farklı algoritma" özelliğinin bir parçası.
        if self.state_a == 1 and self.state_b == 1:
            self.state_a = int(time.time() % 1000) + 7
            self.state_b = self.state_a * 3 + 1

        # Çıktı üretimi
        # İki state'in toplamının modunu alarak aralığa sığdırıyoruz.
        raw_val = self.state_a + self.state_b
        range_size = max_val - min_val + 1
        return min_val + (raw_val % range_size)

if __name__ == "__main__":
    # Basit test
    rng = CollatzRNG(seed=98765)
    print("10 adet rastgele sayı (1-100 arası):")
    for _ in range(10):
        print(rng.generate(1, 100), end=" ")
    print()
