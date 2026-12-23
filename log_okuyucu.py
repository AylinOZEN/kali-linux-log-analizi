from datetime import datetime, timedelta
zaman_siniri_dk = 5
deneme_esigi = 5
def log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi):
    if type(zaman_siniri_dk) != int or type(deneme_esigi) != int:
        print("Zaman sınırı ve deneme eşiği tam sayı olmalı.")
        return [], [], 0, 0
    if zaman_siniri_dk <=0 or deneme_esigi <=0:
        print("Zaman sınırı ve deneme eşiği sıfırdan büyük olmalı!")
        return [], [], 0, 0
    zaman_siniri = timedelta(minutes=zaman_siniri_dk)   
    print()
    print("SSH KAYITLARI")
    print()
    try:
        with open(dosya_yolu,"r") as ornek_giris_dosyasi:
            basarili_sayaci = 0
            basarisiz_sayaci = 0
            giris_kayitlari = []
            basarisiz_ipler = {} 
            for kayit in ornek_giris_dosyasi:
                temizlenmis_kayit = kayit.strip()
                if "Accepted password" in temizlenmis_kayit or "Failed password" in temizlenmis_kayit:
                    try:
                        parcalanmis_kayitlar = temizlenmis_kayit.split()
                        # print(parcalanmis_kayitlar)
                        zaman = parcalanmis_kayitlar[0]
                        zaman = datetime.fromisoformat(zaman)
                        from_konumu = parcalanmis_kayitlar.index("from")
                        kullanici = parcalanmis_kayitlar[from_konumu - 1]
                        ip_adresi = parcalanmis_kayitlar[from_konumu + 1]
                    except (ValueError, IndexError):
                        print(f"Hatalı kayıt atlandı; {temizlenmis_kayit}")
                        continue
                    if "Accepted password" in temizlenmis_kayit:
                        basarili_sayaci+=1 
                        sonuc = "Başarılı"         
                    else:
                        basarisiz_sayaci +=1
                        sonuc = "Başarısız"
                        if ip_adresi not in basarisiz_ipler:
                            basarisiz_ipler[ip_adresi] = []
                        basarisiz_ipler[ip_adresi].append(zaman)
                    giris_kayitlari.append([zaman, kullanici, ip_adresi, sonuc])    
                    print(f"Zaman: {zaman} | Kullanıcı: {kullanici} | IP: {ip_adresi} | Sonuç: {sonuc}")  
    except FileNotFoundError:
        print("Dosya bulunamadı, dosya yolunu kontrol et.")
        return [], [], 0, 0               
    supheli_kayitlar = []
    for ip_adresi, zamanlar in basarisiz_ipler.items(): 
        zamanlar.sort()
        for baslangic_zamani in zamanlar:
            bitis_zamani = baslangic_zamani + zaman_siniri
            pencere_sayaci = 0
            for kontrol_zamani in zamanlar:
                if baslangic_zamani <= kontrol_zamani <= bitis_zamani:
                    pencere_sayaci += 1
            if pencere_sayaci >= deneme_esigi:
                print()
                print(f"!!! EŞİĞE ULAŞILDI !!! | IP Adresi: {ip_adresi} | Deneme Sayısı: {pencere_sayaci}")
                supheli_kayitlar.append([ip_adresi, pencere_sayaci, baslangic_zamani, bitis_zamani])
                break
    print()
    print("Başarılı Giriş Sayısı: ",basarili_sayaci)
    print("Başarısız Giriş Sayısı: ",basarisiz_sayaci) 
    return giris_kayitlari, supheli_kayitlar, basarili_sayaci,basarisiz_sayaci  
if __name__ == "__main__":
    tum_kayitlar, supheli_sonuclar, basarili_adet, basarisiz_adet = log_analiz_et("ornek_ssh.log", zaman_siniri_dk, deneme_esigi)