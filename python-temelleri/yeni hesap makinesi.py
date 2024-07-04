def toplama (sayilar):
    return sum(sayilar)

def cikarma (sayilar):
    result = sayilar[0]
    for sayi in sayilar[1:]:
        result -= sayi
    return result

def carpma (sayilar):
    result = 1
    for sayi in sayilar :
        result *= sayi
    return result

def hesapmakinesi () :
 print("yapmak istediğiniz işlemi seçin ")
 print("çarpma için 1")
 print("toplama için 2")
 print("çıkarma için 3")

 secim = input("işlem numarasını girin")
 if secim not in ["1", "2", "3", "4"]:
     print("geçersiz işlem numarası")
     return

 sayiadedi = int(input("işlem yapmak istediğiniz sayı adedi"))
 sayilar = []

 for i in range (sayiadedi):
     sayi = int(input())
     sayilar.append(sayi)

 if secim == "1":
     print("sonuç=", carpma(sayilar) )
 elif secim == "2":
     print("sonuç=", toplama(sayilar))
 elif secim == "3":
     print("sonuç=", cikarma(sayilar) )

hesapmakinesi()





