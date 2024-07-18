import random

def karışım(kelime):
    harfler = list(kelime)
    random.shuffle(harfler)
    karışık_kelime = ''.join(harfler)
    return (karışık_kelime)

def main():
    print("kelimeyi giriniz")
    x = input()
    y  = karışım(x)
    print("sonuç=", y)
if __name__ == "__main__":
        main()