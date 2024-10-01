import random
import string

def şifre_oluşturucu():

        uzunluk = int(input("şifre uzunluğunu girin: "))
        büyük_harf = input("şifre içeriğinde büyük harf kullanmak istermisiniz? (e/h)").lower() == 'e'
        küçük_harf = input("şifre içeriğinde küçük harf kullanmak istermisiniz? (e/h)").lower() == 'e'
        özel_karakter = input("şifre içinde özel karakterler kullanmak istermisiniz? (e/h) ").lower() == 'e'
        rakam = input("şifre içinde rakam kullanmak istermisiniz? (e/h)").lower() == 'e'

        karakterler = ''
        if büyük_harf:
            karakterler += string.ascii_uppercase
        if küçük_harf:
            karakterler += string.ascii_lowercase
        if özel_karakter:
            karakterler += string.punctuation
        if rakam:
            karakterler += string.digits

        if not karakterler:
            print("en az bir adet karakter türü seçmelisiniz")
            return

        şifre = ''.join(random.choice(karakterler) for _ in range(uzunluk))
        print("şifreniz :", şifre)
şifre_oluşturucu()
