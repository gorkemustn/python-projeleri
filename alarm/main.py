import datetime
import time

def mevcut_saati_göster():
    şimdi = datetime.datetime.now()
    şu_anki_zaman = şimdi.strftime(("%H:%M:%S"))
    print("mevcut zaman:", şu_anki_zaman)

def alarm_ayarla(alarm_zamanı):
    while True:
        şimdi = datetime.datetime.now()
        şu_anki_zaman = şimdi.strftime("%H:%M")
        if şu_anki_zaman == alarm_zamanı:
            print("Alarm vakti geldi! uyan")
            break
        time.sleep(60)

def ana_program():
    print("saat ve alarm uygulamasına hoş geldiniz")
    while True:
        print("\nMenü:")
        print("1. Mevcut Zamanı Göster")
        print("2. Alarm Ayarla")
        print("3. Çıkış")

        seçim = input("seçiminizi yapın")

        if seçim == "1":
         mevcut_saati_göster()
        elif seçim== "2":
            alarm_zamanı = input("Alarm kuracağınız zamanı giriniz: (SS:DD)")
            alarm_ayarla(alarm_zamanı)
        elif seçim == "3" :
            print("programdan çıkılıyor")
            break
        else:
              print("geçersiz seçim yaptınız lütfen geçerli işlem yapınız")


if __name__ == "__main__":
    ana_program()




