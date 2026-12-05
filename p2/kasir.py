# input
nama = input("nama barang: nasi goreng")
harga = int(input("harga satuan:15000"))
jumlah = int(input("jumlah beli: 3"))
# proses
total = harga*jumlah
diskon = total*0.1
bayar = total - diskon
# output
print(f"{nama} x{jumlah}")
print(f"total : Rp{total:,.of}")
print(f"diskon: Rp{diskon:,.of}")
print(f"bayar: Rp{bayar:,.of}")
