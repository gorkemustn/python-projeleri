print("faktöriyel hesaplama")

a = int(input("faktöriyeli hesaplanacak sayıyı giriniz"))

f = 1

for i in range(1 , a+1):
    f = f * i

print("faktöriyel sonucu =", f)
