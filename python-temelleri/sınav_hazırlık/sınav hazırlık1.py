başlangıç = int(input("başlangıç değerini giriniz:"))
bitiş = int(input("bitiş değerini giriniz:"))

toplam = 0
for sayı in range(başlangıç, bitiş):
    if sayı % 2 == 0:
        toplam += sayı
print(f"{başlangıç}, { bitiş}, sayıları arasındaki çift sayıların toplamı = ", toplam)