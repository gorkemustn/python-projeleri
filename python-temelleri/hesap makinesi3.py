print("ilk sayıyı giriniz")
a = int(input())
print("ikinci sayıyı giriniz")
b = int(input())

print("yapmak istediginiz islemi giriniz", "carpma","toplama","cıkartma" ,"bolme")
islem=input()
if islem == "carpma":
    print("carpma isleminin  sonucu= ",a*b)

elif islem == "toplama":
    print("toplama işleminin sonucu=", a+b)

elif islem == "bolme":
    if b == 0:
        print("sayılar sıfıra bölünemez")
    print("bölme işleminin sonucu=", a/b )
