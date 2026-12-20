matn = "assalom"
harflar_soni = {}

for harf in matn:
    harflar_soni[harf] = harflar_soni.get(harf, 0) + 1

print(harflar_soni)
