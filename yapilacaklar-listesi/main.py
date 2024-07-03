import os
from utils import görev_sil, görev_ekle, görevleri_yükle,görevleri_göster,görevleri_kaydet

def ana_program ():
    görevler = görevleri_yükle()
    while True:
        print("To-Do Listesi")
        print("1. görevleri göster")
        print("2. görevleri ekle")
        print("3. görevleri sil")
        print("4. çık ve kaydet ")
        seçim = input("seçimini yapın (1-4).")

        if seçim == "1":
            görevleri_göster(görevler)
        elif seçim == "2":
            yeni_görev = input("yeni görev girin:")
            görev_ekle(görevler, yeni_görev)
        elif seçim == "3":
            görev_numarası = int(input("silinecek görev numarsını girin"))
            görev_sil(görevler, görev_numarası)
        elif seçim == "4":
            görevleri_kaydet(görevler)
            print("görevler kaydedildi, çıkılıyor")
            break
    else:
        print("geçersiz seçim, lütfen geçerli bir komut numarası giriniz")

if __name__ == "__main__":
    ana_program()

