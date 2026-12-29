"""Code With Ali — 01: Model kullanmadan ajan iş akışını öğren."""
import argparse
import ast
from pathlib import Path


def incele(kod: str) -> dict:
    """Kaynak kodu çalıştırmadan gözlemle, araç seç ve raporla."""
    adimlar = ["Hedef: Python kodunu incele", "Araç: sözdizimi kontrolü"]
    try:
        agac = ast.parse(kod)
    except SyntaxError as hata:
        return {
            "adimlar": adimlar,
            "bulgular": [f"Sözdizimi hatası: satır {hata.lineno}: {hata.msg}"],
            "oneriler": ["Hatayı düzelt, sonra yeniden incele."],
        }

    adimlar.append("Araç: AST ile fonksiyon ve riskli kalıpları incele")
    fonksiyonlar = sorted({
        dugum.name for dugum in ast.walk(agac)
        if isinstance(dugum, (ast.FunctionDef, ast.AsyncFunctionDef))
    })
    bulgular = [f"Fonksiyonlar: {', '.join(fonksiyonlar) or 'yok'}"]
    for dugum in ast.walk(agac):
        if isinstance(dugum, ast.Call) and isinstance(dugum.func, ast.Name):
            if dugum.func.id in {"eval", "exec"}:
                bulgular.append(
                    f"Satır {dugum.lineno}: {dugum.func.id} kullanımı; "
                    "güvenilmeyen girdiyi çalıştırma."
                )
        if isinstance(dugum, ast.ExceptHandler) and dugum.type is None:
            bulgular.append(f"Satır {dugum.lineno}: genel except; beklenen hata türünü belirt.")
    adimlar.append("Karar: bulgulara göre test önerilerini oluştur")
    oneriler = [f"{ad} için normal ve sınır durumları test et." for ad in fonksiyonlar]
    if not oneriler:
        oneriler = ["Beklenen giriş ve çıktı için en az bir test yaz."]
    return {"adimlar": adimlar, "bulgular": bulgular, "oneriler": oneriler}


def main() -> None:
    parser = argparse.ArgumentParser(description="Yerel, model gerektirmeyen kod inceleme ajanı demosu")
    parser.add_argument("dosya", type=Path, help="İncelenecek .py dosyası")
    args = parser.parse_args()
    if args.dosya.suffix.lower() != ".py":
        parser.error("Bir .py dosyası seç.")
    try:
        with args.dosya.open("rb") as dosya:
            veri = dosya.read(100_001)
        if len(veri) > 100_000:
            parser.error("Demo en fazla 100 KB kaynak dosya kabul eder.")
        kod = veri.decode("utf-8")
    except (OSError, UnicodeError) as hata:
        parser.error(f"Dosya okunamadı: {hata}")
    sonuc = incele(kod)
    for anahtar, baslik in [
        ("adimlar", "İZLENEN ADIMLAR"),
        ("bulgular", "BULGULAR"),
        ("oneriler", "TEST ÖNERİLERİ"),
    ]:
        print(f"\n{baslik}")
        for satir in sonuc[anahtar]:
            print(f"  - {satir}")
    print("\nNot: Bu sınırlı statik analizdir; hatasızlık veya güvenlik garantisi vermez.")


if __name__ == "__main__":
    main()
