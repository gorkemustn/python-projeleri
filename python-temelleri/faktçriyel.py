def toplam(x):
    if x <= 1:
        return x
    else:
        return x+toplam(x-1)

sayi = 20
print("sonuç=", toplam(sayi))
