menu = {
    "choy": 5000,
    "osh": 30000,
    "somsa": 8000,
    "shashlik": 15000
}

savat = {"choy": 2, "somsa": 3}

jami_summa = 0

for taom, miqdor in savat.items():
    if taom in menu:
        jami_summa += menu[taom] * miqdor

print(f"Umumiy summa: {jami_summa} som")
