print("hafta ici icin hi /hafta sonu icin hs")
per = input()

if per == "hi":
    print("1-5 arasi bir sayi giriniz")
    gun = int(input())
    if gun == 1:
        print("pazartesi")
    elif gun == 2:
        print("sali ")

    elif gun == 3:
        print("carsamba")

    elif gun == 4:
        print("persembe")
    elif gun == 5:
        print("cuma")
    else:
        ("gecerli bir sayi giriniz 1-5")
elif per == "hs":
    print("6 ya da 7")
gun2 == int(input())
if gun2 == 6:
    print("cumartesi")
else:
    print("pazar")