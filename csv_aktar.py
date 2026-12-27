import csv
from pathlib import Path
from tempfile import NamedTemporaryFile
from tkinter import filedialog, messagebox


##### CSV DOSYASINI HAZIRLAMA #####
def supheli_csv_yaz(hedef, sonuclar, inceleme_kayitlari, ayarlar):

    hedef = Path(hedef)

    ##### ANALİZ AYARLARINI ALMA #####
    sure, esik = map(int, ayarlar)

    ##### SAYILAMAYAN KAYITLARI HESAPLAMA #####
    sayilamayan = sum(not k.sayildi for k in inceleme_kayitlari)

    ##### ANALİZ DURUMUNU BELİRLEME #####
    if sayilamayan:
        durum = "Kısmi analiz"

    elif inceleme_kayitlari:
        durum = "İnceleme gerekli"

    else:
        durum = "Analiz tamamlandı"

    ##### GEÇİCİ DOSYA OLUŞTURMA #####
    gecici = None

    try:
        with NamedTemporaryFile(
            mode="w",
            encoding="utf-8-sig",
            newline="",
            dir=hedef.parent,
            delete=False
        ) as dosya:

            gecici = Path(dosya.name)

            yazici = csv.writer(dosya, delimiter=";")

                        ##### İŞARETLENEN IP ADRESLERİ #####
            yazici.writerow([
                "IP Adresi",
                "Deneme Sayısı",
                "Aralık Başlangıcı",
                "Aralık Bitişi"
            ])

            ##### TÜM ŞÜPHELİ IP ADRESLERİNİ KAYDETME #####
            for ip, adet, baslangic, bitis in sonuclar:
                yazici.writerow([
                    ip,
                    adet,
                    baslangic.isoformat(sep=" "),
                    bitis.isoformat(sep=" ")
                ])

            ##### DOSYA ÖZETİ #####
            yazici.writerow([])

            yazici.writerow(["DOSYA ÖZETİ", "", "", ""])

            yazici.writerow([
                "Analiz Durumu",
                "Zaman Aralığı (dk)",
                "Deneme Eşiği",
                "Dosyada Sayılamayan Toplam Satır"
            ])

            yazici.writerow([
                durum,
                sure,
                esik,
                sayilamayan
            ])
        gecici.replace(hedef)
    finally:
        if gecici is not None:
            gecici.unlink(missing_ok=True)


##### CSV KAYIT YERİNİ SEÇME #####
def csv_aktar(pencere, sonuclar, inceleme_kayitlari, ayarlar, kaynak):

    ##### AKTARILACAK SONUÇ KONTROLÜ #####
    if not sonuclar or not ayarlar:
        return

    ##### FARKLI KAYDET PENCERESİ #####
    secim = filedialog.asksaveasfilename(
        parent=pencere,
        title="İşaretlenen IP adreslerini kaydet",
        initialfile="supheli_ipler.csv",
        defaultextension=".csv",
        filetypes=[("CSV dosyası", "*.csv")],
        confirmoverwrite=True
    )

    ##### KAYIT İŞLEMİ İPTAL EDİLDİĞİNDE #####
    if not secim:
        return

    hedef = Path(secim)

    ##### DOSYA UZANTISINI KONTROL ETME #####
    if hedef.suffix.lower() != ".csv":

        messagebox.showwarning(
            "Geçersiz dosya adı",
            "Dosya uzantısı .csv olmalı.",
            parent=pencere
        )

        return

    try:

        ##### KAYNAK LOG DOSYASINI KORUMA #####
        kaynak = Path(kaynak)

        if hedef.resolve() == kaynak.resolve() or (
            hedef.exists() and hedef.samefile(kaynak)
        ):

            messagebox.showwarning(
                "Farklı dosya seçin",
                "Analiz edilen dosyanın üzerine yazılamaz.",
                parent=pencere
            )

            return

        ##### CSV DOSYASINI OLUŞTURMA #####
        supheli_csv_yaz(
            hedef,
            sonuclar,
            inceleme_kayitlari,
            ayarlar
        )

        ##### DOSYA ERİŞİM HATASI #####
    except PermissionError:
        messagebox.showerror(
            "CSV Kaydedilemedi",
            "Dosya başka bir programda açık olabilir veya "
            "seçilen konuma yazma izniniz olmayabilir.\n\n"
            "Lütfen dosyayı kapatıp tekrar deneyin ya da "
            "farklı bir konum seçin.",
            parent=pencere
        )
        return

    ##### DİĞER CSV KAYDETME HATALARI #####
    except (OSError, csv.Error):
        messagebox.showerror(
            "CSV Kaydedilemedi",
            "CSV dosyası yazılamadı. Kayıt konumunu "
            "ve boş disk alanını kontrol edin.",
            parent=pencere
        )
        return

    ##### BAŞARILI KAYIT BİLDİRİMİ #####
    messagebox.showinfo(
        "CSV kaydedildi",
        f"{len(sonuclar)} IP adresi {hedef.name} dosyasına kaydedildi.",
        parent=pencere
    )