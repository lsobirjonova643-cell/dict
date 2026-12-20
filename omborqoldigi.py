ombor_qoldigi = {"olma": 40, "nok": 0, "anor": 15, "uzum": 0}

tugagan_mahsulotlar = []

for mahsulot, soni in ombor_qoldigi.items():
    if soni == 0:
        tugagan_mahsulotlar.append(mahsulot)

print(tugagan_mahsulotlar)
