# Linux Sistemlerinde Şüpheli Giriş Denemelerinin Tespiti ve Log Analizi

Kali Linux için Python 3 ile geliştirilen bu bitirme projesi, SSH günlüklerindeki başarılı ve başarısız parola girişlerini inceler. Aynı IP adresinden belirli bir süre içinde gelen başarısız denemeleri sayar ve belirlenen eşiğe ulaşan adresleri işaretler.

## Mevcut durum: 1. aşama — SSH log okuyucu, şüpheli giriş analizi ve masaüstü arayüzü

**Log okuyucu ve analiz terminalde çalışıyor.** Masaüstü arayüzü geliştiriliyor. Bu aşamada iki Python dosyası ayrı ayrı çalıştırılır.

| Bileşen | Bu sürümde ne yapılabilir? |
| --- | --- |
| [`log_okuyucu.py`](log_okuyucu.py) | SSH kayıtlarını okur, girişleri listeler, başarılı ve başarısız girişleri sayar. IP adresi, süre ve deneme eşiğine göre şüpheli girişleri belirler. |
| [`arayuz.py`](arayuz.py) | Masaüstü penceresini açar. Zaman aralığı ve deneme eşiği oklarla değiştirilebilir. Dört özet kartı görüntülenir. |

**Analizi denemek için** proje klasöründe `python3 log_okuyucu.py` komutunu çalıştırın. Okuyucu, bu sürümle birlikte gelen [`ornek_ssh.log`](ornek_ssh.log) dosyasını kullanır.

Arayüzdeki **Dosya Seç** ve **Analiz Et** düğmeleri henüz okuyucuya bağlı değildir. Arayüzde değiştirilen değerler terminaldeki analizi etkilemez. Kartlardaki `0` değerleri başlangıç değerleridir.

## İlk aşamada yapılanlar

### SSH log okuyucu ve giriş kayıtları

- Günlük dosyası satır satır okunur. `Accepted password` ve `Failed password` içeren satırlar seçilir.
- Her girişten tarih, saat, kullanıcı adı, kaynak IP adresi ve giriş sonucu çıkarılır.
- Zaman bilgisi `datetime.fromisoformat()` ile dönüştürülür. Kayıttaki saat dilimi bilgisi korunur.
- Kayıtlar **Başarılı** veya **Başarısız** olarak listelenir. Her iki sonuç için ayrı sayaç tutulur.
- Dosya bulunamadığında veya süre ve eşik pozitif tam sayı olmadığında açıklayıcı bir mesaj verilir. Tarihi okunamayan ya da `from` alanı eksik olan satırlar atlanır ve sonraki kayıtlar işlenir.

### IP adresi ve zaman aralığına göre şüpheli giriş tespiti

`log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi)` fonksiyonu her kaynak IP adresini ayrı değerlendirir.

1. Başarısız girişlerin zamanlarını IP adresine göre bir sözlükte gruplandırır.
2. Her IP adresine ait zaman listesini sıralar.
3. Her başarısız girişten başlayarak `timedelta` ile inceleme aralığının bitişini hesaplar. Başlangıç ve bitiş anlarını sayıma dahil eder.
4. Deneme sayısı eşiğin altında kalırsa başlangıcı bir sonraki başarısız girişe kaydırır.
5. Eşiğe ulaşan ilk aralığı kaydeder ve sonraki IP adresine geçer. Her IP adresi sonuçlara en fazla bir kez eklenir.

Başarılı girişler genel listede yer alır ancak eşik hesabına katılmaz. Aynı IP adresinden farklı kullanıcı adlarıyla yapılan başarısız denemeler birlikte sayılır.

### Masaüstü arayüzü

- CustomTkinter ile **Linux Log Analizi** penceresi oluşturuldu. Başlık alanına Pillow ile kalkan görseli eklendi.
- Dosya yolu kutusu, **Dosya Seç** ve **Analiz Et** düğmeleri üst şeride yerleştirildi.
- Zaman aralığı ve deneme eşiği için bağımsız artırma ve azaltma okları hazırlandı. Basılan ok renk değiştirir ve bırakıldığında eski rengine döner.
- **Toplam kayıt**, **Başarılı**, **Başarısız** ve **İşaretlenen IP** kartları oluşturuldu. Oklar ve kart simgeleri Tkinter Canvas ile çizildi.

## Analiz ayarları ve sonuçlar

| Parametre | Varsayılan değer | Açıklama |
| --- | --- | --- |
| `dosya_yolu` | `ornek_ssh.log` | Okuyucu doğrudan çalıştırıldığında açılan dosya |
| `zaman_siniri_dk` | 5 | Aynı adresten gelen başarısız girişlerin sayılacağı süre, dakika cinsinden |
| `deneme_esigi` | 5 | Bir IP adresinin işaretlenmesi için bu sürede gereken en az başarısız giriş sayısı |

Fonksiyon, terminale yazdırdığı özetin yanında dört değer döndürür:

| Dönüş değeri | İçeriği | Arayüzde kullanılacağı yer |
| --- | --- | --- |
| `giris_kayitlari` | Zaman, kullanıcı, kaynak IP ve sonuç | Giriş kayıtları tablosu ve toplam kayıt sayısı |
| `supheli_kayitlar` | IP, aralıktaki deneme sayısı, aralığın başlangıcı ve bitişi | Şüpheli giriş ayrıntıları ve işaretlenen farklı IP sayısı |
| `basarili_sayaci` | Başarılı giriş sayısı | Başarılı kartı |
| `basarisiz_sayaci` | Başarısız giriş sayısı | Başarısız kartı |

**Zaman aralığının bitişi**, başlangıca seçilen sürenin eklenmesiyle hesaplanır. Örneğin saat 14:00'te başlayan 6 dakikalık bir aralık 14:06'da biter. Son deneme 14:05'te yapılmış olsa da fonksiyon aralığın bitişi olarak 14:06'yı döndürür.

## Geliştirme ve test ortamı

### Örnek kayıtlarla dosya okuma

İlk Python çalışmalarında, tarih, saat, kullanıcı adı, IP adresi ve sonuç olmak üzere beş alan içeren `ornek_girisler.log` dosyası kullanıldı. Önce `read()` ve `splitlines()` ile kayıtlar satırlara ayrıldı. Ardından `with open(...)` ve `for` döngüsüyle dosya satır satır işlendi. `strip()` ve `split()` ile alanlar ayrıştırılarak `FAILED` kayıtları listelendi ve sayıldı.

Bu ilk çalışma [Python alıştırmaları deposunda](https://github.com/AylinOZEN/python-alistirmalar) yer alır. Buradaki log okuyucu ise SSH günlük mesajlarını işler. Kullanıcı adını `from` ifadesinden önceki alandan, IP adresini sonraki alandan alır.

### Kali Linux üzerinde yerel SSH denemeleri

VirtualBox üzerinde çalışan Kali Linux sanal makinesinde SSH servisi başlatıldı. Aynı makineye `localhost` üzerinden başarılı ve başarısız parola girişleri yapıldı. Kayıtlar `journalctl` ile incelendi, `short-iso` biçiminde dosyaya aktarıldı ve VirtualBox ortak klasörü üzerinden Windows'taki geliştirme ortamında okundu.

Bu yerel denemede **1 başarılı ve 3 başarısız giriş** ayrıştırıldı. Üç başarısız denemenin zamanı aynı kaynak IP adresi altında toplandı.

## Veri gizliliği ve test ortamı

Gerçek SSH günlükleri kullanıcı adları, IP adresleri, makine adları ve bağlantı saatleri içerebildiği için yalnızca yerel test ortamında tutulur. **Gerçek SSH kayıtları GitHub deposunda paylaşılmaz.**

Uygulamayı kişisel kayıtlar olmadan denemek için SSH günlük biçimini örnek alan 12 satırlık bir test dosyası hazırlandı. `ornek_ssh.log` içindeki kullanıcı ve makine adları kurgusaldır. IP adresleri, [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html) ile dokümantasyon için ayrılan `192.0.2.0/24` (TEST-NET-1) aralığından seçildi.

## Kurulum ve çalıştırma — Kali Linux

1. GitHub'da **Code → Download ZIP** ile projeyi indirin ve ZIP dosyasını çıkarın.
2. `log_okuyucu.py`, `ornek_ssh.log` ve `arayuz.py` dosyalarının bulunduğu klasörde terminal açın.
3. Aşağıdaki iki bileşeni ayrı ayrı çalıştırın.

### 1. Log okuyucuyu çalıştırma

Okuyucu Python 3'ün standart kütüphanesini kullanır. Örnek dosyayı analiz etmek için ek paket kurmak veya SSH servisini başlatmak gerekmez.

```bash
python3 log_okuyucu.py
```

Komut, çalıştırıldığı klasörde `ornek_ssh.log` dosyasını arar. Önce ayrıştırılan kayıtları, ardından eşiğe ulaşan IP adreslerini ve giriş sayılarını terminale yazar.

### 2. Masaüstü arayüzünü çalıştırma

Kali Linux masaüstünde ilk kurulum için proje klasöründe şu komutları çalıştırın:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-tk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Arayüzü açmak için:

```bash
.venv/bin/python arayuz.py
```

Sonraki açılışlarda yalnızca son komut yeterlidir. `kalkan.png` dosyası `arayuz.py` ile aynı klasörde bulunmalıdır.

## Kullanım ve deneme sonuçları

### Kurgusal SSH örneği — 5 dakika içinde 5 başarısız deneme

`ornek_ssh.log` dosyasındaki ilk kurgusal kayıt:

```text
2026-11-19T14:00:00+0300 ornek-kali sshd[4101]: Failed password for demo01 from 192.0.2.10 port 51001 ssh2
```

Dosyada 5 başarılı ve 7 başarısız giriş bulunur. Aşağıdaki tablo, aynı IP adresinden gelen beş başarısız denemeyi gösterir.

| Saat | Kullanıcı | IP adresi | İlk denemeden sonra geçen süre |
| --- | --- | --- | --- |
| 14:00:00 | demo01 | 192.0.2.10 | 0 saniye |
| 14:02:00 | demo01 | 192.0.2.10 | 2 dakika |
| 14:04:20 | demo01 | 192.0.2.10 | 4 dakika 20 saniye |
| 14:04:40 | demo05 | 192.0.2.10 | 4 dakika 40 saniye |
| 14:05:00 | demo06 | 192.0.2.10 | 5 dakika |

Son iki denemede kullanıcı adı değişir. Kaynak IP aynı olduğundan beş kayıt birlikte değerlendirilir. Beşinci deneme tam 5. dakikada gerçekleşir. Okuyucu bu denemeyi de sayıma dahil eder.

### Terminal çıktısı

Varsayılan ayarlarla yapılan çalıştırmanın özet bölümü:

```text
!!! EŞİĞE ULAŞILDI !!! | IP Adresi: 192.0.2.10 | Deneme Sayısı: 5

Başarılı Giriş Sayısı:  5
Başarısız Giriş Sayısı:  7
```

Aynı örnek dosya farklı süre ve eşik değerleriyle `log_analiz_et` fonksiyonuna verildiğinde alınan sonuçlar:

| Süre | Eşik | Toplam kayıt | Başarılı | Başarısız | İşaretlenen IP |
| --- | --- | --- | --- | --- | --- |
| 5 dakika | 5 | 12 | 5 | 7 | 1 (`192.0.2.10`) |
| 5 dakika | 6 | 12 | 5 | 7 | 0 |
| 4 dakika | 5 | 12 | 5 | 7 | 0 |

Kalan iki başarısız giriş farklı adreslere aittir. Bu nedenle toplam yedi başarısız giriş olmasına rağmen varsayılan ayarlarla yalnızca bir IP adresi işaretlenir.

### Arayüz kontrolleri

1. Uygulamayı açın. **Zaman aralığı (dk)** ve **Deneme eşiği** alanlarında 5 yazdığını kontrol edin.
2. Zaman aralığının yukarı okuna basın. Süre 6 dakikaya çıkar, deneme eşiği 5 olarak kalır.
3. Süreyi tekrar 5'e indirin. Deneme eşiğinin aşağı okuna basın. Eşik 4'e düşer, süre 5 dakika olarak kalır.
4. Aşağı okla değeri 1'e kadar azaltın. Tekrar bastığınızda değer 1'de kalır.

## Kontrol edilen durumlar

Kurgusal SSH dosyasıyla yapılan terminal denemelerinde Python 3.12.16 kullanıldı. Aşağıdaki ek kontroller için örnek verinin geçici kopyaları kullanıldı.

| Kontrol | Gözlenen sonuç |
| --- | --- |
| Kayıtların ters sırada verilmesi | Zamanlar IP adresine göre sıralandı ve aynı adres işaretlendi. |
| İki farklı IP adresinin eşiğe ulaşması | Her iki adres de ayrı ayrı sonuçlara eklendi. |
| Geçersiz tarih veya eksik `from` alanı | Hatalı satırlar atlandı ve geçerli kayıtların analizi sürdü. |
| Dosyanın bulunamaması | Dosya yolu uyarısı verildi. Boş listeler ve sıfır sayaçlar döndürüldü. |
| Sürenin 0 veya eşiğin metin olarak verilmesi | İlgili uyarı verildi ve analiz başlatılmadı. |

Masaüstü arayüzünde pencerenin açılması, kalkan görseli, dört simgeli özet kartı, süre ve eşik oklarının ayrı çalışması ve tıklama sırasında renk değişimi kontrol edildi. Terminal sonuçlarının arayüzde gösterilmesi, iki bileşen birbirine bağlandıktan sonra sınanacak.

## Kapsam ve sonuçların yorumlanması

- Okuyucu, zaman damgasıyla başlayan ve `Accepted password` veya `Failed password` içeren SSH parola kayıtlarına göre geliştirildi. Diğer günlük biçimleri ve kimlik doğrulama yöntemleri ayrıca ele alınmalıdır.
- Bir IP adresinin işaretlenmesi, belirlenen sürede deneme eşiğine ulaşıldığını gösterir. Tek başına saldırı kanıtı değildir.
- Analiz dosyadaki kayıtlarla sınırlıdır. Uygulama canlı trafik izlemez ve IP adreslerini otomatik olarak engellemez.

## Dosyalar

| Dosya | Görevi |
| --- | --- |
| [`log_okuyucu.py`](log_okuyucu.py) | SSH kayıtlarını ayrıştıran, sayaçları hesaplayan ve şüpheli IP adreslerini belirleyen Python modülü |
| [`ornek_ssh.log`](ornek_ssh.log) | Okuyucunun varsayılan olarak kullandığı 12 kurgusal SSH kaydı |
| [`arayuz.py`](arayuz.py) | Geliştirilmekte olan masaüstü penceresi, analiz ayarları ve özet kartları |
| [`kalkan.png`](kalkan.png) | Başlık alanında kullanılan kalkan görseli |
| [`requirements.txt`](requirements.txt) | Arayüz için gerekli CustomTkinter ve Pillow paketleri |
| `README.md` | Proje kapsamı, geliştirme süreci, çalıştırma adımları ve test sonuçları |

## Geliştirme aşamaları

| Aşama | Kapsam | Durum |
| --- | --- | --- |
| 1. Log okuyucu, analiz ve temel arayüz | SSH kayıtlarının ayrıştırılması, sayaçlar, IP ve zaman analizi, kurgusal örnek dosya, pencere, ayarlar ve özet kartları | Okuyucu ve arayüz ayrı çalışıyor. |
| 2. Arayüzün tamamlanması | Giriş kayıtları tablosu, filtreler, şüpheli giriş ayrıntıları ve durum alanı | Planlandı |
| 3. Okuyucunun arayüze bağlanması | Dosya seçimi, süre ve eşik bilgilerinin analiz fonksiyonuna iletilmesi, kartların ve sonuç alanlarının güncellenmesi | Planlandı |
| 4. Son kontroller ve raporlama | Terminal ve arayüz sonuçlarını karşılaştırma, hatalı girdiler ve yeniden analiz, CSV çıktısı, Kali Linux üzerinde son denemeler ve belge güncellemesi | Planlandı |

## Kaynaklar

- [Kali Linux — Python paketleri ve sanal ortamlar](https://www.kali.org/docs/general-use/python3-external-packages/)
- [systemd — journalctl ile sistem günlüklerini inceleme](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
- [Python — Tarih, saat ve süre işlemleri](https://docs.python.org/3/library/datetime.html)
- [Python — Sanal ortamlar](https://docs.python.org/3/library/venv.html)
- [Python — Tkinter](https://docs.python.org/3/library/tkinter.html)
- [CustomTkinter — Arayüz bileşenleri](https://customtkinter.tomschimansky.com/documentation/)
- [Pillow — Image modülü](https://pillow.readthedocs.io/en/stable/reference/Image.html)
