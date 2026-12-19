"""Proje 4: JSON yanıtı okumak. İnternetsiz örnek, canlı veri değil."""
import json
from pathlib import Path

DOSYA = Path(__file__).with_name("hava_ornek.json")

def hava_bul(veri, sehir):
    aranan = sehir.strip().lower().replace("i\u0307", "i")
    for kayit in veri:
        ad = kayit["sehir"].lower().replace("i\u0307", "i")
        if ad == aranan:
            return kayit
    return None

def main():
    print("--- Hava Durumu | ÖRNEK VERİ ---")
    try:
        veri = json.loads(DOSYA.read_text(encoding="utf-8"))
        print("Şehirler:", ", ".join(k["sehir"] for k in veri))
        kayit = hava_bul(veri, input("Şehir: "))
        if kayit is None:
            print("Şehir örnek veride bulunamadı.")
        else:
            print(f"{kayit['sehir']}: {kayit['sicaklik_c']} °C, "
                  f"{kayit['durum']}")
            print("Bu değerler kurgusal eğitim verisidir, canlı tahmin değildir.")
    except (OSError, ValueError, KeyError, TypeError) as hata:
        print("Örnek veri okunamadı:", hata)

if __name__ == "__main__":
    main()
