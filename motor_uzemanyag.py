print("1. feladat: Motor Üzemanyag")

korok = int(input("Körök száma: "))
atlag = float(input("Átlagos fogyasztás körönként (liter): "))
tartaly = int(input("Üzemanyagtartály mérete (liter): "))

kell = korok * atlag

print(f"A versenyhez szükséges üzemanyag: {kell} ")

if kell < tartaly:
    print("A tartály elegendő a versenyhez!")
elif kell > tartaly:
    megkell = kell - tartaly
    print(f"A tartály NEM elegendő! Még {megkell} liter üzemanyag szükséges.")


