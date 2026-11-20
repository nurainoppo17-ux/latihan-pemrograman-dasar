hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "coklat", "kecap"}

print("Hari pertama:", hari_pertama)
print("Hari kedua:", hari_kedua)

hari_kedua.add("keju")
print("b. Hari kedua setelah ditambah 'keju':", hari_kedua)

barang_sama = hari_pertama.intersection(hari_kedua)
print("c. Barang yang dibeli di kedua hari:", barang_sama)

hanya_hari_pertama = hari_pertama.difference(hari_kedua)
print("d. Barang yang hanya dibeli di hari pertama:", hanya_hari_pertama)

hari_pertama.discard("garam") 
print("e. Hari pertama setelah 'garam' dihapus:", hari_pertama)

hanya_hari_kedua = hari_kedua.difference(hari_pertama)
print("f. Barang yang hanya dibeli di hari kedua:", hanya_hari_kedua)

tidak_sama = hari_pertama.symmetric_difference(hari_kedua)
print("g. Barang yang unik/tidak sama di kedua hari:", tidak_sama)

print("h. Keperluan rumah tangga hari pertama:", hari_pertama)

print("i. Keperluan rumah tangga hari kedua:", hari_kedua)