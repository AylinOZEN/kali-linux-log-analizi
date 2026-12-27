# Linux Sistemlerinde Şüpheli Giriş Denemelerinin Tespiti ve Log Analizi

Bu bitirme projesinde, Kali Linux’tan alınan SSH giriş kayıtlarını Windows’ta incelemek için Python ve CustomTkinter ile bir masaüstü uygulaması geliştirildi. Uygulama başarılı ve başarısız parola girişlerini listeler. **Aynı IP adresinden gelen başarısız denemeler, seçilen süre içinde belirlenen eşiğe ulaşırsa** uygulama o adresi işaretler. İşaretlenen adresleri ve her adresin hangi zaman aralığında eşiğe ulaştığını CSV dosyasına kaydedebilirsiniz.

[Windows’ta kurulum](#kurulum-ve-çalıştırma--windows) · [İlk analiz](#kullanım) · [CSV’ye aktarma](#csv-raporu) · [Örnek sonuçlar](#örnek-ssh-dosyası-ve-beklenen-sonuçlar) · [Geliştirme aşamaları](#geliştirme-aşamaları)

## 4. ve son aşama — Proje tamamlandı

Bitirme projesinin son aşamasında **CSV'ye Aktar** düğmesi eklendi ve arayüz kontrolleri tamamlandı. Şüpheli IP tablosu birden fazla sayfaya yayılsa bile işaretlenen tüm adresleri ve analiz özetini tek dosyaya kaydedebilirsiniz.

Örneğin `ornek_ssh.log` dosyasında **5 dakika ve 3 deneme** ayarıyla 4 IP işaretlenir. İlk sayfada 3, ikinci sayfada 1 IP görünür. Hangi sayfadan kaydederseniz kaydedin CSV’de 4 adres de yer alır.

## Son aşamada yapılanlar

### `arayuz.py` — Filtreler ve dışa aktarma

| Konu | 3. aşama | 4. ve son aşama |
| --- | --- | --- |
| Analiz sonuçları | İşaretlenen IP adresleri arayüzde inceleniyordu. | Alt şeridin sağındaki **CSV'ye Aktar** düğmesiyle sonuçlar kaydedilebiliyor. |
| Sayfalama | Şüpheli giriş tablosunda en fazla üç adres gösteriliyordu. | Sayfa düzeni korundu. Dışa aktarma işlemi tüm sayfalardaki adresleri kapsıyor. |
| Ayar değişikliği | Süre veya eşik değişince önceki şüpheli IP listesi temizleniyordu. | Eski sonuçların kaydedilmesini önlemek için aktarım da devre dışı kalıyor. |
| Filtre geçişleri | Aşağı kaydırılmış bir liste, filtre değişirken kısa süreliğine eski konumunda görünebiliyordu. | Liste yenilenirken kaydırma konumu ekran güncellenmeden önce başa alınıyor. |

### `csv_aktar.py` — CSV dosyasının oluşturulması

- Dosya adını ve kayıt konumunu kullanıcı seçer. Uygulama varsayılan olarak `supheli_ipler.csv` adını önerir.
- Her işaretlenen IP için **IP Adresi**, **Deneme Sayısı**, **Aralık Başlangıcı** ve **Aralık Bitişi** tek satırda yer alır.
- Analiz durumu, süre, deneme eşiği ve sayılamayan satırların toplamı tablonun altındaki **DOSYA ÖZETİ** bölümüne bir kez yazılır.
- Kullanıcı adları, ham SSH satırları ve kaynak dosyanın yolu rapora eklenmez. Ayrıntılı uyarılara uygulamadaki **Kayıtları incele** düğmesinden ulaşılır.

<details>
<summary>Kayıt sırasında hangi kontroller yapılıyor?</summary>

- `csv_aktar()` kayıt penceresini açar. İşlem iptal edilirse dosya oluşturmaz. Farklı bir uzantı girilirse uyarı gösterir. Analiz edilen dosyanın üzerine yazılmasını önler.
- `supheli_csv_yaz()` verileri önce seçilen klasörde geçici bir dosyaya yazar. Yazma işlemi tamamlanıp dosya kapandıktan sonra hedef dosyayı oluşturur veya günceller.
- Kayıt başarılı olduğunda uygulama dosya adını ve kaydedilen IP sayısını gösterir. Yazma izni yoksa veya dosya başka bir programda açıksa kullanıcıya dosyayı kapatması ya da farklı bir konum seçmesi önerilir.
- CSV yazmak için Python’un standart `csv`, `tempfile` ve `pathlib` modülleri kullanılır. Bu özellik için ek paket kurulmaz.

</details>

## Uygulama arayüzü

### SSH girişlerinin analizi ve CSV düğmesi

![34 girişten 12 başarılı, 22 başarısız ve 4 işaretlenen IP ile sağ alttaki CSV'ye Aktar düğmesi](./arayuz_asama_4.png)

*Örnek dosya 5 dakika ve 3 deneme eşiğiyle incelendi. İlk sayfada üç IP görünüyor. Dördüncü IP adresi ikinci sayfada yer alıyor.*

### Kısmi analiz ve ikinci sayfadaki sonuçlar

![Kısmi analiz ekranında sayılan 29 giriş, işaretlenen 5 IP, ikinci sayfadaki 2 adres ve Kayıtları incele (5) düğmesi](./kismi_analiz_asama_4.png)

*`03_karisik.log` dosyasında 1 başarılı ve 28 başarısız giriş sayıldı. İşaretlenen 5 adresin son ikisi ikinci sayfada görünüyor. Ekranın altındaki açıklama 4 satırın sayılamadığını bildiriyor.*

### Aynı analizin Excel’de açılan CSV raporu

![Excel’de beş IP adresi ve dosya özetinde Kısmi analiz, 5 dakika, 3 deneme ve sayılamayan 4 satır](./csv_dosya_ozeti.png)

*İki sayfadaki beş adres tek tabloda listeleniyor. Son satırdaki 4, dosyanın tamamında sayılamayan satır sayısıdır.*

<details>
<summary>3. aşama — Analiz, filtreleme ve kayıt inceleme ekranlarını göster</summary>

### SSH girişlerinin analizi

![34 giriş kaydının özeti ve işaretlenen üç IP adresinin zaman aralıkları](./arayuz_asama_3.png)

*5 dakika ve 5 deneme eşiğiyle yapılan analizde 12 başarılı, 22 başarısız giriş ve 3 farklı şüpheli IP adresi belirlendi.*

### Kısmi analiz ve çoklu IP tespiti

![Başarısız giriş filtresi, işaretlenen 7 IP adresi ve şüpheli giriş tablosunun ilk sayfası](./kismi_analiz.png)

*`06_coklu_ip.log` dosyasındaki 100 satırın 95’i sayıldı. Beş satır değerlendirilemediği için durum göstergesinde “Kısmi analiz” yazıyor. İşaretlenen 7 IP adresi üç sayfada listeleniyor.*

### İnceleme gerektiren kayıtlar

![Kayıt inceleme penceresinde sayılamayan beş satır, hata nedenleri ve özgün log metinleri](./kayit_inceleme.png)

*Dosyanın 5. satırındaki 31 Kasım geçerli bir tarih olmadığı için bu deneme sayılmadı. İnceleme penceresinde satır numarası, hata nedeni ve kayıt metni birlikte gösteriliyor.*

</details>

<details>
<summary>2. aşama — Analiz öncesi arayüzü göster</summary>

![Linux Log Analizi uygulamasının ikinci aşamadaki açılış ekranı](./arayuz-asama-2.webp)

*Uygulama açıldığında sayaçlar sıfırdır. Tablolar boştur ve durum göstergesinde “Analiz bekleniyor” yazar.*

</details>

## Desteklenen SSH kayıtları

Uygulama UTF-8 metin dosyalarında `sshd`, `sshd-session` veya `sshd-auth` tarafından kaydedilen parola girişlerini inceler. Satırın başında tarih ve saat birlikte bulunmalıdır. Örnek kayıt:

```text
2026-11-19T14:00:00+0300 ornek-kali sshd[4101]: Failed password for demo01 from 192.0.2.10 port 51001 ssh2
```

Bu satır, 19 Kasım 2026 saat 14.00’te `192.0.2.10` adresinden `demo01` kullanıcısı için yapılan bir başarısız giriş denemesidir.

| Kayıt türü | Giriş sonucu | Analizdeki yeri |
| --- | --- | --- |
| `Accepted password` | Başarılı | Başarılı giriş sayısına eklenir. |
| `Failed password` | Başarısız | Başarısız giriş sayısına ve ilgili IP adresinin deneme geçmişine eklenir. |

Kaynak adresin geçerli bir IPv4 veya IPv6 adresi olup olmadığı kontrol edilir. `Failed password for invalid user` biçimindeki başarısız denemeler de desteklenir. Anahtarla girişler, bağlantı açma ve kapatma mesajları, başka servislere ait satırlar parola denemesi olarak sayılmaz. `Nov 19 14:00:00` gibi yıl içermeyen tarih biçimleri desteklenmez.

### Eksik ve hatalı kayıtlar

- **Uyarıyla sayılan kayıt:** Yalnızca kullanıcı adı eksikse ve diğer bilgiler geçerliyse kullanıcı adı **Bilinmiyor** olarak gösterilir. Başarısız bir denemeyse ilgili IP adresinin hesabına katılır.
- **Sayılamayan kayıt:** Geçersiz tarih veya IP adresi, eksik `from` alanı ya da anlaşılamayan giriş sonucu gibi nedenlerle değerlendirilemeyen satırlar sayaçlara ve eşik hesabına katılmaz.
- **Saat dilimi:** Girişlerin hiçbirinde saat dilimi yoksa dosyadaki yerel saatler uyarıyla kullanılır. Saat dilimi olan ve olmayan girişler birlikte bulunursa saat dilimi eksik olanlar karşılaştırmaya alınmaz.

**Kayıtları incele** düğmesi yalnızca uyarı varsa görünür. Parantez içindeki sayı uyarı verilen satır sayısıdır. Her satır için dosyadaki sıra numarası, **Sayıldı** veya **Sayılamadı** bilgisi, uyarı nedeni ve dosyadan okunan metin gösterilir. Pencereyi **Kapat** düğmesiyle veya **Esc** tuşuyla kapatabilirsiniz.

SSH girişine ait olduğu anlaşılamayacak kadar bozulmuş satırlar uyarı listesine girmeyebilir. Uygulama kayıp bilgileri tahmin etmez.

## Kurulum ve çalıştırma — Windows

### 3. aşamadan güncelliyorsanız

Uygulamayı kapatın. Güncel `arayuz.py` ile yeni `csv_aktar.py` dosyasını, mevcut `log_okuyucu.py` dosyasının bulunduğu proje klasörüne koyun. Proje klasörü ve Python ortamı aynıysa masaüstünüzdeki **Linux Log Analizi** kısayolunu kullanmaya devam edebilirsiniz. Uygulamayı yeniden açtığınızda sağ altta **CSV'ye Aktar** düğmesini görmelisiniz.

Paketler zaten kuruluysa doğrudan [ilk analize](#kullanım) geçebilirsiniz.

### İlk kez kuruyorsanız

Windows’ta örnek dosyayı incelemek için Kali Linux kurmanız, SSH sunucusu çalıştırmanız veya VS Code açmanız gerekmez.

1. **Python’u kontrol edin.** Tkinter desteği olan Python 3.11 veya üzeri önerilir. Python kurulu değilse [Windows için Python](https://www.python.org/downloads/windows/) sayfasından kurun.
2. **Projeyi indirin.** [GitHub deposunda](https://github.com/AylinOZEN/kali-linux-log-analizi) **Code → Download ZIP** seçeneğini kullanın. ZIP dosyasını, projeyi saklayacağınız klasöre çıkarın.
3. **Proje klasörünü açın.** `arayuz.py`, `log_okuyucu.py`, `csv_aktar.py`, `kisayol_olustur.py`, `kalkan.png` ve `requirements.txt` aynı klasörde olmalıdır. İlk deneme için `ornek_ssh.log` dosyasını da burada bulabilirsiniz.
4. **PowerShell’i bu klasörde açın.** Dosya Gezgini’nin adres çubuğuna `powershell` yazıp Enter’a basın.
5. **Kurulumu tamamlayın.** CustomTkinter ve Pillow’u kurmak, ardından masaüstü kısayolunu oluşturmak için bu iki komutu aynı pencerede sırayla bir kez çalıştırın:

```powershell
python -m pip install -r requirements.txt
python kisayol_olustur.py
```

**Kısayol hazır** mesajı geldiğinde PowerShell’i kapatın. Masaüstündeki **Linux Log Analizi** simgesine çift tıklayın. İlk açılışta tablolar boş, sayaçlar sıfır olmalı ve sağ altta **Analiz bekleniyor** yazmalıdır.

Kısayol, proje klasörünün bilgisayarınızdaki konumuna bağlıdır. Bu yüzden depoda her bilgisayarda ayrı oluşturulan `.lnk` dosyası yerine `kisayol_olustur.py` bulunur.

<details>
<summary>Kurulumda veya sürüm güncellemesinde sorun yaşarsanız</summary>

| Karşılaştığınız durum | Yapılacak işlem |
| --- | --- |
| `python` komutu tanınmıyor. | `py --version` çalışıyorsa iki kurulum komutunda da `python` yerine `py` kullanın. İkisi de çalışmıyorsa Python kurulumunu kontrol edin. |
| `requirements.txt` bulunamadı. | ZIP’i çıkardığınızdan ve PowerShell’i dosyaların bulunduğu klasörde açtığınızdan emin olun. |
| `customtkinter` veya `PIL` bulunamadı. | İki komutu aynı Python ortamında sırayla çalıştırın. `PIL` modülü Pillow paketiyle gelir. |
| `No module named 'csv_aktar'` hatası alıyorum. | `csv_aktar.py` dosyasını güncel `arayuz.py` ile aynı klasöre koyun. Bu dosya projeye aittir, pip ile kurulmaz. |
| **CSV Kaydedilemedi** mesajı çıkıyor. | Excel’de açık olan CSV’yi kapatıp tekrar deneyin. Gerekirse yazma izniniz olan farklı bir klasör seçin ve boş alanı kontrol edin. |
| Kısayol eski klasörü açıyor. | Eski kısayolun adını değiştirin ve yeni proje klasöründe `python kisayol_olustur.py` komutunu çalıştırın. |
| `inceleme_kayitlari` parametresi tanınmıyor. | İkinci aşamadan geçerken `arayuz.py` ve `log_okuyucu.py` dosyalarını birlikte güncelleyin. |

</details>

<details>
<summary>Alternatif: Arayüzü veya yalnızca log okuyucuyu terminalden çalıştırma</summary>

**Masaüstü arayüzü:** Paketleri kurduktan sonra proje klasöründe aşağıdaki komutu çalıştırabilirsiniz.

```powershell
python arayuz.py
```

**Yalnızca log okuyucu:** Python’un standart kütüphanesi yeterlidir. Örnek dosyayı 5 dakika ve 5 deneme eşiğiyle incelemek için:

```powershell
python log_okuyucu.py
```

Farklı bir dosya için adını veya yolunu komutun sonuna ekleyin. Örneğin proje klasöründe `kontrol.txt` varsa:

```powershell
python log_okuyucu.py "kontrol.txt"
```

Okuyucu girişleri, sayaçları, işaretlenen IP adreslerini ve varsa satır uyarılarını terminalde gösterir.

</details>

## Kullanım

1. **Dosya Seç** düğmesine basın ve proje klasöründeki `ornek_ssh.log` dosyasını seçin. Sağ altta **Dosya seçildi** yazısını göreceksiniz. Kendi `.log` veya `.txt` dosyanızın yolunu elle de girebilirsiniz.
2. **Zaman aralığı (dk)** alanını **5**, **Deneme eşiği** alanını **5** olarak bırakın. İki alan da sıfırdan büyük tam sayı kabul eder.
3. **Analiz Et** düğmesine basın. **Analiz tamamlandı** yazısını gördüğünüzde 34 kayıtlı örnekte **12 başarılı**, **22 başarısız** giriş ve **3 işaretlenen IP** görmelisiniz.
4. **Tümü**, **Başarılı** ve **Başarısız** filtreleri arasında geçiş yapın. Her seçimde liste başa döner. **Başarısız** filtresi yalnızca başarısız denemeleri gösterir. Özet kartları ve şüpheli IP tablosu, dosyanın tamamındaki sayılabilen kayıtlara göre hesaplandığı için değişmez.
5. **Şüpheli Giriş Denemeleri** tablosunda IP adresini, deneme sayısını, aralık başlangıcını ve bitişini inceleyin. **Tespit Nedeni** alanından hangi koşulun sağlandığını kontrol edin. Uyarı varsa **Kayıtları incele** düğmesine basın.
6. Deneme eşiğini **3** yapın. **Ayarlar değişti** yazınca tekrar **Analiz Et** düğmesine basın. Bu kez 4 IP işaretlenir. **Sonraki** ile ikinci sayfaya geçin. Son adres `192.0.2.90` olmalıdır.
7. **CSV'ye Aktar** düğmesiyle dosyayı kaydedin. [CSV raporunda](#csv-raporu) dört adresi ve dosya özetini kontrol edin.
8. Deneme eşiğini **6** yapıp yeniden analiz edin. Bu kez **0 IP** işaretlenir. Giriş sayıları değişmez, şüpheli IP tablosu boşalır ve dışa aktarma düğmesi pasif kalır.

**Dosya yolunu değiştirirseniz** önceki dosyanın kayıtları, sayaçları ve uyarıları temizlenir. **Yalnızca süreyi veya eşiği değiştirirseniz** giriş kayıtları ve satır uyarıları korunur. Yeni analiz yapılana kadar eski şüpheli IP listesi kaldırılır ve **İşaretlenen IP** kartı boş kalır. Boş kart, henüz yeni bir sonuç hesaplanmadığını gösterir.

### Durum göstergesi nasıl okunur?

| Durum | Anlamı ve sonraki adım |
| --- | --- |
| **Analiz bekleniyor** | Bir dosya seçin veya dosya yolunu girin. |
| **Dosya seçildi** | Süreyi ve eşiği kontrol edip **Analiz Et** düğmesine basın. |
| **Analiz ediliyor...** | Kayıtlar inceleniyor. Sonuçların ekranda görünmesini bekleyin. |
| **Ayarlar değişti** | Yeni süre veya eşikle sonuç almak için analizi tekrarlayın. |
| **Analiz tamamlandı** | Desteklenen girişler uyarısız sayıldı. İşaretlenen IP sayısı sıfır da olabilir. |
| **İnceleme gerekli** | Uyarı verilen girişlerin tamamı sayıldı. Eksik kullanıcı adı gibi ayrıntıları kontrol edin. |
| **Kısmi analiz** | Bazı girişler sayılamadı. Sonuç yalnızca sayılabilen girişlere dayanır. **Kayıtları incele** penceresini açın. |
| **Analiz edilemedi** | Olası SSH girişleri bulundu ancak hiçbiri sayılamadı. Satırların neden dışarıda kaldığını kontrol edin. |
| **Kayıt bulunamadı** | Dosyada desteklenen bir SSH parola girişi bulunamadı. Doğru dosyayı ve kayıt biçimini kontrol edin. |
| **Geçersiz değer** | Geçerli bir dosya yolu ve pozitif tam sayı değerleri girin. |
| **Dosya okunamadı** | Dosyanın hâlâ aynı konumda olduğunu ve okunabildiğini kontrol edin. |

## CSV raporu

1. Analiz bittikten sonra **İşaretlenen IP** kartını kontrol edin. En az bir IP varsa sağ alttaki **CSV'ye Aktar** düğmesi kullanılabilir.
2. Düğmeye basın. Dosyanın kaydedileceği klasörü seçin ve önerilen adı kullanın veya sonu `.csv` ile biten bir ad girin.
3. **Kaydet** düğmesine basın. **CSV kaydedildi** mesajındaki IP sayısını **İşaretlenen IP** kartıyla karşılaştırın.
4. Dosyayı seçtiğiniz klasörden açın. Excel’de tüm bilgiler tek sütunda görünürse **Veri → Metinden/CSV’den** yoluyla dosyayı içe aktarın. Kodlama olarak **UTF-8**, ayırıcı olarak **noktalı virgül (;)** seçin.

**Hangi kayıtlar aktarılır?** Rapor, son analizde işaretlenen her IP adresi için bir satır içerir. Giriş tablosunda **Başarılı** filtresini seçmeniz veya şüpheli IP tablosunda başka bir sayfaya geçmeniz raporun içeriğini değiştirmez. Tarih ve saatler, kaynak kayıtta varsa saat dilimiyle birlikte yazılır.

**Deneme Sayısı neyi gösterir?** Eşiğe ulaşan ilk zaman aralığındaki tüm başarısız denemeleri gösterir. Örneğin eşik 3 olsa da bu aralıkta 7 başarısız deneme varsa CSV’ye 7 yazılır. Aynı IP başka bir aralıkta tekrar eşiğe ulaşsa bile ikinci bir satır oluşturulmaz.

**Düğme neden pasif?** Analiz yapılmadıysa, işaretlenen IP yoksa veya dosya, süre ya da eşik değiştiyse aktarılabilecek güncel bir sonuç yoktur. Ayarları değiştirdikten sonra **Analiz Et** düğmesine yeniden basın.

### Dosya özeti nasıl okunur?

[03_karisik.log](./test_dosyalari/03_karisik.log) dosyasını **5 dakika ve 3 deneme** ile analiz ettiğinizde CSV’nin son bölümü şöyle görünür:

| Analiz Durumu | Zaman Aralığı (dk) | Deneme Eşiği | Dosyada Sayılamayan Toplam Satır |
| --- | ---: | ---: | ---: |
| Kısmi analiz | 5 | 3 | 4 |

**“Kayıtları incele (5)” yazarken neden CSV’de 4 görünüyor?** Beş uyarının birinde kullanıcı adı eksiktir. IP, zaman ve giriş sonucu okunabildiği için bu kayıt **Bilinmiyor** adıyla sayılır. Diğer dört satır sayılamaz. Bu yüzden raporda dosya genelinde **4** yazılır. Bu sayı hiçbir IP adresine ayrı ayrı atanmaz.

<details>
<summary>CSV biçimi ve Excel’de açma</summary>

CSV bir metin dosyasıdır. Uygulama alanları noktalı virgülle ayırır ve Türkçe karakterler için dosyayı `utf-8-sig` kodlamasıyla kaydeder. IP tablosuyla **DOSYA ÖZETİ** arasında bir boş satır bulunur.

Excel’de tarihler tam görünmüyorsa sütunları genişletin. Dosyayı başka bir programla okuyacaksanız ilk boş satıra kadar olan bölüm IP tablosu, sonraki bölüm dosya özetidir.

</details>

## Örnek SSH dosyası ve beklenen sonuçlar

Depodaki [ornek_ssh.log](./ornek_ssh.log) dosyası farklı günlere ait **34 kurgusal giriş** içerir. Aynı dosyayı farklı deneme eşikleriyle inceleyerek aşağıdaki sonuçları karşılaştırabilirsiniz.

| Süre | Eşik | Toplam | Başarılı | Başarısız | İşaretlenen IP |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 dakika | 5 | 34 | 12 | 22 | 3 |
| 5 dakika | 3 | 34 | 12 | 22 | 4 |
| 5 dakika | 6 | 34 | 12 | 22 | 0 |

Eşik 5 iken `192.0.2.10`, `192.0.2.70` ve `192.0.2.90` işaretlenir. Eşiği 3’e indirdiğinizde beş dakika içinde dört başarısız denemesi olan `192.0.2.80` de listeye eklenir.

19 Kasım’da `192.0.2.10` adresinden yapılan ilk başarısız girişin saati `14:00:00`, beşinci girişin saati `14:05:00` olarak kaydedildi. **Aralığın bitiş anı da sayıma dahil olduğu için** beşinci denemeyle birlikte eşiğe ulaşılır. Eşik 6’ya çıkarıldığında giriş sayıları değişmez, şüpheli IP tablosu boş kalır ve inceleme notu gizlenir.

## Kapsam ve sonuçların yorumlanması

- **Başarısız** kartı başarısız girişlerin toplamını, **İşaretlenen IP** kartı ise seçilen süre içinde eşiğe ulaşan farklı adreslerin sayısını gösterir. Aynı IP adresinden farklı kullanıcı adlarıyla yapılan başarısız denemeler birlikte sayılır.
- Her IP adresinin başarısız girişleri zamana göre sıralanır. Her denemeden başlayarak seçilen süre içindeki başarısız girişler sayılır. Eşiği karşılayan ilk aralık kaydedilir ve aynı adres ikinci kez listelenmez.
- **Aralık Bitişi**, başlangıç saatine seçilen sürenin eklenmesiyle hesaplanır. Son deneme bu saatten önce gerçekleşmiş olabilir.
- Bazı girişler sayılamadığında **Toplam kayıt** yerine **Sayılan kayıt** yazılır. Örneğin aynı IP adresinin beş denemesinden birinde tarih bozuksa yalnızca dört deneme sayılır. Eşik beş olduğunda bu adres işaretlenmez. **Kısmi analiz** durumunda işaretlenen IP sayısı bu nedenle eksik olabilir.
- Uygulama seçilen dosyayı inceler. Canlı ağ trafiğini izlemez ve IP adreslerini engellemez. Örnek dosyalarda ve ekran görüntülerinde yalnızca kurgusal veriler kullanılmıştır. Gerçek SSH günlükleri paylaşılmaz.

> Bir IP adresinin işaretlenmesi, ilgili girişlerin incelenmesi gerektiğini gösterir. Tek başına saldırı kanıtı değildir.

## Kontrol edilen durumlar

### CSV aktarımı için örnek kontroller

| Dosya ve ayarlar | Uygulamada beklenen sonuç | CSV’de beklenen sonuç |
| --- | --- | --- |
| `ornek_ssh.log` · 5 dk / 3 deneme | İkinci sayfada 1 IP, toplamda 4 IP | 4 IP, **Analiz tamamlandı**, 0 sayılamayan satır |
| `ornek_ssh.log` · 5 dk / 6 deneme | 0 işaretlenen IP | Aktarım pasif |
| `02_kullanici_eksik.log` · 5 dk / 5 deneme | 4 işaretlenen IP, 1 kayıt uyarıyla sayılır | 4 IP, **İnceleme gerekli**, 0 sayılamayan satır |
| `03_karisik.log` · 5 dk / 3 deneme | 5 işaretlenen IP, 5 uyarı | 5 IP, **Kısmi analiz**, 4 sayılamayan satır |
| `04_sayilamayan.log` · 5 dk / 3 deneme | **Analiz edilemedi** | Aktarım pasif |
| `05_ssh_yok.log` · 5 dk / 3 deneme | **Kayıt bulunamadı** | Aktarım pasif |

Bu dosyalarla deneme yaparken yeni bir dosya seçtiğinizde önceki sonuçların temizlendiğini kontrol edebilirsiniz. Süreyi veya eşiği değiştirdiğinizde ise **Analiz Et** düğmesine yeniden basana kadar önceki IP listesi kaydedilemez.

<details>
<summary>Dört satırlık deneme: Geçersiz IP, eksik kullanıcı ve başka bir servis</summary>

Aşağıdaki kurgusal satırları UTF-8 biçiminde `kontrol.txt` adıyla kaydedin. Uygulamada bu dosyayı seçin, süreyi **5 dakika**, eşiği **2 deneme** yapın ve **Analiz Et** düğmesine basın.

```text
2026-11-19T14:00:00+0300 ornek-kali sshd[4101]: Failed password for demo01 from 192.0.2.10 port 51001 ssh2
2026-11-19T14:01:00+0300 ornek-kali sshd[4102]: Failed password from 192.0.2.10 port 51002 ssh2
2026-11-19T14:02:00+0300 ornek-kali sshd[4103]: Failed password for demo03 from 192.0.2.999 port 51003 ssh2
2026-11-19T14:03:00+0300 ornek-kali web[4104]: Failed password for demo04 from 192.0.2.10 port 51004 ssh2
```

| Satır | Okuyucunun kararı |
| --- | --- |
| 1 | Geçerli başarısız giriş olarak sayılır. |
| 2 | Kullanıcı adı eksiktir. **Bilinmiyor** adıyla sayılır ve uyarı verilir. |
| 3 | `192.0.2.999` geçerli bir IP adresi değildir. Satır sayılmaz ve incelemeye ayrılır. |
| 4 | Kayıt `web` servisine aittir. SSH denemesi olmadığı için sayılmaz ve uyarı listesine girmez. |

**Beklenen sonuç:** 2 sayılan giriş, 0 başarılı, 2 başarısız, 1 işaretlenen IP (`192.0.2.10`). Sağ altta **Kısmi analiz** ve **Kayıtları incele (2)** görünür. Penceredeki iki uyarıdan yalnızca biri sayılamayan bir satıra aittir.

</details>

<details>
<summary>Geliştirme sırasında denenen yedi dosyanın sonuçları</summary>

Aşağıdaki sonuçlar **5 dakika ve 5 deneme** ayarıyla elde edildi. İlk satır projenin örnek dosyasına, diğer satırlar geliştirme sırasında kullanılan [kurgusal test dosyalarına](./test_dosyalari/) aittir.

| Test dosyası | Başarılı | Başarısız | İşaretlenen IP | Uyarı | Durum |
| --- | ---: | ---: | ---: | ---: | --- |
| `ornek_ssh.log` | 12 | 22 | 3 | 0 | Analiz tamamlandı |
| `01_tarih_bozuk.log` | 0 | 15 | 2 | 1 | Kısmi analiz |
| `02_kullanici_eksik.log` | 0 | 23 | 4 | 1 | İnceleme gerekli |
| `03_karisik.log` | 1 | 28 | 5 | 5 | Kısmi analiz |
| `04_sayilamayan.log` | 0 | 0 | 0 | 3 | Analiz edilemedi |
| `05_ssh_yok.log` | 0 | 0 | 0 | 0 | Kayıt bulunamadı |
| `06_coklu_ip.log` | 40 | 55 | 7 | 5 | Kısmi analiz |

**Uyarı sayısı her zaman sayılamayan satır sayısı değildir.** Örneğin `03_karisik.log` dosyasında 5 uyarının 1’i eksik kullanıcı adıyla sayılan bir girişe aittir. Diğer 4 satır hesaba katılmamıştır.

`04_sayilamayan.log` dosyasında olası SSH girişleri bulunduğu hâlde hiçbiri sayılamadığı için eşik kontrolü yapılamadı. `05_ssh_yok.log` dosyasında ise desteklenen bir SSH parola girişi bulunmadı.

`06_coklu_ip.log` dosyasında süre 5 dakikayken eşik sırasıyla **5, 6, 7 ve 8** olarak ayarlandı. İşaretlenen IP sayısı **7, 4, 2 ve 0** oldu. Süre 8 dakika ve eşik 3 olarak değiştirildiğinde 10 IP dört sayfada listelendi.

</details>

Arayüzde geçersiz dosya yolları ve ayarlar, art arda farklı dosyaların analizi, filtreleme, fare tekerleğiyle kaydırma ve sayfa geçişleri kontrol edildi. Windows masaüstü kısayoluyla açılış ve çoklu IP senaryosu da denendi.

## Dosyalar

- `log_okuyucu.py`: SSH parola girişlerini ayrıştırır, kayıtları doğrular ve eşiğe ulaşan IP adreslerini belirler.
- `arayuz.py`: Dosya seçimi, analiz ayarları, özet kartları, tablolar, filtreler, kayıt inceleme penceresi ve CSV düğmesini yönetir.
- `csv_aktar.py`: Kayıt konumunu seçtirir, işaretlenen IP adreslerini ve dosya özetini CSV’ye yazar. Kayıt sonucunu kullanıcıya bildirir.
- `kisayol_olustur.py`: Windows masaüstünde Linux Log Analizi kısayolunu oluşturur.
- `ornek_ssh.log`: Farklı tarihlere ait 34 kurgusal SSH giriş kaydını içerir.
- [test_dosyalari/](./test_dosyalari/): Geçersiz tarih, eksik kullanıcı bilgisi, bozuk kayıtlar, SSH kaydı bulunmaması ve çoklu IP tespiti gibi farklı senaryoları içeren altı kurgusal test dosyasını barındırır.
- [test_dosyalari/Beklenen_sonuclar.txt](./test_dosyalari/Beklenen_sonuclar.txt): Test dosyaları için kullanılacak analiz ayarlarını, beklenen sayaç değerlerini, işaretlenen IP sayılarını ve inceleme durumlarını açıklar.
- `kalkan.png`: Uygulamanın başlık alanında kullanılan kalkan görselidir.
- `arayuz-asama-2.webp`: İkinci aşamadaki açılış ekranını gösterir.
- `arayuz_asama_3.png`, `kismi_analiz.png` ve `kayit_inceleme.png`: Üçüncü aşamadaki analiz ve inceleme ekranlarını gösterir.
- `arayuz_asama_4.png`, `kismi_analiz_asama_4.png` ve `csv_dosya_ozeti.png`: Dördüncü aşamadaki analiz ekranlarını ve Excel’de açılan CSV çıktısını gösterir.
- `requirements.txt`: Arayüz için gereken CustomTkinter ve Pillow paketlerini listeler.
- `README.md`: Kurulum, kullanım, örnek sonuçlar ve geliştirme aşamalarını açıklar.

## Geliştirme aşamaları

1. **Log okuyucu, analiz ve temel arayüz — Tamamlandı.** SSH kayıtları ayrıştırıldı. IP ve zaman aralığına göre tespit yöntemi geliştirildi. Pencere, ayarlar ve dört özet kartı oluşturuldu.
2. **Giriş kayıtları ve sonuç ekranı — Tamamlandı.** Giriş tabloları, filtreler, tespit nedeni ve durum göstergesi hazırlandı. Arayüz kurgusal kayıtlarla denendi.
3. **SSH kayıtlarının doğrulanması ve arayüzden analiz — Tamamlandı.** Log okuyucu arayüze bağlandı. Servis, IP ve zaman kontrolleri geliştirildi. Hatalı satırların incelenmesi, otomatik sonuçlar, sayfalama ve Windows masaüstü kısayolu eklendi.
4. **Son aşama: CSV raporu ve arayüz kontrolleri — Tamamlandı.** İşaretlenen IP adreslerinin tüm sayfalardan tek dosyaya aktarılması, dosya özeti ve kayıt hatası bildirimleri eklendi. Filtre geçişleri düzenlendi. Kurgusal dosyalarda uygulama sonuçlarıyla CSV çıktıları karşılaştırıldı.

Bitirme projesi kapsamında planlanan çalışmalar bu aşamayla tamamlandı. Uygulama ileride geliştirilebilir ancak şu an için kesinleşmiş bir geliştirme planı bulunmuyor.

<details>
<summary>3. aşamada yapılan değişiklikler ve log okuyucunun çalışma biçimi</summary>

### `log_okuyucu.py` — SSH kayıtlarının okunması ve doğrulanması

| Konu | Önceki sürüm | 3. aşama |
| --- | --- | --- |
| SSH kaydını tanıma | Satırda `Accepted password` veya `Failed password` ifadesi aranıyordu. | Servis adı ve parola girişinin biçimi de kontrol ediliyor. Başka bir servisin benzer mesajı giriş sayılmıyor. |
| IP adresi | `from` sonrasındaki metin doğrudan IP adresi olarak alınıyordu. | IPv4 ve IPv6 adresleri doğrulanıyor. Geçersiz adresler işaretlenen IP listesine girmiyor. |
| Kullanıcı adı | `from` öncesindeki sözcük kullanıcı adı kabul ediliyordu. | Kullanıcı adı eksikse ve diğer bilgiler geçerliyse giriş **Bilinmiyor** adıyla sayılıyor ve uyarı veriliyor. |
| Tarih ve saat | Okunamayan tarihlerin bulunduğu satırlar atlanıyordu. | Tarih, saat ve saat dilimi kontrol ediliyor. Karşılaştırılamayan kayıtlar gerekçeleriyle gösteriliyor. |
| Hatalı satırlar | Bazı hatalar yalnızca terminalde görülebiliyordu. | Uyarı verilen satırların numarası, metni, uyarı nedeni ve sayılıp sayılmadığı arayüze aktarılıyor. |
| Deneme sayısı | Her başlangıç saati için aynı IP’nin tüm denemeleri yeniden taranıyordu. | Sıralı zaman listesinde aralığın sonu bulunuyor. Tam bitiş anındaki denemeler yine hesaba katılıyor. |

<details>
<summary>Kodda neler değişti? Fonksiyonlar ve geriye dönük uyumluluk</summary>

- `ssh_satirini_oku()` satırı ayrıştırır. `re` ile SSH servis etiketini ve mesaj yapısını, `datetime.fromisoformat()` ile zamanı, `ip_address()` ile kaynak adresini kontrol eder. Eşdeğer IPv6 yazımları aynı adres altında toplanır.
- Dosya `utf-8-sig` ile okunur. Okuyucu, tanıyabildiği SSH girişlerindeki okunamayan karakterleri incelemeye ayırır. Satır numaraları kaynak dosyadaki sırayı korur.
- `log_analiz_et(dosya_yolu, zaman_siniri_dk, deneme_esigi)` çağrısı geçerliliğini korur. Fonksiyon yine dört değer döndürür: giriş kayıtları, şüpheli IP sonuçları, başarılı giriş sayısı ve başarısız giriş sayısı.
- Arayüz, isteğe bağlı `inceleme_kayitlari` listesini de iletir. Her `IncelemeKaydi`, satır numarasını, nedeni, metni ve girişin sayılıp sayılmadığını tutar.
- `bisect_right()`, seçilen aralığın bitişinden sonraki ilk konumu bulur. Böylece her başlangıç için liste baştan sona taranmaz. Bir IP için eşiği karşılayan ilk aralık kaydedilir.
- Kayıtların terminale yazdırılması ayrı bir bölüme taşındı. Arayüz dosya okuma hatalarını yakalayıp kullanıcıya bildirir. Böylece okunamayan dosya ile giriş kaydı içermeyen dosya ayırt edilir.

</details>

### `arayuz.py` — Dosya seçimi ve sonuç ekranı

- **Dosya Seç** ve **Analiz Et** düğmeleri log okuyucuya bağlandı. Dosya yolu, süre ve eşik kontrol ediliyor. Dosya seçilmemesi, geçersiz yol ve okuma hataları için ayrı mesajlar gösteriliyor.
- Analiz başlarken önceki sonuçlar temizleniyor. Yeni tablolar hazırlanırken **Analiz ediliyor...** yazıyor. Dört özet kartı ve durum göstergesi yeni sonuçlara göre güncelleniyor. **Tespit Nedeni** alanı, hiçbir IP eşiğe ulaşmadığında, tek bir IP işaretlendiğinde ve birden fazla IP işaretlendiğinde farklı açıklamalar gösteriyor.
- Girişler tarih ve saate göre sıralanıyor. **Tümü**, **Başarılı** ve **Başarısız** filtreleri seçilen dosyadaki kayıtlarla çalışıyor. Filtre değişince liste başa dönüyor.
- **Şüpheli Giriş Denemeleri** tablosunda sayfa başına en fazla üç IP gösteriliyor. Daha fazla adres varsa **Önceki** ve **Sonraki** düğmeleri açılıyor. Tablonun altındaki inceleme notu yalnızca işaretlenen IP varsa görünüyor.
- **Kayıtları incele** penceresi eklendi. Kullanıcı bu pencerede uyarıyla sayılan ve sayılamayan satırları ayrı ayrı görebiliyor.

### `kisayol_olustur.py` — Windows masaüstü kısayolu

Kısayol oluşturma aracı, proje dosyalarını ve gerekli Python paketlerini kontrol eder. Masaüstüne **Linux Log Analizi** simgesini ekler. Bu simge, proje klasöründeki güncel `arayuz.py` dosyasını VS Code veya terminal açmadan çalıştırır.

</details>

## Kaynaklar

- [Python — Windows için kurulum dosyaları](https://www.python.org/downloads/windows/)
- [Python — re ile düzenli ifadeler](https://docs.python.org/3/library/re.html)
- [Python — bisect_right ile sıralı listede arama](https://docs.python.org/3/library/bisect.html#bisect.bisect_right)
- [Python — datetime ve timedelta](https://docs.python.org/3/library/datetime.html)
- [Python — ipaddress](https://docs.python.org/3/library/ipaddress.html)
- [Python — csv ile dosya yazma](https://docs.python.org/3/library/csv.html)
- [Python — tempfile ile geçici dosyalar](https://docs.python.org/3/library/tempfile.html)
- [Python — pathlib ile dosya yolları](https://docs.python.org/3/library/pathlib.html)
- [Python — Tkinter](https://docs.python.org/3/library/tkinter.html)
- [CustomTkinter — Arayüz bileşenleri](https://customtkinter.tomschimansky.com/documentation/)
- [Pillow — Image modülü](https://pillow.readthedocs.io/en/stable/reference/Image.html)
- [systemd — journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
- [RFC 5737 — Örneklerde kullanılan IPv4 adresleri](https://www.rfc-editor.org/rfc/rfc5737.html)
