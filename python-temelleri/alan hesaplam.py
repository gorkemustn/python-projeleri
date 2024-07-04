import math

print("alanı hesaplanacak şekli seçin")
print("kare, daire, dikdörtgen, üçgen")
şekil = input()

if şekil== "kare":
    print("karenin bir kenar uzunluğunu giriniz")
    x =  int(input())
    print("karenin alan =", x**2 )

elif şekil== "daire":
    print("dairenin yarıçapını giriniz")
    x = int(input())
    print("dairenin alanı=", math.pi * x**2 )

elif şekil == "dikdörtgen":
    print("dikdörtgenin bir kısa bir de uzun kenarlarını giriniz")
    x = int(input())
    y = int(input())
    print("dikdörtgenin alanı=", x*y )

elif şekil == "üçgen":
    print("üçgenin taban uzunluğunu ve  yüksekliğini giriniz")
    x = int(input())
    h = int(input())
    print("üçgenin alanı=", x*h/2 )