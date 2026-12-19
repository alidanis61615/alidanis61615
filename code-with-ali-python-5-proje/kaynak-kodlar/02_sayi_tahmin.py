"""Proje 2: Döngüler, karşılaştırmalar ve rastgele sayı."""
import random

def ipucu(hedef, tahmin):
    if tahmin < hedef:
        return "Daha büyük bir sayı dene."
    if tahmin > hedef:
        return "Daha küçük bir sayı dene."
    return "Bildin!"

def oyun(hedef=None):
    if hedef is None:
        hedef = random.randint(1, 100)
    deneme = 0
    print("1 ile 100 arasında bir sayı tuttum. Çıkmak için q.")
    while True:
        girdi = input("Tahminin: ").strip().lower()
        if girdi == "q":
            print("Oyun bitti.")
            return
        try:
            tahmin = int(girdi)
        except ValueError:
            print("Bir tam sayı gir.")
            continue
        if not 1 <= tahmin <= 100:
            print("1-100 arasında bir sayı gir.")
            continue
        deneme += 1
        print(ipucu(hedef, tahmin))
        if tahmin == hedef:
            print(f"{deneme} geçerli deneme yaptın.")
            return

if __name__ == "__main__":
    oyun()
