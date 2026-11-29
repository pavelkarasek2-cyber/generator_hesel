import string
import random
from znak import heslo_symbol


print(heslo_symbol)
abeceda = list(string.ascii_lowercase)
specialni = ["=", "/", "@", "#", "!", ".", ".", ","]
cisla = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
abeceda1 = list(string.ascii_uppercase)
mala_pismena = 0
specialni_znak = 0
pocet_cisel = 0
velka_pismena = 0
pocet_znaku_celkem = 0
heslo = []

pokracovat = "ano"
print("Vítejte v programu pro zadávání hesel. Heslo musí mít minimálně 12 znaků")
print("------------------------------------------------------------------------")
while pokracovat == "ano":
    
    mala_pismena = int(input("Zadej pocet malych pismen: "))
    specialni_znak = int(input("Zadej pocet speciálních znaků: "))
    pocet_cisel = int(input("Zadej pocet cisel: "))
    velka_pismena = int(input("Zadej pocet velkých pismen: "))

    pocet_znaku_celkem = mala_pismena + specialni_znak + pocet_cisel + velka_pismena

    if pocet_znaku_celkem < 12:
        print(f"Tvé heslo by mělo málo doporučených znaků. Heslo musí mít minimální počet znaků 12, tovje heslo by mělo {pocet_znaku_celkem}.")
        print("------------------------------------------------------------------------")
        pokracovat = input("Chceš si heslo znovu vytvořit? Ano nebo Ne? ").lower()
        print("------------------------------------------------------------------------")
    else:
        heslo = heslo + random.choices(abeceda, k=mala_pismena)
        heslo = heslo + random.choices(specialni, k=specialni_znak)
        heslo = heslo + random.choices(cisla, k=pocet_cisel)
        heslo = heslo + random.choices(abeceda1, k=velka_pismena)
        random.shuffle(heslo)
        heslo_strin = "".join(heslo)
        print(heslo_strin)
        print("------------------------------------------------------------------------")
        pokracovat = input("Přejete si vytvořit nové heslo? Ano nebo Ne: ").lower()