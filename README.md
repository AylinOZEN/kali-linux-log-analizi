# Python ile Linux Loglarında Şüpheli Giriş Tespiti

Bu bitirme projesi, Kali Linux ortamından elde edilen SSH log kayıtlarının Python programlama dili ile geliştirilen bir masaüstü uygulaması üzerinden analiz edilmesini amaçlamaktadır.

Proje kapsamında başarılı ve başarısız giriş kayıtları incelenmekte, aynı IP adresinden belirli bir zaman aralığında gerçekleştirilen başarısız giriş denemeleri sayılmakta ve belirlenen deneme eşiğine ulaşan IP adresleri şüpheli olarak işaretlenmektedir.

Uygulama Windows işletim sistemi üzerinde geliştirilmektedir. Kali Linux ise SSH kayıtlarının oluşturulması, incelenmesi ve analiz için gerekli test verilerinin elde edilmesi amacıyla kullanılmaktadır.

---

## Projenin Amacı

Linux sistemlerinde sürekli olarak çok sayıda log kaydı oluşmaktadır. Bu kayıtların manuel olarak incelenmesi, özellikle kısa süre içerisinde gerçekleştirilen tekrarlı başarısız giriş denemelerinin fark edilmesini zorlaştırabilmektedir.

Bu projenin amacı, SSH giriş kayıtlarını otomatik olarak inceleyerek şüpheli giriş denemelerinin daha kolay tespit edilmesini sağlamaktır.

Proje ile hedeflenen özellikler:

- SSH log dosyalarının okunması ve analiz edilmesi
- Başarılı ve başarısız girişlerin ayrıştırılması
- Tarih, saat, kullanıcı adı ve IP adresi bilgilerinin elde edilmesi
- Başarılı ve başarısız giriş sayılarının hesaplanması
- Aynı IP adresinden gerçekleştirilen başarısız girişlerin gruplandırılması
- Belirli bir zaman aralığındaki tekrarlı giriş denemelerinin tespit edilmesi
- Zaman aralığı ve deneme eşiğinin kullanıcı tarafından belirlenebilmesi
- Şüpheli giriş denemelerinin ve tespit nedenlerinin gösterilmesi
- Analiz sonuçlarının masaüstü arayüzü üzerinden incelenebilmesi
- Analiz sonuçlarının raporlanabilmesi

Proje aynı zamanda Linux log yapılarının incelenmesi, Python ile dosya işleme, tarih ve zaman işlemleri, veri analizi ve temel siber güvenlik kontrollerinin uygulanması konularında deneyim kazanmayı hedeflemektedir.

---

## Projenin Mevcut Durumu

**1. aşama tamamlandı. 2. aşamanın geliştirilmesine devam edilmektedir.**

SSH loglarını okuyan ve şüpheli giriş denemelerini tespit eden analiz modülü terminal üzerinden çalışmaktadır.

Masaüstü uygulamasının temel tasarımı oluşturulmuş olup giriş kayıtlarının listelenmesi, filtrelenmesi ve şüpheli giriş denemelerinin görüntülenmesi üzerine çalışılmaktadır.

Log okuyucu ve masaüstü arayüzü henüz birbirine bağlanmamıştır. Bu işlem üçüncü geliştirme aşamasında gerçekleştirilecektir.

| Bileşen | Durum |
| --- | --- |
| SSH log dosyasının okunması | Tamamlandı |
| Giriş kayıtlarının ayrıştırılması | Tamamlandı |
| Başarılı ve başarısız giriş sayaçları | Tamamlandı |
| IP adresine göre gruplandırma | Tamamlandı |
| Zaman aralığına göre analiz | Tamamlandı |
| Şüpheli IP adreslerinin tespiti | Tamamlandı |
| Temel masaüstü arayüzü | Tamamlandı |
| Giriş kayıtları tablosu ve filtreleme | Geliştiriliyor |
| Şüpheli giriş denemelerinin arayüzde gösterilmesi | Geliştiriliyor |
| Log okuyucunun arayüze bağlanması | Planlandı |
| CSV formatında raporlama | Planlandı |
| Son testler ve kontroller | Planlandı |

---

## Kullanılan Teknolojiler ve Araçlar

| Teknoloji / Araç | Kullanım Amacı |
| --- | --- |
| Python 3 | Uygulamanın ve analiz algoritmasının geliştirilmesi |
| Windows | Uygulamanın geliştirilmesi ve çalıştırılması |
| Kali Linux | SSH log kayıtlarının oluşturulması ve incelenmesi |
| VirtualBox | Kali Linux sanal makinesinin çalıştırılması |
| OpenSSH | SSH bağlantılarının ve giriş kayıtlarının oluşturulması |
| journalctl | Linux sistem günlüklerinin incelenmesi ve dosyaya aktarılması |
| Visual Studio Code | Kod geliştirme ortamı |
| CustomTkinter | Masaüstü arayüzünün oluşturulması |
| Tkinter | Arayüz bileşenleri ve Canvas ile simgelerin oluşturulması |
| Pillow | Arayüzde kullanılan görsellerin işlenmesi |
| datetime | Tarih ve saat bilgilerinin işlenmesi |
| timedelta | Zaman aralıklarının hesaplanması |
| GitHub | Projenin aşamalı olarak paylaşılması ve sürüm takibi |

---

## Projenin Geliştirme Süreci

### 1. Python ile Dosya Okuma Çalışmaları

Projenin başlangıcında Python ile dosya okuma, metin parçalama ve döngü işlemleri üzerine çalışmalar gerçekleştirildi.

İlk çalışmalarda aşağıdaki bilgileri içeren basit bir örnek log dosyası kullanıldı:

- Tarih
- Saat
- Kullanıcı adı
- IP adresi
- Giriş sonucu

Örnek kayıt yapısı:

```text
2026-11-19 14:00:00 demo01 192.0.2.10 FAILED
2026-11-19 14:01:00 demo02 192.0.2.20 SUCCESS
2026-11-19 14:02:00 demo01 192.0.2.10 FAILED
```

Bu aşamada aşağıdaki Python işlemleri üzerinde çalışıldı:

- `open()` ile dosya açma
- `read()` ile dosya içeriğini okuma
- `splitlines()` ile kayıtları satırlara ayırma
- `with open()` ile dosya işlemlerini gerçekleştirme
- `for` döngüsü ile kayıtları inceleme
- `strip()` ile gereksiz boşlukları temizleme
- `split()` ile metinleri parçalama
- Koşul ifadeleri ile başarısız girişleri belirleme
- Sayaç kullanarak giriş sayılarını hesaplama

Bu çalışmalar, SSH log okuyucusunun geliştirilmesi için temel oluşturmuştur.

İlgili Python alıştırmalarına aşağıdaki depodan ulaşılabilir:

[Python Alıştırmalarım](https://github.com/AylinOZEN/python-alistirmalar)

---

### 2. Kali Linux Ortamında SSH Log Kayıtlarının İncelenmesi

Basit örnek kayıtlar üzerinde yapılan çalışmalardan sonra gerçek Linux SSH loglarının yapısı incelendi.

VirtualBox üzerinde çalışan Kali Linux sanal makinesinde kontrollü bir test ortamı oluşturuldu.

Bu süreçte:

- SSH servisinin çalışma durumu incelendi.
- SSH servisi başlatıldı.
- Yerel makine üzerinde `localhost` kullanılarak SSH bağlantıları gerçekleştirildi.
- Başarılı ve başarısız parola girişlerine ait kayıtlar oluşturuldu.
- Oluşturulan kayıtlar `journalctl` kullanılarak incelendi.
- SSH kayıtları `short-iso` biçiminde bir log dosyasına aktarıldı.
- VirtualBox ortak klasör özelliği kullanılarak log dosyasına Windows ortamından erişildi.
- Elde edilen kayıtlar Python ile okunarak analiz edildi.

Gerçek SSH kayıtları üzerinde yapılan ilk yerel denemede 1 başarılı ve 3 başarısız giriş kaydı ayrıştırıldı. Başarısız girişlerin zaman bilgileri aynı kaynak IP adresi altında gruplandırıldı.

Bu aşamada Linux ortamından elde edilen kayıtların Python ile işlenebilmesi sağlandı.

---

### 3. SSH Log Okuyucunun Geliştirilmesi

[`log_okuyucu.py`](log_okuyucu.py) dosyası, SSH giriş kayıtlarının okunması ve analiz edilmesi amacıyla geliştirilmiştir.

Log dosyası satır satır okunarak parola ile gerçekleştirilen SSH girişlerine ait kayıtlar belirlenmektedir.

İncelenen temel SSH mesajları:

| SSH Mesajı | Açıklama |
| --- | --- |
| `Accepted password` | Başarılı parola girişi |
| `Failed password` | Başarısız parola girişi |

Her kayıt içerisinden aşağıdaki bilgiler elde edilmektedir:

- Tarih
- Saat
- Kullanıcı adı
- Kaynak IP adresi
- Giriş sonucu

Örnek SSH log kaydı:

```text
2026-11-19T14:00:00+0300 ornek-kali sshd[4101]: Failed password for demo01 from 192.0.2.10 port 51001 ssh2
```

Bu kaydın ayrıştırılması sonucunda elde edilen bilgiler:

| Alan | Değer |
| --- | --- |
| Tarih | 19.11.2026 |
| Saat | 14:00:00 |
| Kullanıcı adı | demo01 |
| IP adresi | 192.0.2.10 |
| Giriş sonucu | Başarısız |

Log kayıtlarında bulunan zaman bilgileri `datetime.fromisoformat()` kullanılarak tarih ve saat nesnelerine dönüştürülmektedir.

Kullanıcı adı ve IP adresi bilgileri, kayıt içerisinde bulunan `from` ifadesinin konumundan yararlanılarak ayrıştırılmaktadır.

Başarılı ve başarısız girişler ayrı sayaçlar kullanılarak hesaplanmaktadır.

---

### 4. IP Adresine Göre Başarısız Girişlerin Gruplandırılması

Başarısız giriş denemelerinin hangi IP adreslerinden gerçekleştirildiğinin belirlenebilmesi için Python sözlük yapısından (`dict`) yararlanılmıştır.

Her IP adresi ayrı bir anahtar olarak tutulmakta ve bu IP adresine ait başarısız girişlerin zaman bilgileri bir liste içerisinde saklanmaktadır.

Örnek gruplandırma:

| IP Adresi | Başarısız Giriş Zamanları |
| --- | --- |
| 192.0.2.10 | 14:00:00, 14:02:00, 14:04:20, 14:04:40, 14:05:00 |
| 192.0.2.11 | 14:03:00 |
| 192.0.2.40 | 14:08:00 |

Bu yapı sayesinde aynı IP adresinden gerçekleştirilen giriş denemeleri birlikte değerlendirilebilmektedir.

Aynı IP adresinden farklı kullanıcı adları kullanılarak gerçekleştirilen başarısız girişler de aynı grup içerisinde incelenmektedir.

---

### 5. Zaman Aralığına Göre Şüpheli Giriş Tespiti

Yalnızca toplam başarısız giriş sayısının yüksek olması, bir IP adresinin şüpheli olarak değerlendirilmesi için yeterli değildir.

Başarısız girişlerin hangi zaman aralığında gerçekleştirildiği de önem taşımaktadır.

Bu nedenle proje kapsamında zaman aralığı ve deneme eşiğine dayalı bir tespit mekanizması geliştirilmiştir.

#### Varsayılan analiz değerleri

| Parametre | Varsayılan Değer | Açıklama |
| --- | --- | --- |
| Zaman aralığı | 5 dakika | Başarısız girişlerin inceleneceği süre |
| Deneme eşiği | 5 | Bir IP adresinin işaretlenmesi için gereken en az başarısız giriş sayısı |

#### Tespit algoritmasının çalışma mantığı

1. Başarısız giriş kayıtları IP adreslerine göre gruplandırılır.
2. Her IP adresine ait zaman bilgileri kronolojik olarak sıralanır.
3. İlk başarısız giriş zamanı başlangıç noktası olarak belirlenir.
4. `timedelta` kullanılarak inceleme aralığının bitiş zamanı hesaplanır.
5. Belirlenen zaman aralığında gerçekleşen başarısız girişler sayılır.
6. Deneme sayısı belirlenen eşiğe ulaşırsa IP adresi şüpheli olarak işaretlenir.
7. Eşiğe ulaşılmadığında bir sonraki başarısız giriş zamanı başlangıç noktası olarak alınır.
8. Aynı işlemler diğer IP adresleri için tekrarlanır.

İnceleme aralığının başlangıç ve bitiş zamanları sayıma dahildir.

Başarılı girişler genel kayıt listesinde gösterilmekte ancak başarısız giriş eşiğinin hesaplanmasına dahil edilmemektedir.

Her IP adresi için belirlenen koşulları sağlayan ilk zaman aralığı kaydedilmekte ve ilgili IP adresi sonuç listesine bir kez eklenmektedir.

Bu yaklaşım, kısa süre içerisinde tekrarlanan başarısız SSH giriş denemelerinin belirlenmesine yardımcı olmaktadır.

---

## Log Analiz Fonksiyonu

Log okuma ve analiz işlemlerinin masaüstü arayüzünden bağımsız olarak gerçekleştirilebilmesi amacıyla analiz kodları bir fonksiyon içerisinde toplanmıştır.

```python
log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi)
```

### Fonksiyon Parametreleri

| Parametre | Açıklama |
| --- | --- |
| `dosya_yolu` | Analiz edilecek SSH log dosyasının yolu |
| `zaman_siniri_dk` | İncelenecek zaman aralığının dakika cinsinden değeri |
| `deneme_esigi` | Şüpheli giriş tespiti için gereken minimum başarısız giriş sayısı |

### Fonksiyonun Döndürdüğü Değerler

| Değişken | İçeriği |
| --- | --- |
| `giris_kayitlari` | Ayrıştırılan tüm geçerli SSH parola giriş kayıtları |
| `supheli_kayitlar` | Şüpheli IP adresleri, deneme sayıları ve zaman aralıkları |
| `basarili_sayaci` | Toplam başarılı giriş sayısı |
| `basarisiz_sayaci` | Toplam başarısız giriş sayısı |

Her giriş kaydı aşağıdaki bilgileri içermektedir:

```text
[Zaman, Kullanıcı Adı, IP Adresi, Giriş Sonucu]
```

Her şüpheli giriş kaydı ise aşağıdaki bilgileri içermektedir:

```text
[IP Adresi, Deneme Sayısı, Aralık Başlangıcı, Aralık Bitişi]
```

Bu yapı sayesinde analiz modülünden elde edilen sonuçların sonraki geliştirme aşamasında masaüstü arayüzüne aktarılması mümkün olacaktır.

---

## Hata Kontrolleri

Programın karşılaşabileceği bazı hataların kontrol edilebilmesi amacıyla çeşitli doğrulama işlemleri eklenmiştir.

| Kontrol Edilen Durum | Programın Davranışı |
| --- | --- |
| Log dosyasının bulunamaması | Dosya yolunun kontrol edilmesi gerektiğini belirten bir uyarı verir. |
| Zaman aralığının tam sayı olmaması | Analizi başlatmaz ve uyarı verir. |
| Deneme eşiğinin tam sayı olmaması | Analizi başlatmaz ve uyarı verir. |
| Zaman aralığının sıfır veya negatif olması | Analizi başlatmaz ve uyarı verir. |
| Deneme eşiğinin sıfır veya negatif olması | Analizi başlatmaz ve uyarı verir. |
| Tarih ve saat bilgisinin dönüştürülememesi | Hatalı kaydı atlayarak sonraki kayda geçer. |
| Gerekli `from` ifadesinin bulunamaması | Hatalı kaydı atlayarak analize devam eder. |
| İlgisiz log satırlarının bulunması | Desteklenen SSH parola giriş mesajlarını içermeyen satırları dikkate almaz. |

Hata kontrolleri için `try`, `except`, `ValueError`, `IndexError` ve `FileNotFoundError` yapılarından yararlanılmıştır.

---

## Masaüstü Arayüzünün Geliştirilmesi

Masaüstü arayüzü Python, CustomTkinter, Tkinter ve Pillow kullanılarak geliştirilmektedir.

Arayüzün amacı, kullanıcıların log dosyalarını terminal üzerinden işlem yapmak zorunda kalmadan analiz edebilmelerini ve sonuçları anlaşılır bir şekilde inceleyebilmelerini sağlamaktır.

### Temel Arayüz Tasarımı

İlk geliştirme aşamasında aşağıdaki bileşenler oluşturulmuştur:

- Ana uygulama penceresi
- Uygulama başlığı ve açıklama alanı
- Kalkan simgesi
- Log dosyası yolu alanı
- Dosya Seç düğmesi
- Zaman aralığı giriş alanı
- Deneme eşiği giriş alanı
- Değer artırma ve azaltma düğmeleri
- Analiz Et düğmesi
- Analiz sonuçlarının gösterileceği özet kartları

Arayüzde kullanılan simgelerden bazıları Tkinter kütüphanesinin `Canvas` bileşeni kullanılarak oluşturulmuştur.

### Analiz Özet Kartları

| Kart | Görevi |
| --- | --- |
| Toplam Kayıt | Analiz edilen geçerli giriş kayıtlarının toplam sayısını göstermek |
| Başarılı | Başarılı giriş sayısını göstermek |
| Başarısız | Başarısız giriş sayısını göstermek |
| İşaretlenen IP | Tespit koşullarını sağlayan farklı IP adreslerinin sayısını göstermek |

### İkinci Aşamada Geliştirilen Arayüz Bileşenleri

Masaüstü arayüzünün ikinci geliştirme aşamasında aşağıdaki özellikler üzerinde çalışılmaktadır:

- Giriş kayıtlarının tablo içerisinde listelenmesi
- Kayıtların tarihlere göre gruplandırılması
- Birden fazla güne ait kayıtların görüntülenmesi
- Başarılı ve başarısız girişlerin farklı renklerle gösterilmesi
- Giriş kayıtlarının filtrelenmesi
- Kaydırılabilir kayıt listesi
- Fare tekerleği ile kaydırma
- Pencere boyutuna göre kayıt alanının düzenlenmesi
- Şüpheli giriş denemeleri tablosu
- Tespit nedeninin gösterilmesi
- Uygulama durum alanı

#### Giriş Kayıtları Tablosu

Giriş kayıtlarının aşağıdaki sütunlar üzerinden görüntülenmesi amaçlanmaktadır:

| Saat | Kullanıcı | IP Adresi | Sonuç |
| --- | --- | --- | --- |
| 14:00:00 | demo01 | 192.0.2.10 | Başarısız |
| 14:01:00 | demo02 | 192.0.2.20 | Başarılı |
| 14:02:00 | demo01 | 192.0.2.10 | Başarısız |
| 14:03:00 | demo03 | 192.0.2.11 | Başarısız |
| 14:04:00 | demo04 | 192.0.2.15 | Başarılı |

Kayıtların daha kolay incelenebilmesi amacıyla üç farklı filtre oluşturulmaktadır:

- **Tümü:** Bütün giriş kayıtlarını gösterir.
- **Başarılı:** Yalnızca başarılı girişleri gösterir.
- **Başarısız:** Yalnızca başarısız girişleri gösterir.

#### Şüpheli Giriş Denemeleri

Belirlenen zaman aralığı ve deneme eşiğine ulaşan IP adreslerinin ayrı bir tablo içerisinde gösterilmesi amaçlanmaktadır.

| IP Adresi | Deneme Sayısı | Aralık Başlangıcı | Aralık Bitişi |
| --- | --- | --- | --- |
| 192.0.2.10 | 5 | 19.11.2026 14:00:00 | 19.11.2026 14:05:00 |

Şüpheli olarak işaretlenen IP adreslerinin hangi nedenle tespit edildiğinin de kullanıcıya açıklanması planlanmaktadır.

Örnek tespit nedeni:

> 5 dakika içerisinde aynı IP adresinden 5 başarısız giriş denemesi tespit edildi.

**Not:** İkinci aşamada arayüz bileşenlerinin tasarımı ve davranışları kurgusal kayıtlar üzerinden kontrol edilmektedir. Gerçek analiz sonuçlarının arayüze aktarılması üçüncü aşamada gerçekleştirilecektir.

---

## Veri Gizliliği ve Test Kayıtları

SSH log dosyaları sistem ve kullanıcı bilgileri içerebilmektedir.

Bu bilgiler arasında şunlar yer alabilir:

- Gerçek IP adresleri
- Kullanıcı adları
- Bilgisayar ve makine adları
- Bağlantı tarihleri ve saatleri
- Bağlantı noktaları
- Sistem ortamına ait bilgiler

Bu nedenle gerçek sistem kayıtları yalnızca yerel test ortamında kullanılmaktadır.

**Gerçek SSH log dosyaları GitHub deposunda paylaşılmamaktadır.**

Projenin kişisel veya hassas bilgiler paylaşılmadan incelenebilmesi ve çalıştırılabilmesi amacıyla gerçek SSH kayıtlarının biçimini örnek alan kurgusal bir log dosyası hazırlanmıştır.

Depoda bulunan [`ornek_ssh.log`](ornek_ssh.log) dosyasındaki kullanıcı adları, makine adı ve giriş senaryoları kurgusaldır.

Örnek IP adresleri, [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html) kapsamında dokümantasyon ve örneklendirme amacıyla ayrılmış olan `192.0.2.0/24` (TEST-NET-1) adres aralığından seçilmiştir.

---

## Proje Dosyaları

| Dosya | Açıklama |
| --- | --- |
| [`log_okuyucu.py`](log_okuyucu.py) | SSH log kayıtlarını okuyan, ayrıştıran ve şüpheli giriş denemelerini tespit eden Python modülü |
| [`arayuz.py`](arayuz.py) | Masaüstü uygulamasının arayüz bileşenlerini içeren Python dosyası |
| [`ornek_ssh.log`](ornek_ssh.log) | Analiz işlemlerinin denenebilmesi için hazırlanmış kurgusal SSH kayıtları |
| [`kalkan.png`](kalkan.png) | Uygulamanın başlık alanında kullanılan görsel |
| [`requirements.txt`](requirements.txt) | Uygulamanın ihtiyaç duyduğu harici Python kütüphaneleri |
| [`README.md`](README.md) | Projenin amacı, geliştirme süreci, kurulum bilgileri ve test sonuçları |

Projenin çalıştırılması sırasında ilgili dosyaların aynı proje klasörü içerisinde bulunması gerekmektedir.

---

## Kurulum ve Çalıştırma

### Gereksinimler

- Windows işletim sistemi
- Python 3.11 veya üzeri önerilir
- pip
- CustomTkinter
- Pillow
- Tkinter

Depoda bulunan kurgusal SSH log dosyasını analiz etmek için bilgisayarda Kali Linux, VirtualBox veya çalışan bir SSH servisinin bulunması gerekmemektedir.

### 1. Projenin İndirilmesi

Projeyi aşağıdaki komut ile bilgisayarınıza klonlayabilirsiniz:

```bash
git clone https://github.com/AylinOZEN/kali-linux-log-analizi.git
```

Proje klasörüne geçin:

```powershell
cd kali-linux-log-analizi
```

Alternatif olarak GitHub üzerinden **Code → Download ZIP** seçeneğini kullanarak proje dosyalarını indirebilir ve ZIP dosyasını çıkartabilirsiniz.

### 2. Gerekli Kütüphanelerin Kurulması

Proje klasörü içerisinde bir terminal açarak aşağıdaki komutu çalıştırın:

```powershell
python -m pip install -r requirements.txt
```

`requirements.txt` dosyasında bulunan harici kütüphaneler:

```text
customtkinter
Pillow
```

`datetime`, `timedelta` ve `tkinter` için ayrıca pip üzerinden paket kurulması gerekmez. Windows üzerinde kullanılan Python kurulumunda Tkinter bileşeninin bulunması gerekmektedir.

### 3. SSH Log Okuyucunun Çalıştırılması

SSH log okuyucusunu terminal üzerinden çalıştırmak için:

```powershell
python log_okuyucu.py
```

Program, mevcut sürümde proje klasöründeki `ornek_ssh.log` dosyasını okuyarak analiz işlemini gerçekleştirmektedir.

Analiz sonucunda:

- Giriş kayıtları
- Kullanıcı adları
- IP adresleri
- Giriş tarihleri ve saatleri
- Giriş sonuçları
- Şüpheli IP adresleri
- Başarılı giriş sayısı
- Başarısız giriş sayısı

terminal üzerinden görüntülenebilmektedir.

### 4. Masaüstü Arayüzünün Çalıştırılması

Masaüstü arayüzünü çalıştırmak için:

```powershell
python arayuz.py
```

`kalkan.png` dosyasının `arayuz.py` ile aynı klasörde bulunması gerekmektedir.

Sisteminizde `python` komutu yerine Windows Python Başlatıcısı kullanılıyorsa komutlarda `python` yerine `py -3` yazabilirsiniz.

**Mevcut sürümde log okuyucu ve masaüstü arayüzü birbirinden bağımsız olarak çalışmaktadır.**

Arayüzde bulunan Dosya Seç ve Analiz Et düğmelerinin analiz modülüyle bağlantısı üçüncü geliştirme aşamasında tamamlanacaktır.

---

## Örnek Analiz ve Test Sonuçları

Projenin analiz algoritmasını kontrol etmek amacıyla 12 adet kurgusal SSH giriş kaydı içeren `ornek_ssh.log` dosyası hazırlanmıştır.

### Örnek Dosyanın İçeriği

| Kayıt Türü | Sayı |
| --- | ---: |
| Toplam giriş kaydı | 12 |
| Başarılı giriş | 5 |
| Başarısız giriş | 7 |
| Varsayılan ayarlarla işaretlenen IP | 1 |

### Şüpheli Giriş Senaryosu

Örnek dosya içerisinde `192.0.2.10` IP adresinden gerçekleştirilen başarısız giriş denemeleri aşağıdaki gibidir:

| Saat | Kullanıcı | IP Adresi | İlk Denemeden Sonra Geçen Süre |
| --- | --- | --- | --- |
| 14:00:00 | demo01 | 192.0.2.10 | 0 saniye |
| 14:02:00 | demo01 | 192.0.2.10 | 2 dakika |
| 14:04:20 | demo01 | 192.0.2.10 | 4 dakika 20 saniye |
| 14:04:40 | demo05 | 192.0.2.10 | 4 dakika 40 saniye |
| 14:05:00 | demo06 | 192.0.2.10 | 5 dakika |

Bu örnekte aynı IP adresinden farklı kullanıcı adları kullanılarak 5 dakika içerisinde toplam 5 başarısız giriş denemesi gerçekleştirilmiştir.

Varsayılan deneme eşiği 5 olduğundan ilgili IP adresi şüpheli olarak işaretlenmektedir.

Beşinci giriş denemesi tam olarak belirlenen zaman aralığının bitişinde gerçekleşmektedir. Algoritma başlangıç ve bitiş zamanlarını sayıma dahil ettiği için bu kayıt da değerlendirmeye alınmaktadır.

### Terminal Çıktısı

Varsayılan analiz ayarlarıyla elde edilen terminal çıktısının özet bölümü:

```text
!!! EŞİĞE ULAŞILDI !!! | IP Adresi: 192.0.2.10 | Deneme Sayısı: 5

Başarılı Giriş Sayısı:  5
Başarısız Giriş Sayısı:  7
```

Toplam 7 başarısız giriş bulunmasına rağmen diğer iki başarısız giriş farklı IP adreslerinden gerçekleştirildiği için yalnızca bir IP adresi işaretlenmektedir.

---

## Farklı Zaman Aralıkları ve Deneme Eşikleri ile Testler

Analiz algoritmasının farklı koşullarda doğru çalışıp çalışmadığını kontrol etmek amacıyla aynı örnek log dosyası farklı zaman aralıkları ve deneme eşikleri ile analiz edilmiştir.

| Zaman Aralığı | Deneme Eşiği | Toplam Kayıt | Başarılı | Başarısız | İşaretlenen IP Sayısı |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 dakika | 5 | 12 | 5 | 7 | 1 |
| 5 dakika | 6 | 12 | 5 | 7 | 0 |
| 4 dakika | 5 | 12 | 5 | 7 | 0 |
| 6 dakika | 5 | 12 | 5 | 7 | 1 |
| 4 dakika | 4 | 12 | 5 | 7 | 1 |

### Test Sonuçlarının Değerlendirilmesi

- **5 dakika ve 5 deneme:** Belirlenen eşik sağlandığı için `192.0.2.10` IP adresi işaretlenmiştir.
- **5 dakika ve 6 deneme:** Belirlenen süre içerisinde 6 başarısız giriş bulunmadığı için herhangi bir IP adresi işaretlenmemiştir.
- **4 dakika ve 5 deneme:** Başarısız girişlerin tamamı 4 dakikalık zaman aralığına sığmadığı için herhangi bir IP adresi işaretlenmemiştir.
- **6 dakika ve 5 deneme:** Belirlenen süre içerisinde 5 başarısız giriş bulunduğu için ilgili IP adresi işaretlenmiştir.
- **4 dakika ve 4 deneme:** Saat 14:02:00'de başlayan inceleme aralığında 4 başarısız giriş bulunduğu için ilgili IP adresi işaretlenmiştir.

Bu testler, yalnızca toplam başarısız giriş sayısının değil, girişlerin gerçekleştiği zaman aralığının da analiz sonucunu etkilediğini göstermektedir.

### Ek Kontroller

Analiz modülünün geliştirilmesi sırasında aşağıdaki durumlar da kontrol edilmiştir:

| Test Durumu | Gözlenen Sonuç |
| --- | --- |
| Kayıtların kronolojik sırada olmaması | Zaman bilgileri sıralanarak analiz gerçekleştirildi. |
| Birden fazla IP adresinin eşik değerine ulaşması | İlgili IP adresleri ayrı ayrı işaretlendi. |
| Aynı IP adresinden farklı kullanıcı adlarıyla giriş yapılması | Başarısız girişler aynı IP adresi altında değerlendirildi. |
| Geçersiz tarih bilgisi bulunması | Hatalı kayıt atlanarak analize devam edildi. |
| Dosyanın bulunamaması | Kullanıcıya uyarı mesajı verildi. |
| Geçersiz zaman aralığı veya deneme eşiği girilmesi | Analiz işlemi başlatılmadı. |

---

## Projenin Kapsamı ve Sınırlamaları

Proje, SSH log kayıtları üzerinden gerçekleştirilen temel bir güvenlik analizi uygulamasıdır.

Mevcut analiz mekanizması:

- ISO biçiminde zaman bilgisi içeren SSH parola giriş kayıtlarını işlemektedir.
- `Accepted password` ve `Failed password` mesajlarını değerlendirmektedir.
- Aynı IP adresinden gerçekleştirilen tekrarlı başarısız giriş denemelerini incelemektedir.
- Belirlenen zaman aralığı ve deneme eşiğine göre şüpheli IP adreslerini tespit etmektedir.
- Kullanıcı tarafından sağlanan log dosyaları üzerinden çalışmaktadır.

Bir IP adresinin şüpheli olarak işaretlenmesi, ilgili adresin belirlenen analiz koşullarını sağladığını göstermektedir. Bu durum tek başına kesin bir siber saldırı kanıtı değildir.

Uygulama canlı ağ trafiğini izlememekte, sistem üzerinde otomatik müdahalede bulunmamakta ve IP adreslerini engellememektedir.

Projenin temel amacı, kayıtlar üzerinden şüpheli giriş davranışlarının tespit edilmesini ve incelenmesini kolaylaştırmaktır.

---

## Geliştirme Aşamaları

Proje, geliştirme sürecinin takip edilebilmesi amacıyla dört ana aşamaya ayrılmıştır. Her aşamada gerçekleştirilen çalışmalar GitHub deposuna ayrı olarak eklenecektir.

| Aşama | Kapsam | Durum |
| --- | --- | --- |
| **1. Log okuyucu, analiz ve temel arayüz** | SSH kayıtlarının ayrıştırılması, başarılı ve başarısız girişlerin sayılması, IP adresine ve zaman aralığına göre analiz, kurgusal test dosyasının hazırlanması, temel masaüstü penceresi, analiz ayarları ve özet kartlarının oluşturulması | Tamamlandı |
| **2. Arayüzün tamamlanması** | Giriş kayıtları tablosu, tarihlere göre gruplandırma, filtreleme, kaydırma işlemleri, şüpheli giriş denemeleri tablosu, tespit nedeni ve durum alanının oluşturulması | Geliştiriliyor |
| **3. Log okuyucunun arayüze bağlanması** | Dosya seçme işlemi, zaman aralığı ve deneme eşiğinin analiz fonksiyonuna aktarılması, analiz işleminin başlatılması, özet kartlarının ve tabloların güncellenmesi, ilgili kayıtların ve tespit nedenlerinin gösterilmesi | Planlandı |
| **4. Son kontroller ve raporlama** | Terminal ve arayüz sonuçlarının karşılaştırılması, farklı zaman aralıkları ve deneme eşikleriyle testler, hatalı giriş kontrolleri, yeniden analiz işlemleri, Kali Linux ortamından elde edilen SSH kayıtlarıyla doğrulama, CSV çıktısı ve proje belgelerinin tamamlanması | Planlandı |

---

## Geliştirme Sürecinde Yararlanılan Python Konuları

- Dosya okuma ve dosya işlemleri
- Metin parçalama ve düzenleme
- Koşul ifadeleri
- Döngüler
- Listeler
- Sözlükler
- Fonksiyonlar
- Parametre kullanımı
- Fonksiyonlardan birden fazla değer döndürme
- Tarih ve saat işlemleri
- Zaman aralığı hesaplamaları
- Verilerin sıralanması ve gruplandırılması
- Hata yakalama ve istisna yönetimi
- Modüler programlama
- Grafiksel kullanıcı arayüzü geliştirme
- Olay tabanlı programlama
- Arayüz bileşenlerinin yönetimi

---

## Kaynaklar

### Linux ve SSH

- [Kali Linux Documentation](https://www.kali.org/docs/)
- [OpenSSH Documentation](https://www.openssh.com/manual.html)
- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)

### Log Analizi ve Güvenlik

- [NIST SP 800-92 — Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final)
- [Fail2Ban — Yapılandırma ve eşik değerleri](https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf)
- [RFC 5737 — IPv4 Address Blocks Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc5737.html)

### Python ve Masaüstü Arayüzü

- [Python Documentation](https://docs.python.org/3/)
- [Python — Dosya Okuma ve Yazma İşlemleri](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python — Tarih ve Saat İşlemleri](https://docs.python.org/3/library/datetime.html)
- [Python — Hatalar ve İstisnalar](https://docs.python.org/3/tutorial/errors.html)
- [Python — Tkinter](https://docs.python.org/3/library/tkinter.html)
- [CustomTkinter Documentation](https://customtkinter.tomschimansky.com/documentation/)
- [Pillow Documentation](https://pillow.readthedocs.io/en/stable/)

---

## Proje Bilgileri

| Bilgi | Açıklama |
| --- | --- |
| Proje Adı | Python ile Linux Loglarında Şüpheli Giriş Tespiti |
| Proje Türü | Lisans Bitirme Projesi |
| Üniversite | Burdur Mehmet Akif Ersoy Üniversitesi |
| Fakülte | Bucak Zeliha Tolunay Uygulamalı Bilimler Fakültesi |
| Bölüm | Bilişim Sistemleri ve Teknolojileri |
| Geliştiren | Aylin Özen |
| Programlama Dili | Python |
| Uygulama Türü | Masaüstü Uygulaması |
| Akademik Yıl | 2026-2027 |

## İletişim

**Aylin Özen**

GitHub: [AylinOZEN](https://github.com/AylinOZEN)
