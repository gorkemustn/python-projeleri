print("birbiri arasnda dönüşüm yapmak istediğiniz sıcaklık ölçü birimlerini giriniz")
print("fahrenheit, celcius, kelvin ")

x1 = input()
x2 = input()

if x1== "fahrenheit":
    print("fahrenheit derecesini giriniz")
    derece1 = int(input())
    if x2 == "celcius":
        print("fahrenheit -> celcius sonucu =", (derece1-32)/1.8 )
    elif x2== "kelvin":
     print("fahrenheit -> kelvin sonucunuz=", (derece1-32) *  5/9 + 273.15)

elif x1== "celcius":
    print("celcius derecesini giriniz")
    derece1 = int(input())
    if x2== "fahrenheit":
        print("celcius -> fahrenheit sonucunuz=", derece1*1.8 + 32 )




