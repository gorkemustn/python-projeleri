Kitaplar = []
Yazarlar = []
Kopya_adet = []

print("kütüphanedeki toplam kitap sayısını giriniz")
K = int(input())
Toplam_kitap_sayısı = 0

for i in range (K):
    print(f"{i+1}.kitabın adını giriniz")
    kitap_adı = input()
    Kitaplar.append(kitap_adı)

    print(f"{i+1}.kitabın yazarını giriniz")
    yazar_adı = input()
    Yazarlar.append(yazar_adı)

    print(f"{i+1}.kitabın kopya adedini giriniz ")
    kopyasayısı = int(input())
    Kopya_adet.append(kopyasayısı)
    Toplam_kitap_sayısı += kopyasayısı

for i in range (K):
    if Kopya_adet[i] > 0:
        print(f"{i+1}. {Yazarlar[i]} adlı yazarın {Kitaplar[i]} adlı kitabı, {Kopya_adet[i]} adetinde kütüphanemizde mevcuttur  ")

    else:
        print("kitap kütüphanemizde mevcut değildir")
print(f"toplam kitap adetimiz = {Toplam_kitap_sayısı} ")