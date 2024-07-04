İsim = []
Notlar = []

#toplamnot = 0
mevcut = int(input("sınıf mevcudunu giriniz: "))

for i in range(mevcut):
    isim = (input(f"{i+1}, öğremcinin adını giriniz: "))
    İsim.append(isim)
    #isim += 1

for i in range(mevcut):
    nott = int(input(f"{İsim[i]}, isimli öğrencinin notunu giriniz: "))
    Notlar.append(nott)

ort = sum(Notlar)/mevcut

for i in range(mevcut):
    if Notlar[i] >= ort:
        print(f"{İsim[i]} adlı öğrenci {Notlar[i]} notuyla dersten geçmiştir ")
    else:
        Notlar[i] < ort
        print(f"{İsim[i]} adlı öğrenci {Notlar[i]} notuyla dersten kalmıştır")





