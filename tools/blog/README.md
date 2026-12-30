# Yazı masası

## Yazı hazırlama

1. Klasörü bilgisayarınızda açıp **editor.html** dosyasına çift tıklayın. editor.js aynı klasörde kalmalı. Dosya açmayı engelleyen tarayıcılarda bu klasörde `python3 -m http.server 8000 --bind 127.0.0.1` çalıştırıp `http://127.0.0.1:8000/editor.html` adresini açabilirsiniz. İşiniz bitince Ctrl+C ile kapatın.
2. Başlık, tarih, kategori, virgülle ayrılmış etiketler, metnin dili ve yazıyı girin. Başlıktan önerilen kalıcı adresi kontrol edin. Adres başka bir yazıya aitse elle değiştirin. Dil seçimi metni çevirmiyor.
3. Paragraflar arasında boş satır bırakın. `##` ve `###` başlık, `> ` alıntı, `- ` veya `1. ` liste başlatır. Bunları ayrı bloklarda kullanın. Aynı satırda **kalın** için `**kalın**`, *italik* için `*italik*` yazın. İç içe biçim, HTML, etkin bağlantı ve gömülü medya desteği yok. Okuma süresi kelime sayısının 200'e bölünüp en yakın dakikaya yuvarlanmasıyla hesaplanır. En az bir dakika gösterilir.
4. Kullanım hakkınız olan bir görsel seçin veya sürükleyin. PNG, JPEG ve WebP kabul edilir. Yakınlık ve yön çubuklarıyla kadrajı ayarlayın. Kapak otomatik olarak 1200 × 675 WebP biçimine çevrilir. Görselin ne anlattığını yazın. **Kart**, **Mobil** ve **Koyu** düğmeleri yaklaşık önizlemeyi değiştirir. Gerçek tema ve bağlantıları son kontrolde inceleyin.
5. Ara verirken **Taslak indir** ile dosyayı depo dışında saklayın. **Taslak aç** ile devam edin. Taslak son işlenmiş kapağı içerir. Farklı kırpma için özgün görseli tekrar seçin. Kaydetmeden sayfayı kapatırsanız girişler kaybolur.
6. **Yayıma hazırla** ile `.post.json` indirin. Taslak ve paketler düz metindir, gizli bilgi eklemeyin. Araç GitHub'a bağlanmaz. Harici yapay zekâ veya API anahtarı kullanmaz.

## Dosyaları oluşturma

Teknik işlemleri devretmek için yalnızca hazır paketi yetkili ajana verip “Bu paketi WEB-031 aracıyla yeni dalda hazırla ve test et, yayımlama” diyebilirsiniz.

Kendiniz hazırlayacaksanız güncel, temiz bir görev dalında, depo kökünden çalışın. Mevcut bulut ortamındaki Python 3.10+, Playwright ve Chromium kullanılır. İlk komut geçici kopyada kontrol eder. İkinci komut seçilen dalın çalışma dosyalarına yazar.

```sh
python3 -B tools/blog/prepare.py "/dosya/yazim.post.json"
python3 -B tools/blog/prepare.py "/dosya/yazim.post.json" --apply
python3 -B tools/blog/test_prepare.py -v
python3 -B tests/visual_regression/check.py --strict --browser
git status --short
```

Yeni sayfa ve kapak yalnızca yeni dosya olarak açılır. Aynı adres varsa işlem reddedilir. Araç blog.html, sitemap.xml ve tests/content_integrity/additions.json dosyalarını günceller. Özgün 14 yazının baseline.json dosyasına dokunmaz. Yazı şablonu mevcut BilimInsani sayfasının ortak kabuğunu kullanır. Kabuğun yapısı değişirse önce örnek testi çalıştırın.

Görselin kaynağını ve kullanım hakkını assets/ART_CREDITS.md dosyasına ekleyin. Yalnızca onaylı çevirileri ayrı olarak hazırlayın. Blog aramasında `#Din` gibi tam etiket araması yapılabilir. Hazırlanan dosyaları, başlığı, metni, tarih ve bağlantıları gözden geçirin. Depoya taslak göndermeyin. Teknik incelemeden sonra yalnızca onaylı dosyalar için commit ve PR açılır. Son birleştirme ve yayın kararı yazara aittir.
