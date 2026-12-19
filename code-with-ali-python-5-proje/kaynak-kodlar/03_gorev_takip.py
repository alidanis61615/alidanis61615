"""Proje 3: Listeler, sözlükler, JSON ve kalıcı kayıt."""
import json
from pathlib import Path

DOSYA = Path(__file__).with_name("gorevler.json")

def oku(dosya):
    if not dosya.exists():
        return []
    try:
        veri = json.loads(dosya.read_text(encoding="utf-8"))
    except (OSError, ValueError) as hata:
        raise ValueError("Kayıt okunamadı; dosya korunuyor.") from hata
    if not isinstance(veri, list) or not all(
        isinstance(g, dict) and isinstance(g.get("baslik"), str)
        and type(g.get("tamam")) is bool for g in veri
    ):
        raise ValueError("Görev dosyasının biçimi geçersiz.")
    return veri

def kaydet(dosya, gorevler):
    gecici = dosya.with_suffix(".tmp")
    gecici.write_text(json.dumps(gorevler, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    gecici.replace(dosya)

def listele(gorevler):
    if not gorevler:
        print("Henüz görev yok.")
    for i, g in enumerate(gorevler, start=1):
        durum = "x" if g["tamam"] else " "
        print(f"{i}. [{durum}] {g['baslik']}")

def main():
    try:
        gorevler = oku(DOSYA)
        while True:
            print("\n1. Listele  2. Ekle  3. Tamamla  4. Sil  0. Çık")
            secim = input("Seçim: ").strip()
            if secim == "0":
                break
            elif secim == "1":
                listele(gorevler)
            elif secim == "2":
                baslik = input("Görev: ").strip()
                if not baslik:
                    print("Görev boş olamaz.")
                    continue
                gorevler.append({"baslik": baslik, "tamam": False})
                kaydet(DOSYA, gorevler)
            elif secim in ("3", "4"):
                listele(gorevler)
                try:
                    i = int(input("Görev numarası: ")) - 1
                except ValueError:
                    print("Geçerli numara gir.")
                    continue
                if not 0 <= i < len(gorevler):
                    print("Görev bulunamadı.")
                    continue
                if secim == "3":
                    gorevler[i]["tamam"] = True
                elif input("Silinsin mi? (e/h): ").strip().lower() == "e":
                    gorevler.pop(i)
                else:
                    continue
                kaydet(DOSYA, gorevler)
            else:
                print("Geçersiz seçim.")
    except (ValueError, OSError) as hata:
        print("Hata:", hata)

if __name__ == "__main__":
    main()
