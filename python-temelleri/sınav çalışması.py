# while ile sınıf çalışması yapıyoruz
# adlar notlar için liste aç
# kullanıcıdan sınıf mevcudunu alalım
# kullanıcıdan isim not alacağız bunlar için değişken atayalım
# ortalama için değişken ata ve ortalama al
# kim geçti kim kaldı yazdır

Adlar = []
Notlar = []

print("sınıf mevcudunu giriniz")
mevcut = int(input())

toplamnot = 0
ad = 0
nott = 0

while ad < mevcut:
    print(f"{ad + 1}.öğrencinin isimini sırasıyla giriniz")
    x = input()
    Adlar.append(x)
    ad += 1

while nott < mevcut:
    print(f"{nott + 1}. öğrencinin notunu giriniz")
    y = int(input())
    Notlar.append(y)
    toplamnot += y
    nott += 1

ort = toplamnot / mevcut

for i in range(mevcut):
    if Notlar[i] >= ort:
     print(Adlar[i], "adlı öğrenci", Notlar[i], "notunu alarak dersten geçmiştir" )
    else:
        print(Adlar[i], "adlı öğrenci ", Notlar[i], "notu ile dersten geçememiştir")