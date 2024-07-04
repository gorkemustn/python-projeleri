
Sayı = []
adet = int(input("kaç adet sayı toplamak istiyorsunuz:"))
toplamsayı = 0
for i in range(adet):
    print(f"{i+1}. sayıyı giriniz")
    sayı = int(input())
    Sayı.append(sayı)
toplamsayı = sum(Sayı)
print("girilen sayıların toplamı = ", toplamsayı)





