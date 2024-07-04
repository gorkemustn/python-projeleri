import math

print("hacmi hesaplanacak şekli giriniz","küp, küre, silindir, sikdörtgen prizma " )

sekil = input()

if sekil== "küp":
  x =  int(input("küpün bir kenar uzunluğunu giriniz"))
  print("küpün hacmi =", x**3 )

elif sekil== "küre":
    x = int(input("kürenin yarıçapını giriniz"))
    print("kürenin hacmi =", x*4/3*math.pi  )

elif sekil== "silindir":
    x = int(input("silindirin yarıçapını giriniz"))
    y = int(input("silindirin yüksekliğini giriniz"))
    print("silindirin hacmi =", math.pi*x**2*y  )

elif sekil =="sikdörtgen prizma":
    x= int(input("dikdörtkenin kısa kenar uzunluğunu giriniz"))
    y = int(input("dikdörtgenin uzun kenar uunluğunu giriniz"))
    h = int(input("dikdörtgenin yüksekliğini giriniz"))
    print("dükdörtgenin hacmi =", x*y*h )
