Adlar = []
Notlar = []

ad = 0

mevcut = int(input("Sınıf mevcudunu giriniz: "))
while ad < mevcut:
    ogrenciad = input(f"{ad + 1}. öğrencinin adını giriniz: ")
    Adlar.append(ogrenciad)

    ogrencinot = float(input(f"{ogrenciad} adlı öğrencinin notunu giriniz"))
    Notlar.append(ogrencinot)
    ad += 1

ort = sum(Notlar)/mevcut

ad = 0
while ad < mevcut:
    if Notlar[ad] > ort:
        print(f"{Adlar[ad]} isimli öğrenci dersten geçmiştir ")
    else:
        print(f"{Adlar[ad]} isimli öğrenci dersten kalmıştır ")
    ad += 1