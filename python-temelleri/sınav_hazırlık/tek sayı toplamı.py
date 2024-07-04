başlangıç = int(input("başlangıç değerini giriniz"))
bitiş = int(input("bitiş değerini giriniz"))

toplam = 0
for sayı in range(başlangıç, bitiş+1):
    if sayı %2 == 1:
        toplam += sayı
print(f"{başlangıç}, {bitiş}, sayıları arasındaki tek sayıların toplamı=", toplam)
# for daki +1 in nedeni = range deki başlagıç ve bitiş değerini girince bitiş değerinin 1 eksiğini almasıdır