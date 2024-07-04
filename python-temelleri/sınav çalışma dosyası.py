Adlar=[]
Notlar=[]
print("sınıf mevcudunu giriniz")
mevcut = int(input())

ad =0
nott = 0
sayı = 0
notort = 0
toplamnot = 0

while ad<mevcut:
    print("öğrenci adlarını sırasıyla giriniz")
    A = input()
    Adlar.append(A)
    ad+=1
while nott<mevcut:
    print("öğrenci notlarını sırasıyla giriniz")
    N = int(input())
    Notlar.append(N)
    toplamnot += N
    nott += 1

ort = toplamnot/mevcut

while notort<mevcut:
    if Notlar[notort] >= ort:
        print(Adlar[notort] + ",", Notlar[notort], "notunu alarak", "dersten gecti")

    else:
        print(Adlar[notort], Notlar[notort], "notunu alarak dersten kaldı" )
    notort += 1




