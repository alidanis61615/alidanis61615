# Code With Ali | Kendi ajanını kur — 01

**Hedef → gözlem → araç → karar → rapor**

İlk adımda bir Python dosyasını **çalıştırmadan** inceleyen, yerel ve ücretsiz bir ajan iş akışı kuruyoruz. Bu örnek bir LLM veya gerçek yapay zekâ modeli kullanmaz; kural tabanlı eğitim demosudur. Sonraki bölümde modelin karar mekanizmasına nasıl eklenebileceğini öğreneceğiz.

## Çalıştır

Python 3.10+ ve terminal gerekir. Ek paket, API anahtarı, çevrimiçi servis ve ödeme yok.

```bash
python ajan.py ornek.py
python -m unittest -v
```

Windows'ta `python` yerine `py`, bazı sistemlerde `python3` kullanabilirsin.

## Ne oluyor?

1. Ajan hedefini belirler: Python kodunu incelemek.
2. Sözdizimi kontrolü yapar. Kod bozuksa sonraki araca geçmez.
3. AST (soyut sözdizimi ağacı) aracından fonksiyon ve riskli kalıp gözlemleri çıkarır.
4. Gözlemlerden test önerileri üretir.
5. İzlenen adımları ve raporu gösterir.

Örnek dosyada `ortalama` fonksiyonu boş bir listede hata verir. Ajan normal ve sınır durumlarını test etmeni önerir; **hatanın kendisini otomatik olarak tespit ettiğini iddia etmez.** Statik analiz sınırlıdır.

## Mini görev

- `ornek.py` dosyasına yeni bir fonksiyon ekle.
- Ajanı tekrar çalıştır, raporu karşılaştır.
- `ortalama([])` için ne olması gerektiğine karar ver ve bir test yaz.
- Sözdizimi hatası ekle; ajanın sonraki adımı durdurduğunu gözlemle.

## Seri yol haritası

1. Ajan mantığı ve araç seçimi (bu ders)
2. Python ile model destekli ajan (yerel model seçeneği)
3. Kontrollü hafıza ve araçlar
4. Birden fazla uzmanı birlikte çalıştırma
5. Ajans 61: gerçek iş akışlarının perde arkası

Bu eğitim demosu Ajans 61 üretim sisteminin kaynak kodu değildir. Dosyalar yerel okunur; kodu çalıştırmaz, dosya değiştirmez ve ağ isteği göndermez.

**Code With Ali** · [Instagram](https://www.instagram.com/thecodewithali_/)

Bu eğitim için oluşturulan örnek kodu öğrenme, deneme ve uyarlama amacıyla kullanabilirsin.
