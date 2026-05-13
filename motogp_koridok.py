print("2.feladat: MotoGP Köridő")
import random

def gyors_kor(ido_mp):
    if ido_mp < 105:
        return True
    else:
        return False

jobbmint = 0

for i in range(120):
    ido = random.randint(96, 119)
    eredmeny = gyors_kor(ido)
    if eredmeny == True:
        jobbmint += 1

print(f"A 120 körből {jobbmint} volt 105 másodpercnél gyorsabb.")
print(f"Ez az összes kör {round((jobbmint/120)*100,2)}%-a.")