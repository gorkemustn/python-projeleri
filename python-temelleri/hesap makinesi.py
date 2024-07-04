print("işlem yapmak istediğiniz ilk sayıyı girin")
sayi1 = int(input())

print("işlem yapmak istediğiniz ikinci sayıyı girin")
sayi2 = int(input())

print("yapmak istediğiniz işlemi seçin ")
print("çarpma, bölme, toplama, çıkarma")

islem = input()

if islem == "çarpma":
   print(sayi1*sayi2)

elif islem == "toplama":
    print(sayi1+sayi2)

elif islem == "çıkarma":
    print(sayi1-sayi2)

elif islem == "bölme":
    if sayi2 == 0:
        print("sayılar sıfıra bölünemez")
    print(sayi1/sayi2)








