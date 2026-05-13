class Pilota:
    def __init__(self, nev, csapatnev, nemzetiseg, rajtsz, pontsz):
        self.nev = nev
        self.csapatnev = csapatnev
        self.nemzetiseg = nemzetiseg
        self.rajtsz = rajtsz
        self.pontsz = pontsz


pilotak = []


with open("pilottak.txt", "r", encoding="utf-8") as forrasfajl:
    for sor in forrasfajl:
        nev, csapatnev, nemzetiseg, rajtsz, pontsz = sor.strip().split(";")
        rajtsz = int(rajtsz)
        pontsz = int(pontsz)
        pilotak.append(Pilota(nev, csapatnev, nemzetiseg, rajtsz, pontsz))


szerepel = len(pilotak)

print(f"3.2 feladat: Az állományban {szerepel} pilóta neve szerepel")

print("3.3 feladat: A legtöbb pontot szerző pilóta:")


def legtobb_pont(pilotak):
    pontszam = 0
    legjobb_pilota = None
    for pilota in pilotak:
        if pilota.pontsz > pontszam:
            pontszam = pilota.pontsz
            legjobb_pilota = pilota
        return legjobb_pilota


legjobb_pilota = legtobb_pont(pilotak)
print(f"""Név: {legjobb_pilota.nev}
Csapatnév: {legjobb_pilota.csapatnev}
Nemzetiség: {legjobb_pilota.nemzetiseg}
Rajtszám: {legjobb_pilota.rajtsz}
Összpontszám: {legjobb_pilota.pontsz}""")

beiras = str(input("3.4. feladat: Írjon be egy csapatnevet: "))
for pilota in pilotak:
    if pilota.csapatnev == beiras:
        print(pilota.nev)

spanyolpont = 0
spanyolcsapat = []
for pilota in pilotak:
    if pilota.nemzetiseg == "spanyol":
        spanyolpont += pilota.pontsz
        spanyolcsapat.append(pilota.nev)
        spanyolossz = spanyolpont / len(spanyolcsapat)
print(
    f"3.5 feladat: A spanyolok pilóták átlagos pontszáma: {round(spanyolossz, 2)} pont."
)
