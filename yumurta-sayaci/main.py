import tkinter as tk
import time
from playsound import playsound

yumurta_sureleri = {
    'çok az haşlanmış': 3,
    'az haşlanmıi' : 5,
    'orta haşlanmış': 7,
    'çok haşlanmış' : 10,
}

def alarmcalar ():
    playsound('popular-alarm-clock-sound-effect.mp3')

def baslat_zamanlayıcı():
    secilen_seviye = secim.get()
    if secilen_seviye in yumurta_sureleri:
        sure = yumurta_sureleri[secilen_seviye]
        baslangıc_label.config (text =f"Yumurta haşlanıyor... {secilen_seviye} için {sure} dakika")
        pencerem.after(sure * 60000,alarmcalar)
        pencerem.after(sure * 6000,zamanlayıcı_bitti)
    else:
        baslangıc_label.config(text="lütfen bir haşlama seviyesi seçin")

def zamanlayıcı_bitti():
    baslangıc_label.config(text="haşlama süresi doldu, yumurtaları alabilirsin")

pencerem = tk.Tk()
pencerem.title("Yumurta Haşlama Timer")
pencerem.geometry("400*300")

baslık_label = tk.Label(pencerem, text="Yumurta Haşlama Timer", font=("Helvetica",16))
baslık_label.pack(pady=20)

secim = tk.StringVar(value="seviye seçin")
secim_menu = tk.OptionMenu(pencerem, secim, *yumurta_sureleri.keys())
secim_menu.pack(pady=10)

baslat_button = tk.Button(pencerem, text="başlat", command=baslat_zamanlayıcı, bg="lightblue", font=("helvetica",12))
baslat_button.pack(pady=10)

baslangic_label = tk.Label(pencerem, text="", font=("Helvetica", 12))
baslangic_label.pack(pady=20)

pencerem.mainloop()