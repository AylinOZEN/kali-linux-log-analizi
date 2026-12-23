import customtkinter as ctk
from PIL import Image
from tkinter import Canvas

##### SÜRE DÜĞMESİ İŞLEVLERİ #####
def sure_arttir():
    try:
        sure = int(sure_kutusu.get())
    except ValueError:
        return
    sure += 1
    sure_kutusu.delete(0, "end")
    sure_kutusu.insert(0, (str(sure)))

def sure_azalt():
    try:
        sure = int(sure_kutusu.get())
    except ValueError:
        return
    if sure <=1:
        return
    sure -= 1 
    sure_kutusu.delete(0, "end")
    sure_kutusu.insert(0, (str(sure)))

##### SÜRE OKLARI TIKLAMA İŞLEVLERİ #####
def sure_okuna_bas(olay):
    if olay.y < 12:
        sure_oklari.itemconfigure("arttir", fill="#43D9E6")
        sure_arttir()
    else:
        sure_oklari.itemconfigure("azalt", fill="#43D9E6")
        sure_azalt()

def sure_okunu_birak(olay):
    sure_oklari.itemconfigure("arttir", fill="#D5E5EF")
    sure_oklari.itemconfigure("azalt", fill="#D5E5EF")

##### EŞİK DÜĞMESİ İŞLEVLERİ #####
def esik_arttir():
    try:
        esik = int(esik_kutusu.get())
    except ValueError:
        return
    esik += 1
    esik_kutusu.delete(0, "end")
    esik_kutusu.insert(0, (str(esik)))

def esik_azalt():
    try:
        esik = int(esik_kutusu.get())
    except ValueError:
        return
    if esik <=1:
        return
    esik -= 1 
    esik_kutusu.delete(0, "end")
    esik_kutusu.insert(0, (str(esik)))

##### EŞİK OKLARI TIKLAMA İŞLEVLERİ #####
def esik_okuna_bas(olay):
    if olay.y < 12:
        esik_oklari.itemconfigure("arttir", fill="#43D9E6")
        esik_arttir()
    else:
        esik_oklari.itemconfigure("azalt", fill="#43D9E6")
        esik_azalt()

def esik_okunu_birak(olay):
    esik_oklari.itemconfigure("arttir", fill="#D5E5EF")
    esik_oklari.itemconfigure("azalt", fill="#D5E5EF")

##### PENCERE AYARLARI #####
pencere = ctk.CTk(fg_color="#061724")
pencere.title("Linux Loglarında Şüpheli Giriş Tespiti")
pencere.geometry("1000x650")
pencere.columnconfigure(0, weight=1)

##### BAŞLIK ALANI VE YAZISI #####
baslik_alani = ctk.CTkFrame(pencere, fg_color="transparent")
baslik_alani.grid(row=0, column=0, sticky="ew", padx=15, pady=10)  
baslik_yazisi = ctk.CTkLabel(baslik_alani, text="Linux Log Analizi", text_color="white", font=("Georgia", 28, "bold"))
baslik_yazisi.grid(row=0, column=2, sticky="w", padx=10, pady=(0, 2)) 

##### BAŞLIK ALTINDAKİ AÇIKLAMA #####
alt_aciklama = ctk.CTkLabel(baslik_alani, text="Şüpheli giriş denemelerinin tespiti", text_color="#A8B8C8", font=("Georgia", 14, "italic"))
alt_aciklama.grid(row=1, column=2, sticky="w", padx=10, pady=0)

##### BAŞLIK AYIRICI #####
baslik_ayirici = ctk.CTkFrame(baslik_alani, width=2, height=50, fg_color="#43D9E6", corner_radius=0)
baslik_ayirici.grid(row=0, column=1, padx=10, pady=5, rowspan=2)

##### KALKAN SİMGESİ #####
kalkan_dosyasi = Image.open('kalkan.png')
kalkan_gorseli = ctk.CTkImage(light_image= kalkan_dosyasi, dark_image= kalkan_dosyasi, size=(60, 60))
kalkan_etiketi = ctk.CTkLabel(baslik_alani, image= kalkan_gorseli, text="")
kalkan_etiketi.grid(row=0, column=0, padx=5, pady=5, rowspan=2)

##### ÜST ŞERİT #####
ust_serit = ctk.CTkFrame(pencere, fg_color="#0B2130", border_width=1, border_color="#365568", corner_radius=8)
ust_serit.grid(row=1, column=0, sticky="ew", padx=15, pady=10)
ust_serit.columnconfigure(0, weight=1)

##### DOSYA YOLU KUTUSU #####
dosya_yolu_kutusu = ctk.CTkEntry(ust_serit, fg_color="#091A28", text_color="white", width=220, corner_radius=6)
dosya_yolu_kutusu.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

##### DOSYA SEÇME DÜĞMESİ #####
dosya_sec_dugmesi = ctk.CTkButton(ust_serit, text="Dosya Seç", fg_color="#16384D", text_color="white", width=110, height=36, corner_radius=6, border_width=1, border_color="#50788D",hover_color="#20516A")
dosya_sec_dugmesi.grid(padx=10, pady=10, row=0, column=1)

##### AYIRICI ÇİZGİ #####
dosya_ayirici = ctk.CTkFrame(ust_serit, width=2, height=32, fg_color="#365568", corner_radius=0)
dosya_ayirici.grid(row=0, column=2, padx=10, pady=10)

##### ZAMAN ARALIĞI #####
sure_alani = ctk.CTkFrame(ust_serit, width=72, height=28, fg_color="#091A28", border_width=1, border_color="#50788D", corner_radius=5)
sure_alani.grid(row=0, column=4, padx=10, pady=10)
sure_etiketi = ctk.CTkLabel(ust_serit, text= "Zaman aralığı (dk)", text_color="white")
sure_etiketi.grid(row=0, column=3, padx=10, pady=10) 
sure_kutusu = ctk.CTkEntry(sure_alani, width=43, height=24, border_width=0, fg_color="#091A28", text_color="white", corner_radius=0)
sure_kutusu.place(x=3, y=2)
sure_kutusu.insert(0, "5")

##### SÜRE ARTTIRMA VE AZALTMA OKLARI #####
sure_oklari = Canvas(sure_alani, width=18, height=24, bg="#091A28", highlightthickness=0, borderwidth=0)
sure_oklari.place(x=50, y=2)
sure_oklari.create_line(5, 8, 9, 4, 13, 8, fill="#D5E5EF", width=2, tags="arttir")
sure_oklari.create_line(5, 16, 9, 20, 13, 16, fill="#D5E5EF", width=2, tags="azalt")
sure_oklari.bind("<Button-1>", sure_okuna_bas)
sure_oklari.bind("<ButtonRelease-1>", sure_okunu_birak)

##### DENEME EŞİĞİ #####
esik_etiketi = ctk.CTkLabel(ust_serit, text= "Deneme eşiği", text_color="white")
esik_etiketi.grid(row=0, column=5, padx=10, pady=10)
esik_alani = ctk.CTkFrame(ust_serit, width=72, height=28, fg_color="#091A28", border_width=1, border_color="#50788D", corner_radius=5)
esik_alani.grid(row=0, column=6, padx=10, pady=10)
esik_kutusu = ctk.CTkEntry(esik_alani, width=43, height=24, border_width=0, fg_color="#091A28", text_color="white", corner_radius=0)
esik_kutusu.place(x=3, y=2)
esik_kutusu.insert(0, "5")

##### EŞİK ARTTIRMA VE AZALTMA OKLARI #####
esik_oklari = Canvas(esik_alani, width=18, height=24, bg="#091A28", highlightthickness=0, borderwidth=0)
esik_oklari.place(x=50, y=2)
esik_oklari.create_line(5, 8, 9, 4, 13, 8, fill="#D5E5EF", width=2, tags="arttir")
esik_oklari.create_line(5, 16, 9, 20, 13, 16, fill="#D5E5EF", width=2, tags="azalt")
esik_oklari.bind("<Button-1>", esik_okuna_bas)
esik_oklari.bind("<ButtonRelease-1>", esik_okunu_birak)

##### ANALİZ DÜĞMESİ #####
analiz_dugmesi = ctk.CTkButton(ust_serit, text="▶ Analiz Et", fg_color="#22D3EE", text_color="#061724", font=("Segoe UI Symbol", 15, "bold"), width=110, height=36, corner_radius=6, border_width=1, border_color="#50788D",hover_color="#0EB5D0")
analiz_dugmesi.grid(row=0, column=7, padx=10, pady=10)

##### ÖZET KARTLARI ALANI #####
ozet_alani = ctk.CTkFrame(pencere, fg_color="transparent")
ozet_alani.grid(row=2, column=0, sticky="ew", padx=15, pady=(0, 10))
ozet_alani.columnconfigure(0, weight=1, uniform="kartlar")
ozet_alani.columnconfigure(1, weight=1, uniform="kartlar")
ozet_alani.columnconfigure(2, weight=1, uniform="kartlar")
ozet_alani.columnconfigure(3, weight=1, uniform="kartlar")

##### TOPLAM KAYIT KARTI #####
toplam_karti = ctk.CTkFrame(ozet_alani, fg_color="#303840", border_width=1, border_color="#BEBEBE", corner_radius=6)
toplam_karti.grid(row=0, column=0, sticky="ew", padx=(0, 6))
toplam_etiketi = ctk.CTkLabel(toplam_karti, text="Toplam kayıt", text_color="white", font=("Arial", 13, "bold"))
toplam_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))
toplam_sayisi = ctk.CTkLabel(toplam_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
toplam_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))

##### TOPLAM KAYIT SİMGESİ #####
toplam_simgesi = Canvas(toplam_karti, width=36, height=36, bg="#303840", highlightthickness=0, borderwidth=0)
toplam_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

toplam_simgesi.create_oval(6, 4, 30, 13, outline="#DCE3E8", width=2)
toplam_simgesi.create_line(6, 8, 6, 27, fill="#DCE3E8", width=2)
toplam_simgesi.create_line(30, 8, 30, 27, fill="#DCE3E8", width=2)
toplam_simgesi.create_arc(6, 10, 30, 18, start=180, extent=180, style="arc", outline="#DCE3E8", width=2)
toplam_simgesi.create_arc(6, 16, 30, 24, start=180, extent=180, style="arc", outline="#DCE3E8", width=2)
toplam_simgesi.create_arc(6, 23, 30, 31, start=180, extent=180, style="arc", outline="#DCE3E8", width=2)

##### BAŞARILI GİRİŞ KARTI #####
basarili_karti = ctk.CTkFrame(ozet_alani, fg_color="#09252B", border_width=1, border_color="#36C9B0", corner_radius=6)
basarili_karti.grid(row=0, column=1, sticky="ew", padx=(6, 6))
basarili_etiketi = ctk.CTkLabel(basarili_karti, text="Başarılı", text_color="white", font=("Arial", 13, "bold"))
basarili_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))
basarili_sayisi = ctk.CTkLabel(basarili_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
basarili_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))

##### BAŞARILI GİRİŞ SİMGESİ #####
basarili_simgesi = Canvas(basarili_karti, width=36, height=36, bg="#09252B", highlightthickness=0, borderwidth=0)
basarili_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

basarili_simgesi.create_oval(4, 4, 32, 32, outline="#55EAC8", width=2)
basarili_simgesi.create_line(11, 18, 16, 23, 25, 13, fill="#55EAC8", width=3, capstyle="round", joinstyle="round")

##### BAŞARISIZ GİRİŞ KARTI #####
basarisiz_karti = ctk.CTkFrame(ozet_alani, fg_color="#211E2B", border_width=1, border_color="#A77894", corner_radius=6)
basarisiz_karti.grid(row=0, column=2, sticky="ew", padx=(6, 6))
basarisiz_etiketi = ctk.CTkLabel(basarisiz_karti, text="Başarısız", text_color="white", font=("Arial", 13, "bold"))
basarisiz_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))
basarisiz_sayisi = ctk.CTkLabel(basarisiz_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
basarisiz_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))

##### BAŞARISIZ GİRİŞ SİMGESİ #####
basarisiz_simgesi = Canvas(basarisiz_karti, width=36, height=36, bg="#211E2B", highlightthickness=0, borderwidth=0)
basarisiz_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

basarisiz_simgesi.create_oval(4, 4, 32, 32, outline="#FA9E9E", width=2)
basarisiz_simgesi.create_line(12, 12, 24, 24, fill="#FA9E9E", width=3, capstyle="round")
basarisiz_simgesi.create_line(12, 24, 24, 12, fill="#FA9E9E", width=3, capstyle="round")

##### İŞARETLENEN GİRİŞ KARTI #####
supheli_karti = ctk.CTkFrame(ozet_alani, fg_color="#292313", border_width=1, border_color="#D5A338", corner_radius=6)
supheli_karti.grid(row=0, column=3, sticky="ew", padx=(6, 0))
supheli_etiketi = ctk.CTkLabel(supheli_karti, text="İşaretlenen IP", text_color="white", font=("Arial", 13, "bold"))
supheli_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))
supheli_sayisi = ctk.CTkLabel(supheli_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
supheli_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))

##### İŞARETLENEN IP SİMGESİ #####
supheli_simgesi = Canvas(supheli_karti, width=36, height=36, bg="#292313", highlightthickness=0, borderwidth=0)
supheli_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

supheli_simgesi.create_rectangle(4, 5, 32, 25, outline="#FFC254", width=2)
supheli_simgesi.create_line(18, 25, 18, 31, fill="#FFC254", width=2)
supheli_simgesi.create_line(11, 31, 25, 31, fill="#FFC254", width=2, capstyle="round")


pencere.mainloop()