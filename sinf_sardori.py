ovozlar = ["ali", "vali", "ali", "aziza", "ali"]


natija = {}
for nomzod in ovozlar:
    natija[nomzod] = natija.get(nomzod, 0) + 1

golib = ""
eng_kop_ovoz = 0

for nomzod, soni in natija.items():
    if soni > eng_kop_ovoz:
        eng_kop_ovoz = soni
        golib = nomzod

print(f"{golib} {eng_kop_ovoz} ovoz")
