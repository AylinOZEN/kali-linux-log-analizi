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

##### FİLTRE DÜĞMELERİ İŞLEVLERİ #####
def filtre_sec(filtre):
    ##### FİLTRE DEĞİŞTİĞİNDE LİSTEYİ BAŞA ALMA #####
    filtre_tuvali = kayit_listesi._parent_canvas
    filtre_tuvali.yview_moveto(0.0)
    secili_filtre.set(filtre)

    for dugme in (tumu_dugmesi, basarili_dugmesi, basarisiz_dugmesi):
        if dugme.cget("text") == filtre:
            dugme.configure(fg_color="#22D3EE", text_color="#061724", border_color="#22D3EE", hover_color="#0EB5D0")
        else:
            dugme.configure(fg_color="#10283B", text_color="white", border_color="#50788D", hover_color="#20516A")

    kayitlari_yenile()

    ##### KAYDIRMA ALANINI GÜNCELLEME #####
    filtre_tuvali.update_idletasks()
    filtre_tuvali.configure(scrollregion=filtre_tuvali.bbox("all"))
    filtre_tuvali.yview_moveto(0.0)

##### GİRİŞ KAYDI SATIRI OLUŞTURMA #####
def kayit_satiri_ekle(satir, saat, kullanici, ip_adresi, sonuc):

    ##### SATIR ARKA PLAN RENGİ #####
    if satir % 2 == 0:
        satir_rengi = "#091A28"
    else:
        satir_rengi = "#122D41"

    ##### SAAT BİLGİSİ #####
    saat_etiketi = ctk.CTkLabel(kayit_tablosu, text=saat, fg_color=satir_rengi, text_color="white", font=("Arial", 13), height=34, anchor="w", padx=15)
    saat_etiketi.grid(row=satir, column=0, sticky="ew", padx=(0, 1))

    ##### KULLANICI BİLGİSİ #####
    kullanici_etiketi = ctk.CTkLabel(kayit_tablosu, text=kullanici, fg_color=satir_rengi, text_color="white", font=("Arial", 13), height=34, anchor="w", padx=15)
    kullanici_etiketi.grid(row=satir, column=1, sticky="ew", padx=(0, 1))

    ##### IP ADRESİ BİLGİSİ #####
    ip_etiketi = ctk.CTkLabel(kayit_tablosu, text=ip_adresi, fg_color=satir_rengi, text_color="white", font=("Arial", 13), height=34, anchor="w", padx=15)
    ip_etiketi.grid(row=satir, column=2, sticky="ew", padx=(0, 1))

    ##### GİRİŞ SONUCU RENKLERİ #####
    if sonuc == "Başarılı":
        sonuc_rengi = "#103C38"
        yazi_rengi = "#58E6B1"
    else:
        sonuc_rengi = "#41252F"
        yazi_rengi = "#FF9292"

    ##### GİRİŞ SONUCU ALANI #####
    sonuc_alani = ctk.CTkFrame(kayit_tablosu, fg_color=satir_rengi, corner_radius=0)
    sonuc_alani.grid(row=satir, column=3, sticky="nsew")

    sonuc_etiketi = ctk.CTkLabel(sonuc_alani, text=sonuc, fg_color=sonuc_rengi, text_color=yazi_rengi, font=("Arial", 12, "bold"), width=85, height=22, corner_radius=6)
    sonuc_etiketi.grid(row=0, column=0, sticky="w", padx=(15, 0), pady=6)

##### PENCERE AYARLARI #####
pencere = ctk.CTk(fg_color="#061724")
pencere.title("Linux Loglarında Şüpheli Giriş Tespiti")
pencere.geometry(f"1000x{min(780, pencere.winfo_screenheight() - 100)}")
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
basarisiz_karti = ctk.CTkFrame(ozet_alani, fg_color="#2B1D24", border_width=1, border_color="#B96570", corner_radius=6)
basarisiz_karti.grid(row=0, column=2, sticky="ew", padx=(6, 6))

basarisiz_etiketi = ctk.CTkLabel(basarisiz_karti, text="Başarısız", text_color="white", font=("Arial", 13, "bold"))
basarisiz_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))

basarisiz_sayisi = ctk.CTkLabel(basarisiz_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
basarisiz_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))


##### BAŞARISIZ GİRİŞ SİMGESİ #####
basarisiz_simgesi = Canvas(basarisiz_karti, width=36, height=36, bg="#2B1D24", highlightthickness=0, borderwidth=0)
basarisiz_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

basarisiz_simgesi.create_oval(4, 4, 32, 32, outline="#F48686", width=2)
basarisiz_simgesi.create_line(12, 12, 24, 24, fill="#F48686", width=3, capstyle="round")
basarisiz_simgesi.create_line(12, 24, 24, 12, fill="#F48686", width=3, capstyle="round")


##### İŞARETLENEN GİRİŞ KARTI #####
supheli_karti = ctk.CTkFrame(ozet_alani, fg_color="#26241D", border_width=1, border_color="#B89B50", corner_radius=6)
supheli_karti.grid(row=0, column=3, sticky="ew", padx=(6, 0))

supheli_etiketi = ctk.CTkLabel(supheli_karti, text="İşaretlenen IP", text_color="white", font=("Arial", 13, "bold"))
supheli_etiketi.grid(row=0, column=1, sticky="w", padx=15, pady=(8, 0))

supheli_sayisi = ctk.CTkLabel(supheli_karti, text="0", text_color="white", font=("Arial", 26, "bold"))
supheli_sayisi.grid(row=1, column=1, sticky="w", padx=15, pady=(0, 8))


##### İŞARETLENEN IP SİMGESİ #####
supheli_simgesi = Canvas(supheli_karti, width=36, height=36, bg="#26241D", highlightthickness=0, borderwidth=0)
supheli_simgesi.grid(row=0, column=0, rowspan=2, padx=(15, 0))

supheli_simgesi.create_rectangle(4, 5, 32, 25, outline="#E5C46D", width=2)
supheli_simgesi.create_line(18, 25, 18, 31, fill="#E5C46D", width=2)
supheli_simgesi.create_line(11, 31, 25, 31, fill="#E5C46D", width=2, capstyle="round")

##### GİRİŞ KAYITLARI ALANI #####
pencere.rowconfigure(3, weight=1)

kayit_alani = ctk.CTkFrame(pencere, fg_color="#0B1F30", border_width=1, border_color="#365568", corner_radius=8)
kayit_alani.grid(row=3, column=0, sticky="nsew", padx=15, pady=(0, 10))
kayit_alani.columnconfigure(0, weight=1)
kayit_alani.rowconfigure(1, weight=1)

##### GİRİŞ KAYITLARI ÜST ŞERİDİ #####
kayit_ust_seridi = ctk.CTkFrame(kayit_alani, fg_color="transparent")
kayit_ust_seridi.grid(row=0, column=0, sticky="ew", padx=12, pady=(9, 8))
kayit_ust_seridi.columnconfigure(1, weight=1)

##### GİRİŞ KAYITLARI LİSTE SİMGESİ #####
liste_simgesi = Canvas(kayit_ust_seridi, width=25, height=24, bg="#0B1F30", highlightthickness=0, borderwidth=0)
liste_simgesi.grid(row=0, column=0, padx=(3, 9))

liste_simgesi.create_oval(1, 3, 5, 7, fill="#43D9E6", outline="")
liste_simgesi.create_oval(1, 10, 5, 14, fill="#43D9E6", outline="")
liste_simgesi.create_oval(1, 17, 5, 21, fill="#43D9E6", outline="")

liste_simgesi.create_line(10, 5, 23, 5, fill="#43D9E6", width=3, capstyle="round")
liste_simgesi.create_line(10, 12, 23, 12, fill="#43D9E6", width=3, capstyle="round")
liste_simgesi.create_line(10, 19, 23, 19, fill="#43D9E6", width=3, capstyle="round")

##### GİRİŞ KAYITLARI BAŞLIĞI #####
kayit_basligi = ctk.CTkLabel(kayit_ust_seridi, text="Giriş Kayıtları", text_color="white", font=("Arial", 19, "bold"))
kayit_basligi.grid(row=0, column=1, sticky="w")

##### FİLTRE SEÇİMİ #####
secili_filtre = ctk.StringVar(value="Tümü")

##### TÜMÜ FİLTRE DÜĞMESİ #####
tumu_dugmesi = ctk.CTkButton(kayit_ust_seridi, text="Tümü", fg_color="#22D3EE", text_color="#061724", font=("Arial", 13, "bold"), width=85, height=30, corner_radius=6, border_width=1, border_color="#22D3EE", hover_color="#0EB5D0", command=lambda: filtre_sec("Tümü"))
tumu_dugmesi.grid(row=0, column=2, padx=(0, 4))

##### BAŞARILI FİLTRE DÜĞMESİ #####
basarili_dugmesi = ctk.CTkButton(kayit_ust_seridi, text="Başarılı", fg_color="#10283B", text_color="white", font=("Arial", 13, "bold"), width=85, height=30, corner_radius=6, border_width=1, border_color="#50788D", hover_color="#20516A", command=lambda: filtre_sec("Başarılı"))
basarili_dugmesi.grid(row=0, column=3, padx=4)

##### BAŞARISIZ FİLTRE DÜĞMESİ #####
basarisiz_dugmesi = ctk.CTkButton(kayit_ust_seridi, text="Başarısız", fg_color="#10283B", text_color="white", font=("Arial", 13, "bold"), width=85, height=30, corner_radius=6, border_width=1, border_color="#50788D", hover_color="#20516A", command=lambda: filtre_sec("Başarısız"))
basarisiz_dugmesi.grid(row=0, column=4, padx=(4, 0))

##### KAYITLARIN GÖSTERİLECEĞİ ALAN #####
kayit_listesi = ctk.CTkScrollableFrame(kayit_alani, fg_color="#091A28", corner_radius=6, border_width=1, border_color="#29475B", scrollbar_button_color="#365568", scrollbar_button_hover_color="#50788D")
kayit_listesi.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 12))
kayit_listesi.columnconfigure(0, weight=1)

##### TARİH ŞERİDİ #####
tarih_seridi = ctk.CTkFrame(kayit_listesi, fg_color="#18394E", height=32, corner_radius=4)
tarih_seridi.grid(row=0, column=0, sticky="ew", padx=3, pady=(3, 0))

##### TAKVİM SİMGESİ #####
takvim_simgesi = Canvas(tarih_seridi, width=22, height=22, bg="#18394E", highlightthickness=0, borderwidth=0)
takvim_simgesi.grid(row=0, column=0, padx=(12, 7), pady=5)

takvim_simgesi.create_rectangle(3, 5, 19, 19, outline="#65DBEA", width=2)
takvim_simgesi.create_line(3, 9, 19, 9, fill="#65DBEA", width=2)
takvim_simgesi.create_line(7, 2, 7, 7, fill="#65DBEA", width=2, capstyle="round")
takvim_simgesi.create_line(15, 2, 15, 7, fill="#65DBEA", width=2, capstyle="round")

takvim_simgesi.create_rectangle(6, 12, 8, 14, fill="#65DBEA", outline="")
takvim_simgesi.create_rectangle(10, 12, 12, 14, fill="#65DBEA", outline="")
takvim_simgesi.create_rectangle(14, 12, 16, 14, fill="#65DBEA", outline="")

##### FARE TEKERLEĞİ İLE KAYDIRMA #####
kayit_tuvali = kayit_listesi._parent_canvas
kayit_tuvali.configure(yscrollincrement=1)

def fare_ile_kaydir(olay):

    ##### FARENİN TABLO İÇERİSİNDE OLUP OLMADIĞINI KONTROL ETME #####
    x = olay.x_root - kayit_tuvali.winfo_rootx()
    y = olay.y_root - kayit_tuvali.winfo_rooty()

    if not (0 <= x < kayit_tuvali.winfo_width() and 0 <= y < kayit_tuvali.winfo_height()):
        return

    ##### KAYITLARIN TABLOYA SIĞIP SIĞMADIĞINI KONTROL ETME #####
    icerik_alani = kayit_tuvali.bbox("all")

    if icerik_alani is None:
        return "break"

    icerik_yuksekligi = icerik_alani[3] - icerik_alani[1]
    tablo_yuksekligi = kayit_tuvali.winfo_height()

    if icerik_yuksekligi <= tablo_yuksekligi:
        kayit_tuvali.yview_moveto(0)
        return "break"

    ##### KAYDIRMA YÖNÜNÜ BELİRLEME #####
    if olay.num == 4:
        yon = -1
    elif olay.num == 5:
        yon = 1
    elif olay.delta > 0:
        yon = -1
    elif olay.delta < 0:
        yon = 1
    else:
        return

    kayit_tuvali.yview_scroll(yon * 34, "units")
    return "break"

##### WINDOWS FARE TEKERLEĞİ #####
pencere.bind("<MouseWheel>", fare_ile_kaydir, add="+")

##### LINUX FARE TEKERLEĞİ #####
if pencere.tk.call("tk", "windowingsystem") == "x11":
    pencere.bind("<Button-4>", fare_ile_kaydir, add="+")
    pencere.bind("<Button-5>", fare_ile_kaydir, add="+")

##### GİRİŞ KAYITLARI TABLOSU #####
kayit_tablosu = ctk.CTkFrame(kayit_listesi, fg_color="#304C60", corner_radius=0)
kayit_tablosu.grid(row=0, column=0, sticky="ew", padx=3, pady=(3, 0))

kayit_tablosu.columnconfigure(0, weight=2, uniform="sutunlar")
kayit_tablosu.columnconfigure(1, weight=3, uniform="sutunlar")
kayit_tablosu.columnconfigure(2, weight=3, uniform="sutunlar")
kayit_tablosu.columnconfigure(3, weight=2, uniform="sutunlar")

##### GİRİŞ KAYITLARI LİSTESİ #####
giris_kayitlari = []

##### TÜRKÇE AY İSİMLERİ #####
aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

##### TARİH VE SÜTUN BAŞLIKLARI OLUŞTURMA #####
def tarih_basligi_ekle(satir, tarih):

    ##### TARİH ŞERİDİ #####
    tarih_seridi = ctk.CTkFrame(kayit_tablosu, fg_color="#18394E", height=32, corner_radius=4)
    tarih_seridi.grid(row=satir, column=0, columnspan=4, sticky="ew", pady=(3, 3))

    ##### TAKVİM SİMGESİ #####
    takvim_simgesi = Canvas(tarih_seridi, width=22, height=22, bg="#18394E", highlightthickness=0, borderwidth=0)
    takvim_simgesi.grid(row=0, column=0, padx=(12, 7), pady=5)

    takvim_simgesi.create_rectangle(3, 5, 19, 19, outline="#65DBEA", width=2)
    takvim_simgesi.create_line(3, 9, 19, 9, fill="#65DBEA", width=2)
    takvim_simgesi.create_line(7, 2, 7, 7, fill="#65DBEA", width=2, capstyle="round")
    takvim_simgesi.create_line(15, 2, 15, 7, fill="#65DBEA", width=2, capstyle="round")

    takvim_simgesi.create_rectangle(6, 12, 8, 14, fill="#65DBEA", outline="")
    takvim_simgesi.create_rectangle(10, 12, 12, 14, fill="#65DBEA", outline="")
    takvim_simgesi.create_rectangle(14, 12, 16, 14, fill="#65DBEA", outline="")

    ##### TARİH YAZISI #####
    if tarih is not None:
        tarih_yazisi = f"{tarih.day} {aylar[tarih.month - 1]} {tarih.year}"
    else:
        tarih_yazisi = "Tarih: —"

    tarih_etiketi = ctk.CTkLabel(tarih_seridi, text=tarih_yazisi, text_color="#DCEBF5", font=("Arial", 13, "bold"))
    tarih_etiketi.grid(row=0, column=1, sticky="w", padx=(0, 10))

    ##### SÜTUN BAŞLIKLARI #####
    sutun_basliklari = ["Saat", "Kullanıcı", "IP Adresi", "Sonuç"]

    for sutun, baslik in enumerate(sutun_basliklari):
        baslik_etiketi = ctk.CTkLabel(kayit_tablosu, text=baslik, fg_color="#244258", text_color="white", font=("Arial", 13, "bold"), height=32, anchor="w", padx=15)
        baslik_etiketi.grid(row=satir+1, column=sutun, sticky="ew", padx=(0, 1) if sutun < 3 else 0)

##### GİRİŞ KAYITLARINI FİLTRELEME VE YENİLEME #####
def kayitlari_yenile():

    ##### ESKİ TABLOYU TEMİZLEME #####
    for eleman in kayit_tablosu.grid_slaves():
        eleman.destroy()

    filtre = secili_filtre.get()
    onceki_tarih = None
    satir = 0

    ##### KAYITLARI TARİH VE SAATE GÖRE SIRALAMA #####
    sirali_kayitlar = sorted(giris_kayitlari, key=lambda kayit: (kayit[0].date(), kayit[0].time()))

    ##### KAYITLARI KONTROL ETME #####
    for zaman, kullanici, ip_adresi, sonuc in sirali_kayitlar:

        if filtre != "Tümü" and sonuc != filtre:
            continue

        tarih = zaman.date()
        saat = zaman.strftime("%H:%M:%S")

        ##### TARİH DEĞİŞTİĞİNDE YENİ BAŞLIK EKLEME #####
        if tarih != onceki_tarih:
            tarih_basligi_ekle(satir, tarih)
            onceki_tarih = tarih
            satir += 2

        ##### KAYDI TABLOYA EKLEME #####
        kayit_satiri_ekle(satir, saat, kullanici, ip_adresi, sonuc)
        satir += 1

    ##### KAYIT BULUNAMADIĞINDA #####
    if satir == 0:
        tarih_basligi_ekle(0, None)

        if len(giris_kayitlari) == 0:
            mesaj = "Henüz giriş kaydı bulunmuyor."
        else:
            mesaj = "Seçilen filtreye uygun kayıt bulunamadı."

        bos_etiket = ctk.CTkLabel(kayit_tablosu, text=mesaj, text_color="#A8B8C8", font=("Arial", 13))
        bos_etiket.grid(row=2, column=0, columnspan=4, pady=20)

##### ŞÜPHELİ GİRİŞ DENEMELERİ ALANI #####
supheli_ayrinti_alani = ctk.CTkFrame(pencere, fg_color="#211E1D", border_width=1, border_color="#B7794D", corner_radius=8)
supheli_ayrinti_alani.grid(row=4, column=0, sticky="ew", padx=15, pady=(0, 10))
supheli_ayrinti_alani.columnconfigure(1, weight=1)


##### ŞÜPHELİ GİRİŞ UYARI SİMGESİ #####
uyari_simgesi = Canvas(supheli_ayrinti_alani, width=26, height=26, bg="#211E1D", highlightthickness=0, borderwidth=0)
uyari_simgesi.grid(row=0, column=0, padx=(15, 9), pady=8)

uyari_simgesi.create_polygon(13, 2, 24, 23, 2, 23, fill="", outline="#EFA467", width=2, joinstyle="round")
uyari_simgesi.create_line(13, 9, 13, 15, fill="#EFA467", width=2, capstyle="round")
uyari_simgesi.create_oval(12, 18, 14, 20, fill="#EFA467", outline="#EFA467")


##### ŞÜPHELİ GİRİŞ DENEMELERİ BAŞLIĞI #####
supheli_ayrinti_basligi = ctk.CTkLabel(supheli_ayrinti_alani, text="Şüpheli Giriş Denemeleri", text_color="#EFA467", font=("Arial", 18, "bold"))
supheli_ayrinti_basligi.grid(row=0, column=1, sticky="w", padx=(0, 15), pady=8)


##### ŞÜPHELİ GİRİŞ DENEMELERİ TABLOSU #####
supheli_tablo = ctk.CTkFrame(supheli_ayrinti_alani,
                             fg_color="#55443A",
                             corner_radius=0)

supheli_tablo.grid(row=1, column=0, columnspan=2,
                   sticky="ew", padx=12, pady=(0, 5))

supheli_tablo.columnconfigure(0, weight=2, uniform="supheli")
supheli_tablo.columnconfigure(1, weight=2, uniform="supheli")
supheli_tablo.columnconfigure(2, weight=3, uniform="supheli")
supheli_tablo.columnconfigure(3, weight=3, uniform="supheli")


##### ŞÜPHELİ GİRİŞ TABLO BAŞLIKLARI #####
supheli_basliklar = ["IP Adresi", "Deneme Sayısı",
                     "Aralık Başlangıcı", "Aralık Bitişi"]

for sutun, baslik in enumerate(supheli_basliklar):

    supheli_baslik = ctk.CTkLabel(supheli_tablo,
                                  text=baslik,
                                  fg_color="#3B3029",
                                  text_color="#EDB88D",
                                  font=("Arial", 13, "bold"),
                                  height=32,
                                  anchor="w",
                                  padx=15)

    supheli_baslik.grid(row=0, column=sutun,
                        sticky="ew",
                        padx=(0, 1) if sutun < 3 else 0)


##### ŞÜPHELİ GİRİŞ BİLGİLENDİRME NOTU #####
inceleme_notu = ctk.CTkLabel(
    supheli_ayrinti_alani,
    text="İnceleme gerekli; kesin saldırı kanıtı değildir.",
    text_color="#D5BBA6",
    font=("Arial", 12, "italic"),
    height=18,
    anchor="w"
)

##### BİLGİLENDİRME NOTUNUN GÖRÜNÜRLÜĞÜ #####
def inceleme_notunu_guncelle(supheli_kayitlar):

    if supheli_kayitlar:
        inceleme_notu.grid(row=2, column=0, columnspan=2, sticky="w", padx=15, pady=(0, 8))
    else:
        inceleme_notu.grid_forget()


##### BAŞLANGIÇTA BİLGİLENDİRME NOTUNU GİZLEME #####
inceleme_notunu_guncelle([])


##### TABLOYU GÖSTERME #####
kayitlari_yenile()


##### TESPİT NEDENİ VE DURUM ALANI #####
alt_serit = ctk.CTkFrame(pencere, fg_color="#0B1F30", border_width=1, border_color="#365568", corner_radius=7)
alt_serit.grid(row=pencere.grid_size()[1], column=0, sticky="ew", padx=15, pady=(0, 10))
alt_serit.columnconfigure(1, weight=1)


##### TESPİT NEDENİ BAŞLIĞI #####
tespit_nedeni_baslik = ctk.CTkLabel(alt_serit, text="Tespit Nedeni:", text_color="#EFA467", font=("Arial", 13, "bold"))
tespit_nedeni_baslik.grid(row=0, column=0, padx=(15, 6), pady=7, sticky="w")


##### TESPİT NEDENİ AÇIKLAMASI #####
tespit_nedeni_etiketi = ctk.CTkLabel(
    alt_serit,
    text="Henüz analiz yapılmadı.",
    text_color="#DCEBF5",
    font=("Arial", 13),
    anchor="w",
    justify="left",
    wraplength=520
)

tespit_nedeni_etiketi.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=7)


##### DURUM ALANI #####
durum_alani = ctk.CTkFrame(alt_serit, fg_color="#103746", corner_radius=5)
durum_alani.grid(row=0, column=2, padx=(5, 12), pady=7)


##### DURUM SİMGESİ #####
durum_simgesi = Canvas(durum_alani, width=12, height=12, bg="#103746", highlightthickness=0, borderwidth=0)
durum_simgesi.grid(row=0, column=0, padx=(10, 4), pady=6)

durum_simgesi.create_oval(2, 2, 10, 10, fill="#25CDE3", outline="")


##### DURUM YAZISI #####
durum_etiketi = ctk.CTkLabel(durum_alani, text="", text_color="#65DBEA", font=("Arial", 12, "bold"), height=24)
durum_etiketi.grid(row=0, column=1, padx=(2, 10))


##### DURUM BİLGİSİNİ GÜNCELLEME #####
def durum_guncelle(durum):

    durumlar = {
        "bekliyor": ("Analiz bekleniyor", "#65DBEA"),
        "secildi": ("Dosya seçildi", "#75BFFF"),
        "analiz": ("Analiz ediliyor...", "#E5C46D"),
        "tamamlandi": ("Analiz tamamlandı", "#55D6B0"),
        "gecersiz": ("Geçersiz değer", "#EFA467"),
        "hata": ("Dosya okunamadı", "#F48686"),
        "bos": ("Kayıt bulunamadı", "#EFA467")
    }

    yazi, renk = durumlar[durum]

    durum_etiketi.configure(text=yazi, text_color=renk)
    durum_simgesi.itemconfigure("all", fill=renk)


##### PROGRAMIN BAŞLANGIÇ DURUMU #####
durum_guncelle("bekliyor")


pencere.mainloop()