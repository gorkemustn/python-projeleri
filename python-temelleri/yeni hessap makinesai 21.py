print("hangi işlemi yapmak istiyorsunuz", "toplama", "çıkartma", "çarpma", " bölme")
işlem = input()
if işlem == "toplama":
    print("kaç adet sayı toplanacağını giriniz")
    a = int(input())

    toplam = 0
    for i in range (a):
        sayi= int(input())
        toplam += sayi
    print("sonuç=", toplam )

elif işlem == "çarpma":
    print("çarpılacak sayı adedini giriniz")
    b = int(input())

    çarpım=1
    for i in range (b):
          sayi = int(input())
          çarpım *= sayi
          print("sonuç", çarpım )

elif işlem ==  "çıkarma":
    print("çıkartılacak sayı adedini giriniz")
    c= int(input())
    çıkartma = 0
    for i in range (c):
        sayi = int(input())
        çıkartma -= sayi
        print("sonuç", çıkartma )



