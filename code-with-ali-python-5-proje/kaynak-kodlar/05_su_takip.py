"""Proje 5: Kendi uygulaman. Tarih, günlük toplam ve JSON."""
import json
from datetime import date
from pathlib import Path

DOSYA = Path(__file__).with_name("su_kayitlari.json")

def oku(dosya):
    if not dosya.exists():
        return {}
    try:
        veri = json.loads(dosya.read_text(encoding="utf-8"))
    except (OSError, ValueError) as hata:
        raise ValueError("Kayıt okunamadı; dosya korunuyor.") from hata
    if not isinstance(veri, dict) or not all(
        isinstance(gun, str) and type(miktar) is int and miktar >= 0
        for gun, miktar in veri.items()
    ):
        raise ValueError("Kayıt biçimi geçersiz.")
    return veri

def su_ekle(veri, gun, ml):
    if type(ml) is not int or ml <= 0:
        raise ValueError("Pozitif bir tam sayı gir.")
    veri[gun] = veri.get(gun, 0) + ml
    return veri[gun]

def kaydet(dosya, veri):
    gecici = dosya.with_suffix(".tmp")
    gecici.write_text(json.dumps(veri, indent=2), encoding="utf-8")
    gecici.replace(dosya)

def main():
    try:
        veri = oku(DOSYA)
        bugun = date.today().isoformat()
        print("Su Takip - kişisel kayıt defteri (mL)")
        while True:
            print(f"Bugünkü kayıt: {veri.get(bugun, 0)} mL")
            secim = input("1. Ekle  2. Geçmiş  0. Çık: ").strip()
            if secim == "0":
                break
            elif secim == "1":
                try:
                    su_ekle(veri, bugun, int(input("Miktar (mL): ")))
                except ValueError as hata:
                    print("Geçersiz miktar:", hata)
                    continue
                kaydet(DOSYA, veri)
            elif secim == "2":
                for gun in sorted(veri, reverse=True):
                    print(f"{gun}: {veri[gun]} mL")
            else:
                print("Geçersiz seçim.")
    except (ValueError, OSError) as hata:
        print("Hata:", hata)

if __name__ == "__main__":
    main()
