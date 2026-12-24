# Linux Sistemlerinde Şüpheli Giriş Denemelerinin Tespiti ve Log Analizi

Bu bitirme projesinde, Kali Linux’tan alınan SSH günlüklerini Windows üzerinde Python ile analiz ediyorum. Amacım, aynı IP adresinden kısa sürede tekrarlanan başarısız parola girişlerini belirlemek ve bir adresin neden işaretlendiğini kullanıcıya göstermek.

## Projenin mevcut durumu

**2. aşama tamamlandı: Masaüstü arayüzü hazır.** Log okuyucu terminalde çalışıyor. Bu sürümde okuyucu ve arayüz ayrı ayrı çalıştırılıyor. **Dosya Seç** ve **Analiz Et** düğmeleri 3. aşamada okuyucuya bağlanacak.

## Masaüstü arayüzü

![Linux Log Analizi uygulamasının ikinci aşamadaki açılış ekranı: boş tablolar, sıfır değerli sayaçlar ve Analiz bekleniyor durumu](./arayuz-asama-2.webp)

*Uygulamanın analiz öncesi görünümü. Henüz dosya seçilmediği için tarih ve kayıt alanları boş, sayaçlar sıfırdır. Sağ altta “Analiz bekleniyor” yazısı görünür.*

## Geliştirme aşamaları

| Aşama | Kapsam | Durum |
| --- | --- | --- |
| 1. Log okuyucu, analiz ve temel arayüz | SSH kayıtlarını ayrıştırma, girişleri sayma, IP ve zaman analizi, örnek dosya, pencere ve özet kartları | Tamamlandı |
| 2. Arayüzün tamamlanması | Tarihe göre gruplandırma, filtreler, kaydırma, şüpheli giriş tablosu, tespit nedeni ve durum alanı | Tamamlandı |
| 3. Okuyucunun arayüze bağlanması | Seçilen dosyayı, süreyi ve eşiği analiz fonksiyonuna iletme; sonuçları arayüzde otomatik gösterme | Sıradaki aşama |
| 4. Son kontroller ve raporlama | Terminal ve arayüz sonuçlarını karşılaştırma, hatalı girdileri ve yeniden analizi sınama, raporu ve belgeleri tamamlama | Planlandı |

### 1. aşama — SSH log okuyucu ve şüpheli giriş tespiti

İlk olarak [Python alıştırmalarımda](https://github.com/AylinOZEN/python-alistirmalar) örnek dosyaları satır satır okuma, metni alanlara ayırma ve başarısız girişleri sayma üzerinde çalıştım. Ardından Kali Linux ortamında oluşturulan SSH kayıtlarını inceleyerek bu işlemleri gerçek günlük biçimine uyarladım.

- `log_okuyucu.py` içinde `Accepted password` ve `Failed password` içeren kayıtları ayırdım.
- Her kayıttan tarih, saat, kullanıcı adı, kaynak IP adresi ve giriş sonucunu çıkardım.
- Başarılı ve başarısız girişleri ayrı ayrı saydım. Başarısız denemelerin zamanlarını IP adresine göre gruplandırdım.
- Dosyanın bulunamaması, geçersiz süre veya eşik girilmesi ve bazı satırların ayrıştırılamaması için kontroller ekledim.
- CustomTkinter ile masaüstü penceresini, dosya seçme alanını, süre ve eşik ayarlarını ve dört özet kartını oluşturdum.

### 2. aşama — Giriş kayıtları ve sonuç ekranı

- **Giriş Kayıtları:** Kayıtları günlerine göre gruplandırdım. Her tarih başlığının altında saat, kullanıcı, IP adresi ve sonuç sütunları yer alıyor.
- **Filtreler:** Tümü, Başarılı ve Başarısız seçeneklerini ekledim. Fare tekerleğiyle kaydırmayı ve filtre değiştiğinde listenin başa dönmesini sağladım.
- **Şüpheli Giriş Denemeleri:** İşaretlenen IP adresi, deneme sayısı, aralık başlangıcı ve aralık bitişi için ayrı bir tablo hazırladım.
- **Tespit Nedeni:** Bir IP adresinin neden işaretlendiğini açıklayacak alanı ve yalnızca şüpheli kayıt bulunduğunda gösterilecek inceleme notunu hazırladım.
- **Durum göstergesi:** İşleme göre yazıyı ve simgenin rengini değiştiren bir fonksiyon ekledim.

Arayüzü farklı tarihlere ait kurgusal kayıtlarla hem normal hem de büyütülmüş pencerede kontrol ettim. Filtre ve kaydırma denemelerinin ardından geçici kayıtları ve sabit tespit açıklamasını kaldırdım.

### 3. aşama — Analiz sonuçlarının arayüze aktarılması

Kullanıcı bir dosya seçip **Analiz Et** düğmesine bastığında, arayüzdeki değerler `log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi)` fonksiyonuna iletilecek. Fonksiyonun döndürdüğü kayıtlar ve sayılarla iki tablo, dört özet kartı, tespit nedeni ve durum göstergesi güncellenecek.

### 4. aşama — Doğrulama ve raporlama

Aynı dosya ve ayarlarla terminal ve arayüz sonuçlarını karşılaştıracağım. Boş dosya, hatalı kayıt, geçersiz ayar ve art arda farklı dosyaların analiz edilmesi gibi durumları kontrol edeceğim. Temel kontroller tamamlanırsa şüpheli girişlerin CSV olarak dışa aktarılmasını da değerlendireceğim.

## Bir IP adresi nasıl işaretleniyor?

Okuyucu, her IP adresinin başarısız girişlerini zamana göre sıralar. Her başarısız girişten itibaren seçilen süre içinde kaç başarısız deneme olduğunu sayar. Başlangıç ve bitiş anları sayıma dahildir. Eşiğe ulaşan ilk aralık kaydedilir; aynı IP adresi sonuçlara yalnızca bir kez eklenir.

Örneğin `ornek_ssh.log` dosyasında `192.0.2.10` adresinden **14:00:00, 14:02:00, 14:04:20, 14:04:40 ve 14:05:00** saatlerinde beş başarısız giriş yapılmıştır. Son deneme tam beşinci dakikadadır. Kullanıcı adları değişse de kaynak IP adresi aynı olduğu için bu denemeler birlikte sayılır.

| Süre | Eşik | Toplam kayıt | Başarılı | Başarısız | İşaretlenen IP |
| --- | --- | --- | --- | --- | --- |
| 5 dakika | 5 | 12 | 5 | 7 | 1 (`192.0.2.10`) |
| 5 dakika | 6 | 12 | 5 | 7 | 0 |
| 4 dakika | 5 | 12 | 5 | 7 | 0 |

Bu sonuçlar terminalde kullanılan örnek dosyaya aittir. Süre veya eşik değiştiğinde dosyadaki kayıt sayıları aynı kalır; hangi adreslerin işaretlendiği değişebilir.

> Bir IP adresinin işaretlenmesi, ilgili kayıtların incelenmesi gerektiğini gösterir. Tek başına saldırı kanıtı değildir.

## Kurulum ve çalıştırma

Windows’ta Python 3 ve Tkinter bulunan bir ortamda proje klasörünü açın. Komutları bu klasörde çalıştırın.

**1. Örnek SSH dosyasını terminalde analiz etmek için:**

```powershell
python log_okuyucu.py
```

Okuyucu varsayılan olarak `ornek_ssh.log` dosyasını 5 dakika ve 5 başarısız deneme eşiğiyle inceler. Bu işlem için ek paket gerekmez.

**2. Masaüstü arayüzünü açmak için:**

```powershell
python -m pip install -r requirements.txt
python arayuz.py
```

Paketler kurulduktan sonra yalnızca ikinci komutu çalıştırmanız yeterlidir. `kalkan.png` dosyası, `arayuz.py` ile aynı klasörde bulunmalıdır.

## Proje dosyaları

| Dosya | Görevi |
| --- | --- |
| [log_okuyucu.py](./log_okuyucu.py) | SSH kayıtlarını ayrıştırır ve şüpheli girişleri belirler. |
| [arayuz.py](./arayuz.py) | Masaüstü penceresini, tabloları, filtreleri ve durum alanını oluşturur. |
| [ornek_ssh.log](./ornek_ssh.log) | Terminalde denemek için 12 kurgusal SSH kaydı içerir. |
| [kalkan.png](./kalkan.png) | Uygulamanın başlığında kullanılan kalkan görselidir. |
| [requirements.txt](./requirements.txt) | CustomTkinter ve Pillow bağımlılıklarını listeler. |
| [arayuz-asama-2.webp](./arayuz-asama-2.webp) | İkinci aşamanın açılış ekranını gösterir. |

## Veri gizliliği ve kapsam

Gerçek SSH günlükleri kullanıcı adları, IP adresleri ve bağlantı bilgileri içerebildiği için depoda yalnızca kurgusal örnek kayıtlar paylaşıyorum. Okuyucu, ISO biçiminde zaman damgasıyla başlayan SSH parola girişlerini inceler. Canlı ağ trafiğini izlemez ve IP adreslerini engellemez.

## Kaynaklar

- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
- [Python — datetime ve timedelta](https://docs.python.org/3/library/datetime.html)
- [Python — Tkinter](https://docs.python.org/3/library/tkinter.html)
- [CustomTkinter — Arayüz bileşenleri](https://customtkinter.tomschimansky.com/documentation/)
- [Pillow — Image modülü](https://pillow.readthedocs.io/en/stable/reference/Image.html)
- [RFC 5737 — Örneklerde kullanılan IPv4 adresleri](https://www.rfc-editor.org/rfc/rfc5737.html)