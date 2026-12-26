import re
from bisect import bisect_right
from datetime import datetime, timedelta
from ipaddress import ip_address
from typing import NamedTuple

zaman_siniri_dk = 5
deneme_esigi = 5


##### İNCELEME GEREKTİREN SATIRIN BİLGİLERİ #####
class IncelemeKaydi(NamedTuple):
    satir: int
    neden: str
    metin: str
    sayildi: bool


##### SSH SERVİSİ VE PAROLA İLE GİRİŞ BİÇİMİ #####
# Örnek: 2026-11-19T14:00:00+0300 ornek-kali sshd[4101]: Failed password ...
SSH_SERVISI = re.compile(r"sshd(?:-session|-auth)?(?:\[[0-9]+\])?:")
ZAMAN_BICIMI = re.compile(
    r"\d{4}-\d\d-\d\d[Tt]\d\d:\d\d:\d\d(?:[.,]\d+)?"
    r"(?:Z|[+-](?:[01]\d|2[0-3]):?[0-5]\d)?"
)
PAROLA_MESAJI = re.compile(
    r"(?P<sonuc>Accepted|Failed) password"
    r"(?: for(?: invalid user)?(?: (?P<kullanici>\S+))?)?"
    r" from (?P<ip>\S+)(?: port [0-9]+)?(?: ssh2)?(?: \[preauth\])?"
)


def ssh_satirini_oku(satir):
    """İlgisiz mesajda None döndürür. Anlaşılamayan SSH denemesinde nedeni bildirir."""
    parcalar = satir.split()
    if not parcalar:
        return None

    # Başka servislerin mesajlarında geçen 'sshd' veya 'Failed password' yeterli değil.
    for konum, alan in enumerate(parcalar[:6]):
        if SSH_SERVISI.fullmatch(alan):
            break
        if re.fullmatch(r"[\w.-]+(?:\[\d+\])?:", alan):
            return None
    else:
        # Servis etiketi bozulmuşsa kesin bir giriş saymadan incelemeye ayır.
        ssh_izi = re.search(r"(?<!\S)sshd(?:\b|[_-])", satir) or "ssh2" in parcalar
        if ssh_izi and re.search(r"\bpassword\s+(?:for|from)\b", satir, re.IGNORECASE):
            raise ValueError("SSH servis bilgisi eksik veya geçersiz")
        return None

    mesaj = " ".join(parcalar[konum + 1:])
    # Bağlantı açma/kapatma, anahtar ile giriş, PAM ve diğer sistem iletilerini sayma.
    if re.match(r"(?:Accepted|Failed) (?:publickey|keyboard-interactive|hostbased|none|gssapi)\b", mesaj):
        return None
    parola_izi = re.search(r"\bpassword (?:for|from)\b", mesaj, re.IGNORECASE)
    sonuc_izi = re.match(r"(?:Accepted|Failed) (?:password\b|(?:\S+ )?for )", mesaj, re.IGNORECASE)
    if not (parola_izi or sonuc_izi):
        return None

    if konum not in (1, 2) or not ZAMAN_BICIMI.fullmatch(parcalar[0]):
        raise ValueError("Tarih veya saat eksik ya da biçimi geçersiz")
    try:
        zaman = datetime.fromisoformat(parcalar[0])
    except ValueError:
        raise ValueError("Geçersiz tarih veya saat") from None

    if "\ufffd" in satir or "\x00" in satir:
        raise ValueError("Satırda okunamayan karakter var")

    eslesme = PAROLA_MESAJI.fullmatch(mesaj)
    if not eslesme:
        if not re.match(r"(?:Accepted|Failed) password\b", mesaj):
            raise ValueError("Giriş sonucu veya parola bilgisi anlaşılamadı")
        if not re.search(r" from (?!port |ssh2\b)\S+", mesaj):
            raise ValueError("IP adresi eksik veya 'from' alanı bozuk")
        raise ValueError("SSH giriş satırının biçimi bozuk")

    try:
        ip_adresi = str(ip_address(eslesme["ip"]))
    except ValueError:
        raise ValueError("Geçersiz IP adresi") from None

    kullanici = eslesme["kullanici"]
    sonuc = "Başarılı" if eslesme["sonuc"] == "Accepted" else "Başarısız"
    return zaman, kullanici, ip_adresi, sonuc


##### LOG DOSYASINI OKUMA VE ŞÜPHELİ GİRİŞLERİ BELİRLEME #####
def log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi, inceleme_kayitlari=None):
    # Mevcut üç parametreli çağrılar ve dört dönüş değeri korunur.
    if inceleme_kayitlari is None:
        inceleme_kayitlari = []
    else:
        inceleme_kayitlari.clear()

    if type(zaman_siniri_dk) is not int or type(deneme_esigi) is not int:
        print("Zaman sınırı ve deneme eşiği tam sayı olmalı.")
        return [], [], 0, 0
    if zaman_siniri_dk <= 0 or deneme_esigi <= 0:
        print("Zaman sınırı ve deneme eşiği sıfırdan büyük olmalı!")
        return [], [], 0, 0

    zaman_siniri = timedelta(minutes=zaman_siniri_dk)
    adaylar = []
    saat_dilimi_var = False

    ##### DOSYADAKİ GERÇEK SATIR NUMARALARINI KORUMA #####
    with open(dosya_yolu, "r", encoding="utf-8-sig", errors="replace") as dosya:
        for satir_no, kayit in enumerate(dosya, start=1):
            metin = kayit.rstrip("\r\n")
            try:
                bilgiler = ssh_satirini_oku(metin)
            except ValueError as hata:
                inceleme_kayitlari.append(IncelemeKaydi(satir_no, str(hata), metin, False))
                continue
            if bilgiler is None:
                continue

            zaman, kullanici, ip_adresi, sonuc = bilgiler
            if zaman.tzinfo is not None:
                saat_dilimi_var = True

            # Yalnızca inceleme gerektirebilecek satırların metnini bellekte tut.
            orijinal = metin if not kullanici or zaman.tzinfo is None else ""
            adaylar.append((satir_no, zaman, kullanici, ip_adresi, sonuc, orijinal))

    giris_kayitlari = []
    basarisiz_ipler = {}
    basarili_sayaci = 0
    basarisiz_sayaci = 0

    ##### SAYILABİLEN VE SAYILAMAYAN DENEMELERİ AYIRMA #####
    for satir_no, zaman, kullanici, ip_adresi, sonuc, metin in adaylar:
        notlar = []
        if zaman.tzinfo is None:
            if saat_dilimi_var:
                neden = "Saat dilimi eksik; diğer kayıtlarla karşılaştırılamadı"
                inceleme_kayitlari.append(IncelemeKaydi(satir_no, neden, metin, False))
                continue
            notlar.append("Saat dilimi yok; dosyadaki yerel saat kullanıldı")

        if not kullanici:
            kullanici = "Bilinmiyor"
            notlar.append("Kullanıcı adı eksik")

        if notlar:
            inceleme_kayitlari.append(IncelemeKaydi(satir_no, ". ".join(notlar), metin, True))

        giris_kayitlari.append([zaman, kullanici, ip_adresi, sonuc])
        if sonuc == "Başarılı":
            basarili_sayaci += 1
        else:
            basarisiz_sayaci += 1
            basarisiz_ipler.setdefault(ip_adresi, []).append(zaman)

    inceleme_kayitlari.sort(key=lambda kayit: kayit.satir)

    ##### AYNI IP İÇİN EŞİĞE ULAŞAN İLK ZAMAN ARALIĞI #####
    supheli_kayitlar = []
    for ip_adresi, zamanlar in basarisiz_ipler.items():
        zamanlar.sort()
        for ilk, baslangic_zamani in enumerate(zamanlar):
            bitis_zamani = baslangic_zamani + zaman_siniri
            # Aralığın tam bitişinde yapılan deneme de sayılır.
            son = bisect_right(zamanlar, bitis_zamani)
            pencere_sayaci = son - ilk
            if pencere_sayaci >= deneme_esigi:
                supheli_kayitlar.append([ip_adresi, pencere_sayaci, baslangic_zamani, bitis_zamani])
                break

    return giris_kayitlari, supheli_kayitlar, basarili_sayaci, basarisiz_sayaci


##### TERMİNALDEN ÇALIŞTIRMA #####
if __name__ == "__main__":
    from pathlib import Path
    import sys

    inceleme = []
    ornek = Path(__file__).with_name("ornek_ssh.log")
    if len(sys.argv) > 1:
        ornek = Path(sys.argv[1])
    elif not ornek.is_file():
        ornek = ornek.parent / "denemeler" / "06_bes_bozuk_kayit.log"
    print("Dosya:", ornek.name)
    try:
        tum_kayitlar, supheli_sonuclar, basarili_adet, basarisiz_adet = log_analiz_et(
            ornek, zaman_siniri_dk, deneme_esigi, inceleme
        )
    except OSError as hata:
        raise SystemExit(f"Dosya okunamadı: {hata}") from hata

    print("\nSSH KAYITLARI\n")
    for zaman, kullanici, ip, sonuc in tum_kayitlar:
        print(f"Zaman: {zaman} | Kullanıcı: {kullanici} | IP: {ip} | Sonuç: {sonuc}")
    for ip, adet, baslangic, bitis in supheli_sonuclar:
        print(f"Eşiğe ulaşıldı | IP: {ip} | Deneme: {adet} | {baslangic} – {bitis}")
    print("Başarılı Giriş Sayısı:", basarili_adet)
    print("Başarısız Giriş Sayısı:", basarisiz_adet)
    print("İşaretlenen IP Sayısı:", len(supheli_sonuclar))
    if inceleme:
        print(f"İnceleme gerekli: {len(inceleme)} satır.")
        for kayit in inceleme:
            durum = "Sayıldı" if kayit.sayildi else "Sayılamadı"
            print(f"Satır {kayit.satir} | {durum} | {kayit.neden}")
