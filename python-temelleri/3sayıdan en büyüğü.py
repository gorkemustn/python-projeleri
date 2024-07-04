print("ilk sayıyı  giriniz")
sayi1 = int(input())

print("ikinci sayıyı giriniz")
sayi2 = int(input())

print("üçüncü sayıyı giriniz")
sayi3 = int(input())

if sayi1 > sayi2:
   if sayi1 > sayi3:
     print("en büyük sayı birinci sayıdır")

if sayi2>sayi1:
    if sayi2>sayi3:
        print("en büyük sayı ikinci sayıdır ")

if sayi3>sayi1:
    if sayi3>sayi2:
        print("en büyük sayı üçüncü sayıdır")
