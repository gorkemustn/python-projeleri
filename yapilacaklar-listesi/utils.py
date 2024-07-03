def görevleri_yükle(dosya_adı= "todo_list.txt"):
    try:
        with open(dosya_adı,"r") as dosya:
            görevler = dosya.readlines()
            görevler = [görev.strip() for görev in görevler]
            return görevler
    except FileNotFoundError:
        return []

def görevleri_kaydet( görevler, dosya_adı = "todo_list.txt"):
        with open(dosya_adı, "w") as dosya:
            for görev in görevler:
                dosya.write(görev + "/n")

def görevleri_göster(görevler):
    if not görevler:
        print("hiç görev yok")
    else:
        for i, görev in enumerate(görevler, 1):
            print(f"{i}. {görev}")

def görev_ekle (görevler, yeni_görev):
    görevler.append(yeni_görev)
    print(f"görev eklendi,{yeni_görev} ")

def görev_sil (görevler, görev_numarası):
    try:
        silinen_görev = görevler.pop(görev_numarası - 1)
        print(f"görev silindi {silinen_görev}")
    except IndexError:
        print("geçersiz görev numaraası")

