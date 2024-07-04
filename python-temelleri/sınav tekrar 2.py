Adlar = []
Notlar = []

print("sınıf mevcudunu giriniz")
M = int(input())

for i in range(M):
    print("öğrenci isimlerini sırasıyla giriniz")
    isim = input()
    Adlar.append(isim)

for i in range(M):
    print("öğrenci notlarını sıraesıyla giriniz")
    notlar = int(input())
    Notlar.append(notlar)

toplamnot = sum(Notlar)
ortalama = toplamnot/M

for i in range(M):
    if Notlar[i] >= ortalama:
        print(Adlar[i] + " isimli öğrenci", str(Notlar[i]), "notuyla dersten başarılı olarak geçmiştir")
    elif Notlar[i] < ortalama:
        print(Adlar[i] + " isimli öğrenci", str(Notlar[i]), "notuyla dersten geçememiştir" )





