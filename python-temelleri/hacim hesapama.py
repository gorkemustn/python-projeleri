import math

print("hacmi hesaplanması  istediğiniz geometrik şekli seçin")
print("küp,küre,dikdörtgen prizma")

sekil = input()

if sekil == "küp":
    print("küpün kenar uzuluğunu girin")
    a = int(input())
    print("hacim:", a*a*a )

elif sekil == "küre":
    print("kürenin yarıçapını girin")
    r = int(input())

    print("krenin hacmi", (4/3) * math.pi * r )

elif sekil == "dikdörtgen prizma":
    print("prizmanın kenar uzunluklarını giriniz")
    x1 = int(input())
    x2= int(input())
    x3 = int(input())



