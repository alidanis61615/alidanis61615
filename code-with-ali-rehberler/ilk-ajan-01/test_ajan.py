import unittest
from ajan import incele


class AjanTest(unittest.TestCase):
    def test_normal_kod(self):
        sonuc = incele("def topla(a, b):\n    return a + b")
        self.assertIn("Fonksiyonlar: topla", sonuc["bulgular"])
        self.assertTrue(any("topla" in s for s in sonuc["oneriler"]))

    def test_sozdizimi_hatasi(self):
        sonuc = incele("def bozuk(:")
        self.assertIn("Sözdizimi hatası", sonuc["bulgular"][0])
        self.assertEqual(len(sonuc["adimlar"]), 2)

    def test_riskli_kaliplar(self):
        sonuc = incele("try:\n    eval('1+1')\nexcept:\n    pass")
        self.assertTrue(any("eval" in s for s in sonuc["bulgular"]))
        self.assertTrue(any("genel except" in s for s in sonuc["bulgular"]))

    def test_kodu_calistirmaz(self):
        sonuc = incele("raise RuntimeError('çalıştırılmamalı')")
        self.assertIn("Fonksiyonlar: yok", sonuc["bulgular"])

    def test_bos_kod(self):
        self.assertTrue(incele("")["oneriler"])

    def test_async_fonksiyon(self):
        self.assertIn("Fonksiyonlar: getir", incele("async def getir(): pass")["bulgular"])


if __name__ == "__main__":
    unittest.main()
