b =  ("merhaba dünya")

print(b.rfind("a"))
print(b.find("b"))
print(b.find("dünya"))

print("*". join("veyseletten"))
# bu fonksiyon verdiğimiz str i istediğimiz şekil ile harflerinden ayırıyor

print(b.count("a"))
#count girilen metinde kaç adet aranan str olduğunu buluyor

print(b.startswith("m"))
print(b.endswith("a"))
#star ve end swift fonksiyonları girilen metinde başlangıç ve bitiş kalime ya da harflerinin doğru yanlış olduğunu kontrol eder

print("adı".ljust(20), "soyadı".ljust(20), "notu".ljust(10), "memleket".ljust(20) )

print("".ljust(20,"-"), "".ljust(20,"-"), "".ljust(10,"-"), "".ljust(20,"-")  )
print("mustafa".ljust(20), "tepeören".ljust(20), "88".rjust(10), "batman".center(20))
# ljust girilenmetinleri sola yaslar ve istediğimiz sayıda yanına boşluk bırakır, rjust ise aynı eşkilde ama sağa yaslar, center ise istediğimiz boşluk sayısını girince yazdığımız metni merkze ortalar
# bu fonksiyonları kullanmamızın sebebi ise projeyi çalıştırdığımızdaki gibi düzewnli bir yazı oluşturmamız gerektiğinde ahengi sağlamaktır.

a = ("        veyseletten       ")
print(a.strip("-"))
print(a.lstrip("*"))
print(a.rstrip("o"))

metin = ("phyton {0} {1} dil")
print(metin.format("çok", "güzel"))





metin2 = ("{0:16} {1:7} {2:10} ")
print(metin2.format("ad soyad", "puan", "ortalama"))
print(metin2.format("-"*16, "-"*10, "-"*10))
print((metin2.format("görkem üstün", "90","88")))




