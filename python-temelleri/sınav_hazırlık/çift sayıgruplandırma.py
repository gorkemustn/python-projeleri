sayılar = []
x = int(input("başlangıç sayısını giriniz: "))
y = int(input("bitiş sayısını gırınız: "))

for i in range(x, y+1):
    if i % 2 == 0:
        sayılar.append(i)
toplam = sum(sayılar)
print(toplam)