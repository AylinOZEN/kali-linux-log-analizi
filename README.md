# Linux Sistemlerinde Şüpheli Giriş Denemelerinin Tespiti ve Log Analizi

Kali Linux’tan alınan SSH kayıtlarını incelemek için Python ve CustomTkinter ile Windows üzerinde geliştirilen bir bitirme projesidir. Aynı IP adresinden belirli bir süre içinde tekrarlanan başarısız parola girişlerini sayar ve deneme eşiğine ulaşan adresleri işaretler.

## Mevcut durum: 2. aşama

SSH log okuyucusu ve masaüstü arayüzü bu sürümde ayrı çalışır. `log_okuyucu.py` örnek dosyayı terminalde analiz eder. `arayuz.py` giriş kayıtları, filtreler ve şüpheli giriş denemeleri için hazırlanan masaüstü penceresini açar.

**Dosya Seç** ve **Analiz Et** düğmeleri 3. aşamada okuyucuya bağlanacak.

## İkinci aşamada yapılanlar

- Giriş kayıtları tarih başlıkları altında gruplandırıldı. Her kayıt için saat, kullanıcı, IP adresi ve sonuç sütunları eklendi.
- **Tümü**, **Başarılı** ve **Başarısız** filtreleri eklendi. Giriş sonuçları renkli etiketlerle gösterildi.
- Fare tekerleğiyle kaydırma eklendi. Filtre değiştirildiğinde listenin boş görünmesine neden olan kaydırma sorunu giderildi.
- **Şüpheli Giriş Denemeleri** tablosuna IP adresi, deneme sayısı, aralık başlangıcı ve aralık bitişi sütunları eklendi.
- **Tespit Nedeni** alanı ile şüpheli kayıt bulunduğunda gösterilecek inceleme notu hazırlandı.
- İşlem durumuna göre yazısı ve rengi değişebilen bir durum göstergesi eklendi.
- Görünüm ve filtre kontrollerinde kullanılan geçici kayıtlar kaldırıldı.

## Uygulama arayüzü

![Linux Log Analizi — analiz öncesi masaüstü görünümü](./arayuz-asama-2.webp)

*Başlangıçta sayaçlar sıfırdır. Tablolar boştur ve durum göstergesinde “Analiz bekleniyor” yazar.*

## Desteklenen SSH kayıtları

| Kayıt türü | Giriş sonucu | Analizdeki yeri |
| --- | --- | --- |
| `Accepted password` | Başarılı | Başarılı giriş sayısına eklenir. |
| `Failed password` | Başarısız | Başarısız giriş sayısına ve ilgili IP adresinin deneme geçmişine eklenir. |

Okuyucu, ISO biçiminde zaman damgasıyla başlayan satırlardan tarih, saat, kullanıcı adı ve kaynak IP adresini çıkarır. Zamanı okunamayan veya `from` alanı eksik olan satırları atlayarak sonraki kayda geçer.

## Kurulum ve çalıştırma — Windows

Python 3 ve Tkinter desteği gerekir. Örnek dosyayı incelemek için Kali Linux kurulumu veya çalışan bir SSH servisi gerekmez.

1. **Code → Download ZIP** ile projeyi indirin ve ZIP dosyasını çıkarın.
2. `log_okuyucu.py`, `arayuz.py` ve `ornek_ssh.log` dosyalarının bulunduğu klasörü açın.
3. Dosya Gezgini’nin adres çubuğuna `powershell` yazıp Enter’a basın.

### Log okuyucuyu çalıştırma

```powershell
python log_okuyucu.py
```

Okuyucu, Python’un standart kütüphanesini kullanır. İşlenen kayıtları, eşiğe ulaşan IP adreslerini ve giriş sayılarını terminalde gösterir.

### Masaüstü arayüzünü açma

```powershell
python -m pip install -r requirements.txt
python arayuz.py
```

İlk kurulumdan sonra yalnızca `python arayuz.py` komutu yeterlidir. `kalkan.png` dosyası proje klasöründe bulunmalıdır.

## Kullanım

Terminalde analiz için `log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi)` fonksiyonu kullanılır.

| Parametre | Varsayılan değer | Açıklama |
| --- | --- | --- |
| `dosya_yolu` | `ornek_ssh.log` | İncelenecek SSH kayıt dosyası |
| `zaman_siniri_dk` | 5 | Aynı IP adresi için incelenecek süre (dakika) |
| `deneme_esigi` | 5 | Adresin işaretlenmesi için gereken en az başarısız deneme sayısı |

Arayüzde süre ve eşik oklarla ayrı ayrı değiştirilebilir. Bu aşamada arayüzde yapılan değişiklikler terminaldeki analizi etkilemez.

## Örnek SSH dosyası ve beklenen sonuçlar

[ornek_ssh.log](./ornek_ssh.log) dosyasında 12 kurgusal kayıt bulunur. Bunların 5’i başarılı, 7’si başarısızdır.

**Yedi başarısız girişten beşi aynı IP adresine aittir.** `192.0.2.10` adresi için ilk denemenin saati `14:00:00`, beşinci denemenin saati `14:05:00` olarak kaydedilmiştir. Aralığın bitiş anı da sayıma dahil olduğu için beşinci denemeyle birlikte eşik sağlanır.

| Süre | Deneme eşiği | İşaretlenen IP sayısı | Sonuç |
| --- | --- | --- | --- |
| 5 dakika | 5 | 1 | `192.0.2.10` |
| 5 dakika | 6 | 0 | Deneme sayısı yetersiz. |
| 4 dakika | 5 | 0 | Beş deneme aynı aralığa sığmıyor. |

## Kapsam ve sonuçların yorumlanması

- Başarısız denemeler kaynak IP adresine göre gruplandırılır. Kullanıcı adı değişse de aynı adresten gelen denemeler birlikte sayılır.
- Her IP adresi için eşiğe ulaşan ilk zaman aralığı kaydedilir. Bir adres sonuçlarda en fazla bir kez yer alır.
- İşaretlenen bir adres inceleme gerektirir. Bu sonuç tek başına saldırı kanıtı değildir.
- Uygulama dosyadaki kayıtları inceler. Canlı trafik izlemez ve IP adreslerini engellemez.
- Gerçek SSH günlükleri yerine kurgusal kullanıcı adları ve örnek IP adresleri içeren bir deneme dosyası paylaşılmıştır.

## Kontrol edilen durumlar

Terminalde aynı örnek dosya farklı süre ve eşik değerleriyle incelendi. Tam olarak beşinci dakikada gerçekleşen denemenin sayıma dahil edildiği kontrol edildi.

Arayüzde farklı günlere ait geçici kayıtlarla tarih grupları, sonuç filtreleri ve fare tekerleğiyle kaydırma denendi. Liste en alta kaydırıldıktan sonra filtre değiştirildiğinde ilk kaydın yeniden göründüğü doğrulandı. Tablolar ve alt durum alanı normal ve büyütülmüş pencerede kontrol edildi.

## Dosyalar

- `log_okuyucu.py`: SSH kayıtlarını okuma, girişleri sayma ve şüpheli IP adreslerini belirleme.
- `arayuz.py`: Masaüstü penceresi, ayarlar, özet kartları, tablolar, filtreler ve durum alanı.
- `ornek_ssh.log`: Terminalde kullanılan 12 kurgusal SSH kaydı.
- `kalkan.png`: Uygulamanın başlığındaki kalkan görseli.
- `arayuz-asama-2.webp`: İkinci aşamanın açılış ekranı.
- `requirements.txt`: CustomTkinter ve Pillow bağımlılıkları.
- `README.md`: Kurulum, kullanım, örnek sonuçlar ve geliştirme aşamaları.

## Geliştirme aşamaları

1. **Log okuyucu, analiz ve temel arayüz — Tamamlandı.** SSH kayıtları ayrıştırıldı. IP ve zaman aralığına göre tespit yöntemi geliştirildi. Pencere, ayarlar ve dört özet kartı oluşturuldu.

2. **Giriş kayıtları ve sonuç ekranı — Tamamlandı.** Giriş tabloları, filtreler, tespit nedeni ve durum göstergesi hazırlandı. Arayüz kurgusal kayıtlarla denendi.

3. **Log okuyucunun arayüze bağlanması — Planlandı.** Seçilen dosya, süre ve eşik analiz fonksiyonuna iletilecek. Sonuçlara göre sayaçlar, tablolar, tespit nedeni, inceleme notu ve durum göstergesi otomatik güncellenecek.

4. **Son kontroller ve raporlama — Planlandı.** Terminal ve arayüz sonuçları karşılaştırılacak. Hatalı girdiler ve yeniden analiz denenecek, test sonuçları raporlanacak. CSV çıktısı ek özellik olarak değerlendirilecek.

## Kaynaklar

- [Python — datetime ve timedelta](https://docs.python.org/3/library/datetime.html)
- [Python — Tkinter](https://docs.python.org/3/library/tkinter.html)
- [CustomTkinter — Arayüz bileşenleri](https://customtkinter.tomschimansky.com/documentation/)
- [Pillow — Image modülü](https://pillow.readthedocs.io/en/stable/reference/Image.html)
- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
- [RFC 5737 — Örneklerde kullanılan IPv4 adresleri](https://www.rfc-editor.org/rfc/rfc5737.html)
