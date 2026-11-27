penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]
print("a. Data awal:", penumpang)

penumpang.append("Jones")
print("b. Setelah Jones bergabung:", penumpang)

penumpang[2] = "Grace"
print("c. Anderson digantikan Grace:", penumpang)

cek_thompson = "Thompson" in penumpang
print("d. Apakah ada penumpang bernama Thompson?:", cek_thompson)

penumpang.sort()
print("e. Setelah diurutkan sesuai abjad:", penumpang)

print("f. Daftar penumpang yang tiba di Yogyakarta:")
for nama in penumpang:
    print("-", nama)

penumpang.clear()
print("g. Kondisi gerbong saat kembali ke Jakarta:", penumpang)
