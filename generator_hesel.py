import string

abeceda = list(string.ascii_lowercase)
specialni = ["=", "/", "@", "#", "!", ".", ".", ","]
cisla = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
abeceda1 = list(string.ascii_uppercase)
mala_pismena = 0
specialni_znak = 0
pocet_cisel = 0
velka_pismena = 0

print("Vítejte v programu pro zadávání hesel. Heslo musí mít minimálně 12 znaků")
print("------------------------------------------------------------------------")
mala_pismena = int(input("Zadej pocet malych pismen: "))
specialni_zank = int(input("Zadej pocet speciálních znaků: "))
pocet_cisel = int(input("Zadej pocet cisel: "))
velka_pismena = int(input("Zadej pocet velkých pismen: "))