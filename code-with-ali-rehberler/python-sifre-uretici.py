"""Code With Ali — Python ile 16 karakterli rastgele şifre üretici.
Python 3.6+; ek paket gerekmez. Her çalıştırmada yeni bir örnek üretir.
Paylaşılan örnek çıktıları gerçek hesaplarda şifre olarak kullanmayın.
"""
import secrets
import string

karakterler = (
    string.ascii_letters
    + string.digits
    + string.punctuation
)
sifre = "".join(
    secrets.choice(karakterler)
    for _ in range(16)
)
print(sifre)
