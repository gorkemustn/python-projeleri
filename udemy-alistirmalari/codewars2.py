import random

def karışım(kelime):
    harfler = list(kelime)
    random.shuffle(harfler)
    karışık_kelime = ''.join(harfler)
    return karışık_kelime

def main():
    kelime = input("bir kelime giriniz")
    karışık_kelime = karışım(kelime)
    print("sonuç =", karışık_kelime)

if __name__ == "__main__":
    main()