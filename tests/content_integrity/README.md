# WEB-030 — Blog içerik bütünlüğü

Depo kökünde Python 3 standart kütüphanesiyle çalıştırın.

```sh
python3 -B tests/content_integrity/check.py
python3 -B -m unittest discover -s tests/content_integrity -v
```

İlk komut mevcut dosyaları salt okunur denetler. Başarıda 0, içerik,
seçim veya referans hatasında 1 döndürür. Hata çıktısında dosya ve değişen
alanı ya da seçim hatasını inceleyin. İkinci komut geçici kopyalarda gerçek
komut satırı çıkış kodlarını ve referansın değişmediğini sınar. Başka bir
kopyayı denetlemek için denetleyiciye `--root DİZİN --baseline DOSYA` verilebilir.

Test paketi yerel Git geçmişindeki aşağıda belirtilen commit’e ihtiyaç duyar.
Sığ klonlarda commit eksikse test kurulumu hata verir. Git yalnızca test
girdilerini okumak için kullanılır. İlk komut Git gerektirmez ve güncel
siteyi doğrular. İkinci komut HTML ve PDF girdilerini sabit commit’ten
geçici dizine alır. Her test kendi kopyasını kullanır. Böylece mutasyonlar
güncel sayfaların girintisine, etiket düzenine veya data-card yazımına bağlı
kalmaz. İki komutu da çalıştırın.

## Referans ve kapsam

`baseline.json` oluşturulurken `556adb1523bd58b76022375fef1efa51952173ab`
commit'indeki blog.html, blog/*.html ve assets/pdfs/*.pdf dosyaları
`git show` ile geçici bir dizine çıkarıldı. Bu dizinin `check.snapshot`
sonucu çalışma ağacıyla karşılaştırıldı ve bir kez kaydedildi. Denetleyici
referansı oluşturmaz veya güncellemez. Beklenmeyen farkta özgün kaynakları
ve manifesti teknik liderle inceleyin. Referans değişiklikleri için açık
onay gerekir. Blog HTML çalışmalarından önce manuel inceleme ve onay alın.
CI entegrasyonu WEB-010 kapsamındadır.

- 14 HTML yolu ile blog.html içindeki tek #blog-grid altında bulunan
  article[data-card] kartları birebir eşleşir. data-card anahtarının varlığı
  yeterlidir. Her kartta blog/ ile başlayan tek makale bağlantısı, tek h3
  ve data-title aranır. Kart sırası serbesttir. Kart ve sayfa başlığı ayrı
  tutulur. Örneğin “Neden küfre hayır?” ve “Neden Küfre Hayır?” korunur.
- Her sayfada html/head/title ve tek article içindeki tek h1 kontrol edilir.
  12 yazıda tek article div.content içindeki metin, alt başlıklar ve listeler
  belge sırasıyla okunur. Kategori rozetleri (span.badge), script, style,
  template, yorumlar ve alan dışındaki gezinme, tarih ve öneriler hariçtir.
  Çeviri JSON dosyaları ve JavaScript ile üretilen içerik okunmaz.
- İki PDF yazısında tüm PDF baytlarının SHA-256 özeti korunur. Tek
  object.pdf-object için application/pdf türü ve data hedefi doğrulanır.
  Her object içinde ayrı target="_blank" açma ve download indirme
  bağlantıları gerekir. Multi Robot sayfasında object dışında da doğrudan
  bir açma ve indirme çifti gerekir. Image Enhancement sayfasında dışarıda
  en az bir .i18n-link-or-pdf satırı zorunludur.
- Her dış .i18n-link-or-pdf satırında data-open-href ve data-download-href
  aynı PDF’yi göstermelidir. script.js ile uyumlu olarak ilk a.open ve
  a.download ayrı olmalı ve ilgili link_or_pdf.open_label veya
  link_or_pdf.download_label anahtarını taşımalıdır. İndirme denetiminde
  download gerekir. JS tarafından atanan href önceden varsa doğrulanır.
- Ek satırlara ve doğrudan PDF düğmelerine sayı sınırı yoktur. Dışarıdaki
  .pdf bağlantıları, download özniteliği veya open, download, primary,
  ghost sınıfları taşıyan bağlantılar PDF denetimi sayılır. Hedefler
  yüzde kodlaması çözüldükten ve # parçası çıkarıldıktan sonra özgün
  göreli yolla karşılaştırılır. Başka URL biçimleri eşdeğer sayılmaz.
- HTML karakter referansları çözülür. Blok sınırları ve br boşluk üretir.
  Satır içi biçimlendirme metni bölmez. Unicode boşluk dizileri tek boşluğa
  indirilir, uç boşluklar atılır. Harf, noktalama ve metin sırası korunur.
  HTML gövdesi için UTF-8 SHA-256 ve karakter sayısı saklanır.
- Boş, eksik veya çoklu zorunlu seçimler hatadır. Bu statik denetim tarayıcı
  görünürlüğünü, JS davranışını ve PDF görüntüleyicisini test etmez.
  Düğmelerin görsel konumu, base URL çözümü ve çalışan JS olayları
  doğrulanmaz. Özel sınıflı yeni kontroller için seçim kurallarını inceleyin.
  HTMLParser tarayıcının tüm hatalı HTML düzeltmelerini uygulamaz. DOM
  sözleşmesi veya envanter değişirse seçimleri ve test girdilerini yeniden
  inceleyin. Manifest ve kaynakların birlikte değiştirilmesine karşı bağımsız
  güvence için Git farklarını insan incelemesinden geçirin.

## WEB-031 ve sonraki yazılar

Özgün 14 kayıt değişmeden karşılaştırılır. Yeni yazılar ayrı additions.json
dosyasında kayıtlıdır. Kartın, sayfanın ve WebP dosyasının SHA-256 değerleri
ile sitemap hedefi de denetlenir. Bu yazılarda biçim değişikliği bile inceleme
gerektirir. Tarihsel WEB-030 test kopyalarında ek kayıt bulunmaz. Üretim
denetiminde ek dosya zorunludur. Yeni yazı işlemleri için tools/blog/README.md
kılavuzunu kullanın.
