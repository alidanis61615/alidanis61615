"""Python standart unittest ile eğitim paketinin temel kontrolleri."""
import importlib
import json
import tempfile
import unittest
from pathlib import Path

hesap = importlib.import_module("01_hesap_makinesi")
tahmin = importlib.import_module("02_sayi_tahmin")
gorev = importlib.import_module("03_gorev_takip")
hava = importlib.import_module("04_hava_durumu")
su = importlib.import_module("05_su_takip")

class ProjeTestleri(unittest.TestCase):
    def test_hesap_dort_islem(self):
        for op, sonuc in [("+", 15), ("-", 9), ("*", 36), ("/", 4)]:
            self.assertEqual(hesap.hesapla(12, 3, op), sonuc)
    def test_hesap_sifira_bolme(self):
        with self.assertRaises(ValueError):
            hesap.hesapla(1, 0, "/")
    def test_hesap_gecersiz_islem(self):
        with self.assertRaises(ValueError):
            hesap.hesapla(1, 2, "?")
    def test_hesap_gecersiz_sayi(self):
        with self.assertRaises(ValueError):
            hesap.hesapla(float("nan"), 2, "+")
    def test_tahmin_ipuclari(self):
        self.assertIn("büyük", tahmin.ipucu(50, 20))
        self.assertIn("küçük", tahmin.ipucu(50, 80))
        self.assertEqual(tahmin.ipucu(50, 50), "Bildin!")
    def test_gorev_kalici_kayit(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "gorevler.json"
            self.assertEqual(gorev.oku(p), [])
            g = [{"baslik": "Python çalış", "tamam": True}]
            gorev.kaydet(p, g)
            self.assertEqual(gorev.oku(p), g)
    def test_gorev_bozuk_veri(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "gorevler.json"
            p.write_text("{")
            with self.assertRaises(ValueError):
                gorev.oku(p)
            self.assertEqual(p.read_text(), "{")
    def test_hava_ornek(self):
        v = json.loads(hava.DOSYA.read_text(encoding="utf-8"))
        self.assertEqual(hava.hava_bul(v, "istanbul")["sicaklik_c"], 12)
        self.assertIsNone(hava.hava_bul(v, "Ankara"))
    def test_su_toplam(self):
        v = {}
        self.assertEqual(su.su_ekle(v, "2026-12-19", 250), 250)
        self.assertEqual(su.su_ekle(v, "2026-12-19", 100), 350)
        self.assertEqual(su.su_ekle(v, "2026-12-20", 200), 200)
    def test_su_gecersiz_miktar(self):
        with self.assertRaises(ValueError):
            su.su_ekle({}, "2026-12-19", -1)
    def test_su_kalici_kayit(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "su_kayitlari.json"
            self.assertEqual(su.oku(p), {})
            su.kaydet(p, {"2026-12-19": 250})
            self.assertEqual(su.oku(p), {"2026-12-19": 250})

if __name__ == "__main__":
    unittest.main()
