Kitaplar = []
Yazarlar = []
Kopya_sayıları = []

print("kütüphanedeki toplam kitap sayısını giriniz")
Toplam = int(input())

for i in range(Toplam):
    print(f"{i+1}"". kitabın adını  giriniz")
    isim = input()
    Kitaplar.append(isim)

    print(f"{Kitaplar[i]}"" kitabın yazarını giriniz")
    yazar = input()
    Yazarlar.append(yazar)

    print(f"{Kitaplar[i]}"". kitabın kopya sayınısı giriniz")
    sayı = int(input())
    Kopya_sayıları.append(sayı)


for i in range(Toplam):
    if Kopya_sayıları[i] >= 1 :
        print(f"{Kitaplar[i]}"" adlı ,", {Yazarlar[i]}, " yazarına ait kitap, kütüphanemizde", {Kopya_sayıları[i]}, " adet mevcuttur."  )
    else:
        print("kitap kütüphanemizde mevcut değildir.")

        