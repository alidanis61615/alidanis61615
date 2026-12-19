"""Proje 1: Değişkenler, koşullar ve fonksiyonlar."""
import math

def hesapla(a, b, islem):
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("Sonlu bir sayı gir.")
    if islem == "+":
        sonuc = a + b
    elif islem == "-":
        sonuc = a - b
    elif islem == "*":
        sonuc = a * b
    elif islem == "/":
        if b == 0:
            raise ValueError("Sıfıra bölünemez.")
        sonuc = a / b
    else:
        raise ValueError("Geçerli işlem seç: + - * /")
    if not math.isfinite(sonuc):
        raise ValueError("Sonuç çok büyük.")
    return sonuc

def main():
    print("--- Hesap Makinesi ---")
    try:
        a = float(input("Birinci sayı: ").replace(",", "."))
        b = float(input("İkinci sayı: ").replace(",", "."))
        islem = input("İşlem (+ - * /): ").strip()
        print(f"Sonuç: {hesapla(a, b, islem):g}")
    except ValueError as hata:
        print("Hata:", hata)

if __name__ == "__main__":
    main()
