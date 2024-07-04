Ürünler = []
Stok_Miktarı = []
Fiyatlar = []

print("mağazaki ürün sayısını giriniz")
ürün_adet = int(input())

toplam_ürün_adet = 0

for i in range (ürün_adet):
    print(f"{i+1}. ürünün adını giriniz")
    ürün_adı = input()
    Ürünler.append(ürün_adı)

    print(f"{i+1}. ürünün stok miktarını giriniz")
    stok = int(input())
    Stok_Miktarı.append(stok)

    print(f"{i+1}. ürünün fiyatını giriniz")
    fiyat = float(input())
    Fiyatlar.append(fiyat)
    toplam_ürün_adet += stok

for i in range (ürün_adet):
    if Stok_Miktarı[i] > 0:
        print(f"{i+1}. ürün, marketimizde {Stok_Miktarı[i]} adet mevcuttur ve {Fiyatlar[i]} fiyatında satılmaktadır ")

    else:
        print("bu ürün marketimizde mevcut değildir")
print(f"martetteki mevcut ürün sayısı = {toplam_ürün_adet}")

