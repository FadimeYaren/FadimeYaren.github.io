# DESIGN.md — FadimeYaren.github.io Tasarım Sistemi (*Prismatic Dreamscape*)

- **Görev Kaydı**: `WEB-005` (GitHub Issue `#3`)
- **Referanslar**: `AGENTS.md` (`WEB-002`, PR `#1`), `WEB-001` (GitHub Issue `#2` — Mevcut Sistem Analizi)
- **Hedef Sürüm / Durum**: Taslak — Teknik Lider (`Fadime Yaren Durmuş`) ve Mimari İnceleme Onayı Bekliyor
- **Kapsam**: Yalnızca görsel tasarım sistemi, arayüz sözleşmeleri ve kabul kriterleri. Mevcut statik `HTML`, `CSS`, `JavaScript` ve `JSON` mimarisi ile GitHub Pages uyumluluğu korunur; harici framework, build aracı veya ücretli servis eklenmez.

---

## 1. Yaratıcı Yön (*Prismatic Dreamscape*)

### 1.1 Kimlik ve Atmosfer

`FadimeYaren.github.io`, kurumsal bir özgeçmiş veya soğuk bir teknik şablon değil; mühendislik disiplinini sanatsal bir dijital evrenle buluşturan **kişisel bir yaratıcı dünya** hissi vermelidir. Çalışma konsepti **Prismatic Dreamscape**, ışık kırılması, derinlik ve el yapımı sanat dokusunu modern, okunaklı ve hızlı bir arayüzle birleştirir.

Görsel ilham kaynakları (doğrudan telifli görsel kopyalanmadan, özgün stil dili olarak):

- **Prizmatik ve yanardöner ışık (*iridescent / prismatic light*)**: Mor ana eksen çevresinde camdan süzülen ince camgöbeği, gül kuvars, yıldız ışığı altını ve adaçayı yeşili kırılmaları.
- **Vitray geometrisi (*stained-glass patterns*)**: Kart kenarlıklarında, ince ayırıcılarda ve kapak çerçevelerinde keskin ama zarif 1 px ışıltılı çizgiler, hafif cam geçirgenliği ve katmanlı ışık derinliği.
- **Suluboya dokusu (*watercolor textures*)**: Özellikle açık lavanta temasında katı düz bloklar yerine yumuşak radyal renk yıkamaları ve kağıt sıcaklığı veren hafif dokusal geçişler.
- **Rüyamsı anime manzaraları ve göksel gökyüzü (*dreamlike anime landscapes & celestial skies*)**: Oyun vitrini ve blog kapak illüstrasyonlarında derin gökyüzü ufukları, yumuşak bulut ışığı, yıldız tozları ve atmosferik perspektif.
- **Çiçekler, ormanlar ve doğal gün ışığı (*botanical & sunlight motifs*)**: Düşünce ve psikoloji yazılarında umut, büyüme ve içsel açıklık duygusunu destekleyen organik botanik ve gün ışığı vurguları.
- **Renkli dijital sanat (*colorful digital art*)**: Teknik/akademik içeriklerde bile soğuk gri stok grafikler yerine özgün, sıcak ve estetik illüstrasyon dili.

### 1.2 Ürün ve Mimari Sınırlar

1. **Üç ana bölüm korunur**: `Games` (`games/`), `Blog` (`blog.html` ve `blog/*.html`) ve `Portfolio` (`projects.html`). `index.html` `blog.html` yönlendirmesini ve SEO doğrulamasını korur.
2. **CV veya kişisel zaman çizelgesi sayfası eklenmez**: Site genelinde özgeçmiş/kariyer zaman çizelgesi sayfası oluşturulmaz. (*Not*: `Butterfly Effect` oyunu içindeki hikâye karar haritası `data-view="timeline"` mevcut oyun mekaniğinin parçasıdır ve aynen korunur.)
3. **Sadelik ve performans (KISS / YAGNI)**: Atmosferik etki ağır WebGL, canvas parçacık döngüleri veya çok katmanlı sürekli `backdrop-filter` animasyonlarıyla değil; hafif CSS gradyanları, statik SVG motifleri ve optimize edilmiş `WebP` görsellerle üretilir.
4. **İçerik bütünlüğü**: Tüm 14 mevcut blog makalesinin özgün başlıkları ve metinleri, 2 akademik PDF dosyası, 9 portfolyo projesi ve `Butterfly Effect` oyun verileri/URL'leri hiçbir şekilde bozulmaz veya uydurma başarılarla genişletilmez.

---

## 2. Renk Paletleri ve Tasarım Tokenları

### 2.1 Tema İkiliği ve Aktivasyon Sözleşmesi

Ana web sitesi sayfalarında (`games/index.html`, `blog.html`, `blog/*.html`, `projects.html` ve `index.html` yedek görünümü) iki mor tema korunur ve görsel olarak rafine edilir:

- **Koyu Mor Tema — *Midnight Prism* (Varsayılan)**: `:root` üzerinde tanımlanır. Derin gece erik-mor zemin üzerinde vitray cam yüzeyler ve yıldız ışığı vurguları sunar.
- **Açık Lavanta Tema — *Sunlit Watercolor***: Mevcut sözleşme olarak `body.light` sınıfı ile etkinleşir; `[data-theme="light"]` seçicisi ise ileriye dönük **önerilen geriye dönük uyumlu iyileştirme** olarak desteklenir (bkz. Bölüm 8.2). Gün ışığı alan lavanta suluboya zemin üzerinde yüksek okunabilirlikli süt-cam kartlar ve derin ametist tipografi sunar.

> **Oyun Kapsamı Ayrımı**: Mevcut *Butterfly Effect* oyunu (`games/butterfly-effect/`) kendi koyu atmosferik temasını korur; ayrı bir görevle onaylanmadıkça açık temaya geçirilmesi gerekmez (bkz. Bölüm 4.2 ve Bölüm 7).

> **WEB-001 Kontrast Düzeltmesi**: Mevcut `styles.css` içindeki `#9e9e9e` kategori/etiket/çip metinleri, koyu temada görünmez olan `.ann-empty { color: #000000 }`, açık temada kontrast kaybına uğrayan beyaz dil düğmesi metni ve düşük kontrastlı başlık gradyanları aşağıdaki statik renk çiftleri için hesaplanmış token setiyle iyileştirilir. Yarı saydam cam yüzeyler, gradyanlar, görsel üstü bindirmeler ve etkileşimli durumlar gerçek tarayıcı doğrulaması gerektirir.

### 2.2 Temel Renk Tokenları (`CSS Custom Properties`)

| Token | Koyu Tema (*Midnight Prism*) | Açık Tema (*Sunlit Watercolor*) | Kullanım Amacı |
| --- | --- | --- | --- |
| `--bg` | `#0E081B` | `#F7F3FF` | Ana sayfa zemini |
| `--bg-surface` / `--surface` | `#18102B` | `#FFFFFF` | Kart ve panel ana yüzeyi |
| `--bg-surface-elevated` | `#23173D` | `#EFE8FF` | Yükseltilmiş kart, üst yüzey, aktif panel |
| `--bg-surface-glass` | `rgba(24, 16, 43, 0.78)` | `rgba(255, 255, 255, 0.84)` | Yarı saydam vitray cam katman (fallback `--surface`) |
| `--text` | `#F5F0FF` | `#1C1136` | Birincil gövde ve başlık metni |
| `--muted` | `#C8BAE8` | `#4D3D75` | İkincil açıklama, tarih, alt bilgi metni |
| `--accent` | `#C99FFF` | `#6230C4` | Birincil bağlantı ve vurgu rengi |
| `--accent-strong` | `#E3CAFF` | `#4A1FA3` | Yüksek vurgulu başlık, aktif etiket, ikon |
| `--btn-primary-bg` | `#6A3AD1` | `#6230C4` | Birincil buton zemin rengi (gradyan tabanı) |
| `--btn-primary-bg-hover` | `#5A2DC0` | `#4E22A8` | Birincil buton hover zemini |
| `--btn-primary-text` | `#FFFFFF` | `#FFFFFF` | Birincil buton metni |
| `--border` | `rgba(201, 159, 255, 0.22)` | `rgba(98, 48, 196, 0.18)` | İnce vitray ayırıcı ve kart çerçevesi |
| `--border-strong` | `#7C64A8` | `#7D68A8` | Etkileşimli girdi, seçili kenarlık (WCAG 1.4.11 >= 3:1) |
| `--focus-ring` | `#F4CE8A` | `#4A1FA3` | Klavye `:focus-visible` odak halkası |
| `--prism-cyan` | `#8BE9ED` | `#0B5F66` | Prizmatik vurgu: Akademik / bilim / gökyüzü |
| `--prism-rose` | `#F9B3D6` | `#8C225C` | Prizmatik vurgu: Mühendislik / çiçek / yaratıcılık |
| `--prism-gold` | `#F4CE8A` | `#854D0E` | Prizmatik vurgu: Yıldız ışığı / odak / özel ödül |
| `--prism-sage` | `#95E5BC` | `#1B6342` | Prizmatik vurgu: Doğa / orman / başarı durumu |
| `--tag-bg` | `#281D42` | `#EFE8FF` | Etiket (`tag`) ve pasif çip (`chip`) zemini |
| `--tag-ink` | `#D8CCFA` | `#43316E` | Etiket ve pasif çip metni |
| `--cat-dusunce-bg` / `--cat-dusunce-ink` | `#241740` / `#D8B4FF` | `#EFE6FF` / `#5225A8` | Kategori rozeti: `Düşünce` |
| `--cat-akademik-bg` / `--cat-akademik-ink` | `#152538` / `#8BE9ED` | `#E2F5F7` / `#0B5F66` | Kategori rozeti: `Akademik` |
| `--cat-muh-bg` / `--cat-muh-ink` | `#2E1730` / `#F9B3D6` | `#FCE8F3` / `#8C225C` | Kategori rozeti: `Mühendislik` |

> **Önerilenler (`--reco-*`) Uyumluluğu**: Mevcut `#sonrakiYazi` ve `#onerilenler` bileşenlerinin kullandığı `--reco-bg`, `--reco-card`, `--reco-text`, `--reco-muted`, `--reco-brand`, `--reco-brand-ink`, `--reco-border`, `--reco-shadow` değişkenleri doğrudan yeni ana tokenlara (`var(--bg)`, `var(--surface)`, `var(--text)` vb.) alias olarak bağlanır; tekrarlanan renk tanımları kaldırılır.

### 2.3 Atmosferik Arka Plan Gradyanları ve Gölgeler

```css
:root {
  --bg-grad:
    radial-gradient(1100px 760px at 8% -8%, rgba(201, 159, 255, 0.22), transparent 60%),
    radial-gradient(880px 640px at 96% 6%, rgba(139, 233, 237, 0.12), transparent 58%),
    radial-gradient(960px 840px at 52% 112%, rgba(249, 179, 214, 0.14), transparent 62%);
  --prism-hairline: linear-gradient(
    135deg,
    rgba(227, 202, 255, 0.45),
    rgba(139, 233, 237, 0.28) 50%,
    rgba(249, 179, 214, 0.40)
  );
  --shadow-sm: 0 4px 14px rgba(8, 3, 20, 0.28);
  --shadow: 0 12px 32px rgba(8, 3, 20, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.08);
  --shadow-lg: 0 20px 48px rgba(8, 3, 20, 0.56), inset 0 1px 0 rgba(255, 255, 255, 0.10);
}

/* Mevcut sözleşme: body.light | Önerilen geriye dönük uyumlu iyileştirme: [data-theme="light"] */
body.light,
[data-theme="light"] {
  --bg-grad:
    radial-gradient(1100px 760px at 10% -10%, rgba(196, 165, 255, 0.34), transparent 60%),
    radial-gradient(880px 640px at 95% 8%, rgba(155, 230, 235, 0.24), transparent 58%),
    radial-gradient(960px 840px at 50% 115%, rgba(249, 198, 224, 0.26), transparent 62%);
  --prism-hairline: linear-gradient(
    135deg,
    rgba(98, 48, 196, 0.28),
    rgba(11, 95, 102, 0.22) 50%,
    rgba(140, 34, 92, 0.24)
  );
  --shadow-sm: 0 4px 12px rgba(74, 31, 163, 0.08);
  --shadow: 0 10px 28px rgba(74, 31, 163, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.75);
  --shadow-lg: 0 18px 42px rgba(74, 31, 163, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.85);
}
```

### 2.4 Matematiksel Kontrast Doğrulama Tablosu (Yalnızca Test Edilen Statik Renk Çiftleri)

> **Doğrulama Kapsamı Sınırı**: Aşağıdaki oranlar WCAG 2.1 göreceli parlaklık formülüyle **yalnızca tabloda listelenen opak/statik renk çiftleri** için hesaplanmıştır. Bu tablo tek başına tam sayfa WCAG uyumluluğu beyanı değildir. Yarı saydam cam yüzeyler (`--bg-surface-glass`), gradyan arka planlar (`--bg-grad`, metin gradyanları), görsel üstü bindirmeler (*image overlays / scrim*), `:hover` / `:active` durumları ve gerçek tarayıcıda işlenen bileşenler uygulama aşamasında gerçek tarayıcı render doğrulaması gerektirir.

| Test Edilen Statik Çift | Koyu Tema Oranı | Açık Tema Oranı | Hesaplanan Eşik (Yalnızca Statik Çift) |
| --- | --- | --- | --- |
| `--text` / `--bg` | `17.57:1` | `16.25:1` | `>= 7:1` (AAA eşiği) |
| `--text` / `--surface` | `16.37:1` | `17.75:1` | `>= 7:1` (AAA eşiği) |
| `--text` / `--bg-surface-elevated` | `14.90:1` | `14.93:1` | `>= 7:1` (AAA eşiği) |
| `--muted` / `--surface` | `10.14:1` | `9.38:1` | `>= 7:1` (AAA eşiği) |
| `--accent` / `--surface` | `8.61:1` | `7.67:1` | `>= 7:1` (AAA eşiği) |
| `--accent-strong` / `--surface` (Koyu) & `--bg` (Açık) | `12.33:1` | `9.53:1` | `>= 7:1` (AAA eşiği) |
| `--btn-primary-text` / `--btn-primary-bg` | `6.69:1` | `7.67:1` | `>= 4.5:1` (AA / AAA eşiği) |
| `--focus-ring` / `--surface` | `12.23:1` | `10.42:1` | `>= 7:1` (AAA eşiği) |
| `--border-strong` / `--surface` | `3.70:1` | `4.75:1` | `>= 3:1` (WCAG 1.4.11 eşiği) |
| `--tag-ink` / `--tag-bg` | `10.37:1` | `9.28:1` | `>= 7:1` (AAA eşiği) |
| `Düşünce` rozet (`ink` / `bg`) | `9.35:1` | `7.96:1` | `>= 7:1` (AAA eşiği) |
| `Akademik` rozet (`ink` / `bg`) | `11.06:1` | `6.56:1` | `>= 4.5:1` (AA / AAA eşiği) |
| `Mühendislik` rozet (`ink` / `bg`) | `9.71:1` | `7.19:1` | `>= 7:1` (AAA eşiği) |

> **Başlık Gradyanı Kuralı**: Sayfa başlıkları (`.title`, `.post h1`) üzerinde `background-clip: text` kullanılacaksa, gradyan durakları (Koyu temada `#E3CAFF → #F5F0FF → #B9EBF0`, Açık temada `#4A1FA3 → #6230C4 → #2E1566`) gerçek tarayıcıda arka plan gradyanı üzerinde en az `4.5:1` okunabilirlik için test edilir; `forced-colors: active` ortamında düz `CanvasText` değerine düşer.

### 2.5 Tipografi, Boşluk, Yarıçap, Katman ve Hareket Tokenları

```css
:root {
  /* Tipografi */
  --font-display: 'Playfair Display', Georgia, 'Times New Roman', serif;
  --font-sans: 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  --font-mono: ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace;

  --text-xs: 0.75rem;                          /* 12px */
  --text-sm: 0.875rem;                         /* 14px */
  --text-base: 1rem;                           /* 16px */
  --text-lead: clamp(1rem, 0.96rem + 0.25vw, 1.125rem);
  --text-h3: clamp(1.125rem, 1.05rem + 0.4vw, 1.35rem);
  --text-h2: clamp(1.35rem, 1.15rem + 0.9vw, 1.85rem);
  --text-h1: clamp(1.75rem, 1.35rem + 2vw, 2.75rem);
  --measure-reading: 66ch;

  /* 4px tabanlı boşluk ölçeği */
  --space-1: 0.25rem;   /* 4px */
  --space-2: 0.5rem;    /* 8px */
  --space-3: 0.75rem;   /* 12px */
  --space-4: 1rem;      /* 16px */
  --space-5: 1.25rem;   /* 20px */
  --space-6: 1.5rem;    /* 24px */
  --space-8: 2rem;      /* 32px */
  --space-10: 2.5rem;   /* 40px */
  --space-12: 3rem;     /* 48px */

  /* Konteyner & Yarıçap */
  --container-max: 1160px;
  --radius-sm: 10px;
  --radius-md: 16px;
  --radius-lg: 22px;
  --radius-pill: 999px;

  /* Z-index katmanları */
  --z-base: 1;
  --z-sticky: 20;
  --z-progress: 40;
  --z-controls: 50;
  --z-modal: 100;

  /* Hareket */
  --dur-fast: 150ms;
  --dur-base: 240ms;
  --dur-slow: 420ms;
  --ease-standard: cubic-bezier(0.22, 1, 0.36, 1);
}
```

---

## 3. Ortak Bileşen Şartnameleri

### 3.1 Skip Link ve Semantik Başlık Hiyerarşisi

- Her sayfanın `<body>` başında görsel olarak gizli, klavye odağında görünür bir **İçeriğe Atla (`.skip-link`)** bağlantısı (`href="#main-content"`) bulunur.
- Her sayfada yalnızca **bir adet `<h1>`** bulunur:
  - Üst marka başlığı (`Fadime Yaren Durmuş`) `<a class="brand-name" href="...">` (veya `<p class="title">`) olarak işlenir; sayfanın ana bölüm/makale başlığı gerçek `<h1>` olur. (Mevcut `.title` görsel sınıfı korunarak tipografik süreklilik sağlanır.)

### 3.2 Üst Bilgi (`Header`), Navigasyon ve Hızlı Ayarlar (`Theme` & `Language`)

- **Yerleşim**: Masaüstünde (`>= 768px`) ortalanmış veya dengeli iki bölgeli başlık: üstte/solda marka (`Fadime Yaren Durmuş` + `subtitle`), merkezde üç ana bağlantılı vitray kapsül navigasyon (`.nav.fyd-site-nav`: `Oyunlar`, `Blog`, `Portfolyo`), sağ üstte/üst satırda entegre dil ve tema kontrolleri.
- **Mobil çakışma çözümü**: Mevcut `position: fixed; bottom: 16px; right: 16px` yüzen düğmeler küçük ekranlarda kart butonlarını ve alt bilgiyi örtme riski taşır. Yeni tasarımda tema ve dil kontrolleri `.header` içine konumlandırılır (veya isteğe bağlı olarak `sticky` üst şeritte yer alır); sayfa içeriğinin veya kart butonlarının üstünü asla kapatmaz.
- **Dokunma ve erişilebilirlik**:
  - Tüm bağımsız navigasyon bağlantıları ile tema/dil düğmeleri, projenin dokunma ergonomisi hedefi doğrultusunda en az `min-height: 44px; min-width: 44px` alanına sahiptir (WCAG 2.1 AA ayrımı ve satır içi bağlantı istisnası için bkz. Bölüm 5.2).
  - Aktif sayfa bağlantısı hem `aria-current="page"` hem de belirgin prizmatik dolgu + sınır vurgusu taşır (renk körlüğü için yalnızca renk farkına güvenilmez; ağırlık/kenarlık farkı da uygulanır).
  - Dil kontrolü mevcut `TR / EN / DE` döngüsünü veya erişilebilir `<select>` / açılır menüyü destekler; `4+` dil eklendiğinde taşmadan ölçeklenebilecek esnek kapsül genişliğine sahiptir (`min-width: 44px; width: auto; padding-inline: 14px`).
  - Tema düğmesinde ikonlar dekoratif (`aria-hidden="true"`), durum metni `aria-label` ve `aria-pressed` ile ekran okuyuculara bildirilir.

### 3.3 Kart Sistemi (`.card`)

- **Görsel dil**: `--bg-surface-glass` (fallback `--surface`), `1px solid var(--border)`, üst kenarda ince prizmatik cam parıltısı (`::before` 1 px `var(--prism-hairline)` şeridi), `border-radius: var(--radius-md)`, `box-shadow: var(--shadow)`.
- **İçerik akışı**: Kartlar `display: flex; flex-direction: column; min-width: 0;` kullanır. Alt aksiyon satırı (`.btn-row`) `margin-top: auto;` ile tabana hizalanır.
- **Kritik hata giderimi**: Mevcut `styles.css` içindeki `.btn-row { height: 60px; }` sabit yükseklik kuralı kaldırılır; yerine `min-height: 44px; height: auto; flex-wrap: wrap; gap: var(--space-2); padding-top: var(--space-3);` uygulanır. Böylece Almanca veya gelecekteki uzun buton metinleri iki satıra sarıldığında kırpılmaz.
- **Hover / Focus-Within**: Masaüstünde yalnızca `@media (hover: hover)` altında `transform: translateY(-3px)` ve `border-color: var(--border-strong)` uygulanır.

### 3.4 Butonlar ve Etkileşimli Kontroller

| Varyant | Sınıf | Görünüm | Minimum Boyut |
| --- | --- | --- | --- |
| Birincil | `.btn.primary` | `linear-gradient(135deg, var(--btn-primary-bg), var(--btn-primary-bg-hover))`, `#FFFFFF` metin, `1px solid var(--border-strong)` | `min-height: 44px; padding: 10px 18px` |
| İkincil (Cam) | `.btn.ghost` | `var(--bg-surface-elevated)` zemin, `var(--text)` metin, `1px solid var(--border-strong)` | `min-height: 44px; padding: 10px 16px` |
| Filtre Çipi | `.chip` | Pasif: `--tag-bg` / `--tag-ink`; Aktif: `--btn-primary-bg` / `#FFFFFF` + `aria-pressed` veya `aria-selected` | `min-height: 44px; padding: 8px 16px` |
| Sıralama Seçici | `.sort` + `#sortBy` | Görünür etiket/ikon destekli erişilebilir kontrol (`min-width: 44px; min-height: 44px`); klavye odak halkası görünür | `>= 44x44px` |

- **Odak Halkası (Evrensel)**: Tüm etkileşimli öğelerde (`a`, `button`, `input`, `select`, `summary`, `[tabindex]`) `:focus-visible { outline: 3px solid var(--focus-ring); outline-offset: 3px; }` zorunludur.

### 3.5 Rozetler (`.badge`) ve Etiketler (`.tag`)

- Kategori rozetleri tema duyarlı tokenları kullanır (`--cat-dusunce-*`, `--cat-akademik-*`, `--cat-muh-*`).
- Her rozet en az `12px` (`0.75rem`), `font-weight: 600`, `border-radius: var(--radius-pill)`, `padding: 4px 10px` ölçüsündedir.
- `.tag` öğeleri `--tag-bg` üzerinde `--tag-ink` kullanır (statik renk çifti hesabı: koyuda `10.37:1`, açıkta `9.28:1`; gerçek render tarayıcıda doğrulanır).

### 3.6 Duyurular Bileşeni (`#announcements`)

- Mevcut `assets/announcements.js` veri akışı ve `data/announcements.<lang>.json` şeması korunur.
- **Yerleşim düzeltmesi**: Portfolyo sayfasında (`projects.html`) duyurular artık 9 proje kartının arasına karışan bir `.card` olarak yer almaz; proje ızgarasının üstünde kompakt, tam genişlikli bir **Duyuru Şeridi (`.fyd-announcements-banner`)** olarak ayrılır. Blog yazı sayfalarında yan sütunda (`position: static`) kalır.
- Boş durum sınıfı `.ann-empty` sabit `#000000` yerine `color: var(--muted)` kullanır.

### 3.7 Alt Bilgi (`.footer`)

- Tüm sayfalarda (`games/`, `blog.html`, `blog/*.html`, `projects.html`) tek tip yapı: ince prizmatik üst çizgi (`1px`), ortalanmış telif + iletişim bilgisi (`data-i18n="footer_contact"`), yeterli alt boşluk (`padding: var(--space-8) var(--space-4)`).
- E-posta/iletişim bağlantısı varsa bağımsız kontrol olarak rahat dokunma alanına (`min-height: 44px` hedefi) ve `--accent` rengine sahiptir; metin içi bağlantı olarak kullanıldığında okunabilir satır yüksekliği ve belirgin alt çizgiyle sunulur.

### 3.8 Hareket ve Azaltılmış Hareket (`prefers-reduced-motion`)

- Yalnızca GPU-uyumlu `transform` ve `opacity` geçişleri kullanılır; sayfa düzenini tetikleyen (`width`, `height`, `top`, `left`) animasyonlar yasaktır.
- `background-attachment: fixed` mobil/tablet tarayıcılarda performans ve titreme sorunu yarattığından, gerekçeli bir `max-width: 1023.98px` kuralı ile `scroll` (veya sabit pseudo-katman olmadan hafif statik gradyan) olarak uygulanır (`1024px` masaüstü kırılımıyla uyumlu).
- Ana `styles.css` içinde zorunlu kural:

```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## 4. Sayfaya Özel Tasarım Kuralları

### 4.1 Kök Giriş (`index.html`)

- Kök adres anında `./blog.html` sayfasına yönlenir. Tek blog listesi ve canonical adres `https://fadimeyaren.github.io/blog.html` olarak korunur. Site adı ve logosu Blog’a bağlanır. `google-site-verification` etiketi korunur.
- Yönlendirmenin çalışmadığı tarayıcılarda görünen yedek içerik ortak tasarım tokenları ve erişilebilir navigasyon ile temiz görünür.

### 4.2 Oyunlar Merkezi (`games/index.html`) ve *Butterfly Effect* (`games/butterfly-effect/`)

- **Atmosferik ve sinematik vitrin**: `games/index.html` üzerindeki öne çıkan oyun kartı (`.fyd-game-card`), geniş sinematik çerçevede (`min-height: clamp(360px, 52vh, 480px)`) `butterfly-effect/assets/1742/harbor.webp` görselini vitray çerçeve, derin okunabilirlik perdesi (*scrim*) ve yıldız ışığı vurgu detaylarıyla sergiler.
- **İki temada okunabilirlik (`games/index.html`)**: Sinematik oyun kartının metin alanı her iki site temasında da koyu atmosferik scrim (`linear-gradient(90deg, rgba(14,8,27,0.95) 0%, rgba(14,8,27,0.82) 48%, rgba(14,8,27,0.18) 100%)`, dar ekranlarda aşağıdan yukarı `0deg`) üzerinde `#F5F0FF` metin kullanarak yüksek okunabilirlik hedefler. Görsel üstü bindirmelerin (*image overlays*) gerçek kontrastı arka plan görselinin parlak bölgelerine bağlı olduğundan, uygulama aşamasında tüm test genişliklerinde tarayıcı üzerinden ayrıca doğrulanır (sabit bir `10:1` garanti beyan edilmez). Açık temada kartın dış çevresi lavanta suluboya zemin üzerinde mücevher kutusu gibi konumlanır.
- **Genişletilebilir oyun galerisi (`.fyd-games-grid`)**:
  - İlk/öne çıkan oyun tam genişlikli (`grid-column: 1 / -1`) sinematik kart olarak sunulur.
  - Yeni oyunlar eklendikçe `>= 768px` ekranlarda alt satırda `repeat(auto-fit, minmax(min(100%, 320px), 1fr))` yapısında 2 sütunlu galeri kartlarına otomatik ölçeklenir.
  - Henüz tek oyun varken alt kısımda yeni dünyaların geleceğini zarifçe haber veren kesikli vitray çerçeveli hafif bir "Yakında" (*upcoming*) yuva opsiyonel olarak yer alabilir (uydurma oyun adı veya tarih yazılmaz).
- ***Butterfly Effect* koruma sözleşmesi (`games/butterfly-effect/`)**:
  - Mevcut oyunun **kendine özgü koyu atmosferik teması**, mevcut **`TR / EN` dil desteği** (`locales/tr.js`, `locales/en.js`), oyun motoru (`js/engine.js`), kayıt deposu (`localStorage` anahtarı `butterfly-effect:v1`), hikâye grafiği (`stories/1742/*`), `library / play / timeline / settings` görünümleri ve `/games/butterfly-effect/` URL'i **aynen korunur**.
  - Ayrı bir görev ve teknik lider onayı verilmedikçe *Butterfly Effect* oyununa açık tema (Light Mode) veya Almanca (`DE`) oyun içi çeviri eklenmez.
  - Oyun içi üst site navigasyonu (`.fyd-hero-site-nav`) mevcut 3 bölümü (`Oyunlar`, `Blog`, `Portfolyo`) korur; oyuna dokunulması ayrıca onaylanırsa görsel iyileştirmeler odak halkası, bağımsız kontrol dokunma hedefi (`44×44 px`) ve kontrastla sınırlı tutulur.

### 4.3 Blog Listesi (`blog.html`) ve 14 Makale Okuma Sayfası (`blog/*.html`)

#### A. Sanatsal Dijital Dergi Görünümü (`blog.html`)

- **Üst kontrol çubuğu (`.filters`)**:
  - Kategori çipleri (`Hepsi`, `Düşünce`, `Akademik`, `Mühendislik`), tam erişilebilir arama kutusu (`#search`) ve görünür etiketli sıralama seçici (`#sortBy`) tek bir cam araç çubuğunda düzenlenir.
  - Mevcut tüm işlevler (`data-chip`, `#search`, `#sortBy` — tarih, başlık, okuma süresi artan/azalan) birebir korunur.
- **Dergi Kartı Anatomisi (`article.card[data-card]`)**:
  1. **Kapak Görseli Yuvası (`.card-cover`)**: `aspect-ratio: 16 / 9`, tam genişlikte, üst köşeleri kartla uyumlu, vitray alt kenar çizgili ve `object-fit: cover` kesimli.
  2. **Üst Meta Satırı**: Kategori rozeti (`.badge.cat-*`), yayın tarihi ve tahmini okuma süresi (`data-read` dk).
  3. **Başlık & Özet**: `Playfair Display` başlık (`--text-h3`); **özgün makale başlıkları hiçbir ekran genişliğinde görsel olarak kırpılmaz** (`-webkit-line-clamp`, `text-overflow: ellipsis`, `overflow: hidden` veya sabit başlık yüksekliği yasaktır — tüm başlık doğal biçimde alt satırlara sarar). Özet paragrafı `Inter` ile okunaklı biçimde akar.
  4. **Etiketler & Aksiyon**: Yüksek kontrastlı `.tag` etiketleri ve tabana hizalı `Yazıyı Aç` (`.btn.primary`) bağlantısı.
- **Izgara Ritmi**: Mobilde (`< 768px`) 1 sütun, tablet ve küçük masaüstünde (`768px–1279px`) 2 sütun, geniş masaüstünde (`>= 1280px`) 3 sütun kullanılır (en güncel veya öne çıkan makale istenirse dergi kapağı hissiyle 2 sütun genişliğinde vurgulanabilir).

#### B. Tüm 14 Mevcut Makale İçin Konuya Özel Kapak İllüstrasyonu Planı

> **İçerik Bütünlüğü Kuralı ve Uygulama Ön Koşulu**: Aşağıdaki tabloda yer alan 14 makalenin özgün başlıkları ve gövde metinleri **kesinlikle değiştirilmez, kısaltılmaz, görsel olarak kırpılmaz ve yeniden yazılmaz**. (*Not*: `NedenKufreHayir.html` içinde makale `<h1>`'i `"Neden Küfre Hayır?"`, `blog.html` kartında ise `"Neden küfre hayır?"` olarak kayıtlıdır; her ikisi de özgün haliyle korunur.)
>
> **Zorunlu Ön Koşul (*Automated Content Integrity Gate*)**: Özgün blog HTML dosyalarını (`blog.html` veya `blog/*.html`) değiştirecek herhangi bir uygulama görevi başlamadan önce, 14 özgün makalenin başlık ve gövde metinlerini kayda alan **otomatik içerik bütünlüğü referansı (*baseline*) ve doğrulama betiği** oluşturulup çalıştırılabilir hale getirilmelidir (`Codex`). Orijinaller çevirilerden ayrı karşılaştırılır; özgün başlık veya metinde tek bir beklenmeyen fark dahi değişikliği başarısız kılar.

| # | Dosya / Slug | Kategori | Özgün Başlık | Kapak İllüstrasyonu Konsepti (*Prismatic Dreamscape*) |
| --- | --- | --- | --- | --- |
| 1 | `MuhendisligeTanimsalBirGiris.html` | Mühendislik | Mühendisliğe Tanımsal Bir Giriş | Yıldızlı lacivert-mor gökyüzünde ışıklı geometrik prizma, şeffaf mimari çizgiler ve odak noktasına toplanan altın ışık ışınları. |
| 2 | `MultiRobotCollaborationInAGridBasedEnvironmentUsingReinforcementLearning.html` | Akademik (PDF) | Multi Robot Collaboration in a Grid-Based Environment Using Reinforcement Learning | Işıltılı camgöbeği-lavanta izometrik ızgara üzerinde uyumlu yollar çizen stilize küçük robot siluetleri ve ışık düğümleri. |
| 3 | `BireyinKendiSinirlariniBelirlemeOzgurlugu.html` | Düşünce | Bireyin Kendi Sınırlarını Belirleme Özgürlüğü | Sakin gün batımı orman açıklığında etrafını zarif bir prizmatik ışık çemberiyle çevreleyen yalnız yolcu silueti. |
| 4 | `KorkuKulturuVeDegerlerKulturuNedir.html` | Düşünce | Korku Kültürü ve Değerler Kültürü Nedir? | Vitray bölünmeli kompozisyon: solda sisli koyu taş kemer gölgesi, sağda çiçek açan güneşli vadi ve berrak gökyüzü. |
| 5 | `SenOzgursunBaskasininCizdigiCerceveninIcineSigmazsin.html` | Düşünce | Sen Özgürsün, Başkasının Çizdiği Çerçevenin İçine Sığmazsın | Kırılan süslü bir cam çerçevenin dışına taşan suluboya kelebekler, çiçek yaprakları ve gökkuşağı ışığı. |
| 6 | `KendiniTanimlamaOzgurlugu.html` | Düşünce | Kendini Tanımlama Özgürlüğü | Durgun yıldızlı bir göl yüzeyinde prizmatik yansımalar arasında kendi ışığını keşfeden rüyamsı siluet. |
| 7 | `IyilesmeninYolu.html` | Düşünce | İyileşmenin Yolu | Yağmur sonrası güneşin sızdığı suluboya orman patikası, çatlak taşların arasından filizlenen mor-pembe çiçekler. |
| 8 | `ImageEnhancementForColorBlindness.html` | Akademik (PDF) | Image Enhancement For Color Blindness | Kristal prizmadan geçerek net ve yüksek kontrastlı spektrum bantlarına ayrılan botanik yaprak/göz optik illüstrasyonu. |
| 9 | `FikirTohumlariniDogruSecmek.html` | Düşünce | Fikir Tohumlarını Doğru Seçmek | Gece gökyüzü ve yumuşak gün ışığı arasında parlayan cam tohumların filizlenip ışıklı çiçeklere dönüştüğü suluboya sahne. |
| 10 | `CiddiyetleHeyecanVeCoskuIcerisindeYasanabilirMi.html` | Düşünce | Ciddiyetle Heyecan ve Coşku İçerisinde Yaşanabilir mi? | Sakin mor dağ zirvesinde elinde fenerle yıldızlı gökyüzüne ve sıcak şafak ışığına bakan coşkulu anime atmosferli manzara. |
| 11 | `TanimlarinOtesi.html` | Düşünce | Tanımların Ötesi | Yarı saydam vitray katmanların ötesinde sınırsız pastel bulutlara ve açık ufka açılan kapı kemeri. |
| 12 | `BilimInsani.html` | Düşünce | Bilim İnsanı | Göksel takımyıldızlar, eski el yazması yaprakları ve modern prizmatik ışık halkalarını buluşturan kapsayıcı bilim illüstrasyonu. |
| 13 | `MobbingNedir.html` | Düşünce | Mobbing Nedir? | Ağır mor fırtına bulutlarının arasından dayanışmayı simgeleyen sıcak altın ve camgöbeği ışık huzmelerinin süzüldüğü vitray sahne. |
| 14 | `NedenKufreHayir.html` | Düşünce | Neden Küfre Hayır? (kartta: `Neden küfre hayır?`) | Keskin kırık cam parçalarının yerini yumuşak suluboya çiçeklere ve dingin gün ışığına bıraktığı arınma temalı illüstrasyon. |

#### C. Rahat Makale Okuma Deneyimi (`blog/*.html`)

- **Okuma sütunu**: Ana metin konteyneri `max-width: var(--measure-reading)` (`66ch`), gövde metni `clamp(1.02rem, 0.98rem + 0.25vw, 1.125rem)` (`~16.5–18px`), satır yüksekliği `line-height: 1.78`, paragraflar arası boşluk `1.25em`.
- **Okuma çubuğu (`.progress .bar`)**: Sayfa üstünde `3px` yüksekliğinde prizmatik gradyan çizgi (`--accent → --prism-cyan → --prism-rose`).
- **İçindekiler (`.toc`)**: Masaüstünde (`>= 1024px`) yapışkan (`position: sticky; top: 24px; max-height: calc(100vh - 48px); overflow-y: auto`), mobilde (`< 1024px`) erişilebilir akordeon (`aria-expanded` durumlu `<button>` başlığıyla). Mevcut `.toc nav` DOM kancası korunur.
- **Kapak görseli sunumu**: Makale üst başlığı altında `16:9` (maksimum `380px` yükseklikte, `object-fit: cover`) zarif çerçeveli kapak banner'ı yer alır; metin alanını bastırmaz.
- **PDF Tabanlı Akademik Makaleler** (`ImageEnhancementForColorBlindness.html` ve `MultiRobotCollaborationInAGridBasedEnvironmentUsingReinforcementLearning.html`):
  - İki makale de standart `.post` yerleşimi ve doğru `.badge.cat-akademik` rozetiyle hizalanır (mevcut tutarsız DOM sınıfları uygulama fazında `Codex` ile koordine edilerek düzeltilir).
  - Gömülü `.pdf-object` çerçevesinin **hemen üstünde ve altında** belirgin `.btn.primary` ("Yeni Sekmede Aç") ve `.btn.ghost` ("PDF İndir") kontrolleri yer alır (`.i18n-link-or-pdf` sözleşmesi korunur); böylece yerleşik PDF desteği zayıf olan mobil tarayıcılarda okuma engellenmez.
- **Önerilenler (`#onerilenler`) ve Sonraki Yazı (`#sonrakiYazi`)**: Makale sonunda net ayırıcıyla, iki temada da yüksek kontrastlı prizmatik kartlar halinde sunulur; mevcut `script.js` oluşturucu DOM yapısı korunur.
- **Çeviri Ayrımı**: Orijinal Türkçe makale metinleri statik HTML içinde dokunulmaz kaynak olarak kalır. İleride eklenecek makale çevirileri ayrı JSON/dil dosyalarında tutulur; kullanıcı çeviri diline geçtiğinde orijinal metni bozmadan ayrı bir okuma katmanı veya açıkça etiketlenmiş çeviri görünümü olarak (yayın öncesi insan incelemesi şartıyla) sunulur.

### 4.4 Portfolyo (`projects.html`)

- **Bölüm düzeni**:
  1. Sayfa başlığı (`<h1>`) ve kısa tanıtım paragrafı (`data-i18n="portfolio_intro"`).
  2. Bağımsız **Duyurular Şeridi** (`#announcements`, `data-limit="3"` — proje kartı olarak değil, ayrı ince cam şerit).
  3. **9 Mevcut Proje Vitrini** (`.grid.fyd-portfolio-grid`): Mobilde 1 sütun, `768px+` ekranlarda 2 sütun, `1280px+` ekranlarda 3 sütun (`9 = 3×3` tam dengeli ızgara!).
- **Proje Kartı Anatomisi**:
  - Üstte `16:10` görsel alanı (`.project-media`): gerçek ekran görüntüsü (mümkünse) veya konuya uygun özgün kavramsal illüstrasyon.
  - Başlık (`<h3>`, mevcut `data-i18n="proj_*_title"` anahtarı korunur), net açıklama (`<p>`, `data-i18n="proj_*_desc"`), yalnızca doğrulanmış gerçek bağlantı butonları (`GitHub'da Gör` + varsa `Siteye Git` / `Releases`).
  - **Uydurma veri yasağı**: Yıldız sayısı, kullanıcı metriği, uydurma teknoloji etiketi veya proje açıklamalarında bulunmayan özellik/başarı eklenmez.

#### Tüm 9 Mevcut Proje İçin Görsel Sunum Planı

| # | i18n Anahtarı | Proje Adı | Mevcut Bağlantılar | Önerilen Görsel Türü |
| --- | --- | --- | --- | --- |
| 1 | `proj_salahtimemac_*` | SalahTime MacOS App | GitHub + Releases | Gerçek macOS menü çubuğu ekran görüntüsü (öncelikli) veya gece gökyüzü/hilal temalı minimal arayüz illüstrasyonu |
| 2 | `proj_CNN003_*` | Project 003 : Gesture Recognition | GitHub | Gerçek demo karesi veya prizmatik ışık izleriyle el takibi & ritim kavramsal illüstrasyonu |
| 3 | `proj_CNN002_*` | Project 002 : Handwritten | GitHub + Canlı Site | Canlı web uygulaması ekran görüntüsü (öncelikli) veya vitray ızgara üzerinde el yazısı rakam tanıma illüstrasyonu |
| 4 | `proj_CNN001_*` | Project 001 : CNN for Image Recognition | GitHub | Katmanlı cam prizmalardan geçen görüntü/evrişim ağı kavramsal illüstrasyonu |
| 5 | `proj_mood_*` | 🌦️ MoodOfTheWeather | GitHub + Canlı Site | Canlı hava durumu arayüzü ekran görüntüsü (öncelikli) veya suluboya gökyüzü/yağmur-güneş atmosfer illüstrasyonu |
| 6 | `proj_plant_*` | 🌱 WaterThePlant-Pomodoro | GitHub + Canlı Site | Canlı arayüz ekran görüntüsü (öncelikli) veya güneş ışığında büyüyen suluboya saksı bitkisi & zamanlayıcı illüstrasyonu |
| 7 | `proj_kitchen_*` | 🤖 Kitchen Simulation for RL-Based Multi Robot Collaboration | GitHub | Gerçek simülasyon ekran görüntüsü veya izometrik ızgara mutfakta işbirliği yapan robotlar illüstrasyonu |
| 8 | `proj_articles_*` | 📚 myArticles | GitHub | Yıldızlı kütüphane, ışıklı makale yaprakları ve prizmatik kitaplık kavramsal illüstrasyonu |
| 9 | `proj_serenity_*` | 🤲🏼 SerenityPath | GitHub + Canlı Site | Canlı web arayüzü ekran görüntüsü (öncelikli) veya dingin göksel ışık ve geometrik vitray desen illüstrasyonu |

---

## 5. Responsive Yerleşim, Mobil Erişilebilirlik ve Yerelleştirme

### 5.1 Mobile-First Kırılım Noktaları ve Zorunlu Test Genişlikleri

Temel stil mimarisi **mobile-first (`min-width` medya sorgularıyla kademeli geliştirme)** yaklaşımını izler. Bununla birlikte, gerekçesi açık ve dar kapsamlı durumlarda (ör. `max-width: 1023.98px` altında `background-attachment: scroll` performans kuralı, mobil TOC akordeon davranışı veya yalnızca dar ekrana özgü scrim yönü) belgelenmiş `max-width` medya sorgularına izin verilir; eski `styles.css` içindeki çakışan ve dağınık `max-width` blokları sadeleştirilir.

**Kanonik kırılım noktaları**:
- **Mobil taban**: `< 768px` (zorunlu test genişlikleri: `320px`, `375px`, `430px`)
- **`md` (Tablet)**: `min-width: 768px` (zorunlu test genişliği: `768px`)
- **`lg` (Masaüstü okuma düzeni)**: `min-width: 1024px` (makale iki sütunlu okuma düzeni + yapışkan TOC bu noktada başlar)
- **`xl` (Geniş masaüstü)**: `min-width: 1280px` (zorunlu test genişliği: `1280px`; Blog ve Portfolyo 3 sütuna geçer)
- **`2xl` (Çok geniş ekran)**: `min-width: 1920px` (zorunlu test genişliği: `1920px`)

| Test Genişliği | Sınıf / Cihaz Profili | Konteyner Padding | Izgara Sütunları (Blog / Portfolyo / Oyun) | Makale Düzeni & Özel Yerleşim Kuralları |
| --- | --- | --- | --- | --- |
| **320 px** | Çok dar telefon (taban) | `12px` | `1 / 1 / 1` | Tek sütun makale + akordeon TOC; navigasyon sarılır (`flex-wrap: wrap`); başlıklar kırpılmadan doğal sarar (`overflow-wrap: break-word`, kesintisiz uzun dizgilerde `anywhere`); sıfır yatay taşma. |
| **375 px** | Standart küçük telefon | `16px` | `1 / 1 / 1` | Tek sütun makale + akordeon TOC; filtre çipleri sarılır veya erişilebilir yatay kaydırma şeridinde yer alır; arama alanı `%100` genişlikte. |
| **430 px** | Büyük telefon | `16px` | `1 / 1 / 1` | Tek sütun makale + akordeon TOC; oyun kartı metni alt scrim üzerinde rahat nefes alır; kart butonları sığarsa yan yana, sığmazsa temiz alt satıra sarar. |
| **768 px** | Tablet (`md`) | `24px` | `2 / 2 / 1 (hero) + 2` | Üst bilgi ve hızlı ayarlar dengeli hizalanır; Blog filtre barı yatay düzene geçer; Portfolyo ve Blog 2 sütun olur; makale hâlâ tek sütun (`< 1024px`) kalır. |
| **1280 px** | Geniş masaüstü (`xl`) | `32px` | `3 / 3 / 1 (hero) + 2` | Maksimum konteyner `1160px` ortalanır; `1024px` itibarıyla etkinleşen iki sütunlu makale düzeni (`minmax(0, var(--measure-reading)) + 280px` yapışkan TOC & Duyurular) korunur; Blog ve Portfolyo 3 sütun olur. |
| **1920 px** | Çok geniş ekran (`2xl`) | `32px` | `3 / 3 / 1 (hero) + 2` | İçerik `1160px` içinde dengeli kalır; iki sütunlu makale düzeni ve 3 sütunlu liste ızgaraları korunur; prizmatik arka plan yıkamaları ekranı keskin bantlama olmadan doldurur; okuma satırı `70ch` sınırını aşmaz. |

### 5.2 Yatay Taşma, Dokunma Hedefi ve Klavye Erişilebilirliği

1. **Yatay taşma yasağı**: Tüm grid/flex çocuklarında `min-width: 0`, tüm medya öğelerinde `max-width: 100%; height: auto; display: block;` uygulanır. Kök düzeyde taşmayı maskelemek için `overflow-x: hidden` yerine gerçek sebep giderilir (`overflow-x: clip` yalnızca dekoratif arka plan katmanında kullanılır; `position: sticky` bozulmaz).
2. **Başlık ve metin sarma kuralı (tutarlı tek kural)**:
   - Özgün makale başlıkları **asla görsel olarak kırpılmaz** (`line-clamp`, `text-overflow: ellipsis` veya sabit yükseklikle gizleme yasaktır).
   - Başlıklarda ve normal içerikte `overflow-wrap: break-word` uygulanır; kesintisiz uzun URL veya teknik dizgilerin taşma riski taşıdığı dar konteynerlerde hedefli olarak `overflow-wrap: anywhere` kullanılır. `hyphens: auto` başlıklarda zorlanmaz, yalnızca uzun gövde paragraflarında gerektiğinde kullanılır.
3. **Bağımsız etkileşimli kontrollerde `44×44 px` proje hedefi ve satır içi bağlantı istisnası**:
   - **`44×44 px` proje hedefi**: Tüm **bağımsız etkileşimli kontroller** (navigasyon bağlantıları, birincil/ikincil butonlar, filtre çipleri, sıralama seçici, tema/dil düğmeleri, arama/form girdileri, mobil TOC akordeon başlığı ve kart aksiyonları) en az `44×44 px` dokunma alanına ve bitişik kontroller arasında en az `8 px` boşluğa sahip olur. Bu ölçü bir WCAG 2.1 AA zorunluluğu değil, mobil ergonomi için belirlenmiş **proje kalite hedefidir**.
   - **Satır içi metin bağlantıları (*inline links*) istisnası**: Makale gövde metni içindeki bağlantılar, breadcrumb bağlantıları ve satır içi PDF/referans bağlantıları doğal satır ritmini bozmamak adına `44×44 px` boyut kuralından muaftır; bunun yerine rahat satır yüksekliği (`line-height >= 1.7`), belirgin görsel ayrım (alt çizgi + yüksek kontrastlı bağlantı rengi) ve görünür `:focus-visible` odak halkasıyla erişilebilir kılınır.
4. **Klavye ve ekran okuyucu**:
   - Mantıklı DOM sırası = görsel odak sırası.
   - Tüm dekoratif ikon/emoji öğelerinde `aria-hidden="true"` (anlam metin veya `aria-label` üzerinden verilir).
   - Canlı bölgeler (`#announcements` için `aria-live="polite"`, oyun bildirimleri için `role="status"`) korunur.
   - Dil değişimi ana sitede mevcut olarak `document.documentElement.lang` özniteliğini günceller; `document.documentElement.dir` senkronizasyonu önerilen geriye dönük uyumlu iyileştirme olarak eklenir (bkz. Bölüm 8.2.2).

### 5.3 Çoklu Dil (TR / EN / DE), Uzun Çeviriler ve RTL Hazırlığı

- **Ana web sitesi kapsamı**: `TR`, `EN`, `DE` arayüz çevirileri (`data/i18n/*.json`, `data/announcements.<lang>.json`), `fy_portfolio_state` depolaması ve `i18n:lang-changed` olayı bozulmaz. Yeni dillerin nihai eklenme kapsamı teknik lider tarafından ayrıca onaylanır.
- ***Butterfly Effect* kapsamı**: Oyun mevcut `TR / EN` dil desteğini (`games/butterfly-effect/locales/tr.js`, `en.js` ve `stories/1742/*`) ve kendi `document.documentElement.dir` yönetimini korur; ayrı bir görevle onaylanmadıkça oyuna yeni dil eklenmez.
- **Uzun çevirilere dayanıklılık** (ör. Almanca birleşik kelimeler `Informatikingenieurin`, `Auf GitHub ansehen`):
  - Hiçbir buton, navigasyon bağlantısı, çip veya başlık konteynerinde sabit `width` veya sabit `height` kullanılmaz.
  - Tek satır zorlaması (`white-space: nowrap`) yalnızca kısa dil kodlarında (`TR / EN / DE`) veya sayısal meta etiketlerinde kullanılır.
- **RTL (Sağdan Sola) Tasarım Kuralları**:
  - Tüm yeni ve güncellenen CSS kurallarında fiziksel yönler (`left`, `right`, `margin-left`, `padding-right`, `border-left`) yerine **CSS Logical Properties** (`inset-inline-start`, `inset-inline-end`, `margin-inline`, `padding-inline`, `border-inline-start`, `text-align: start`) kullanılır.
  - `[dir="rtl"]` durumunda:
    - Oyun vitrin kartındaki yatay scrim yönü (`90deg` → `270deg` veya mantıksal yön sınıfı) metin tarafına göre aynalanır.
    - Yönlü ok ikonları (`→`, `›`, geri oku) `transform: scaleX(-1)` ile çevrilir; saat, sayı, marka logosu ve görseller çevrilmez.
    - Arapça/İbranice gibi gelecekteki RTL alfabeler için `--font-sans` yığınına sistem RTL font uyumluluğu korunur ve `line-height` minimum `1.7` olarak tutulur.

---

## 6. Görsel Stili, Lisanslama, Optimizasyon ve Alternatif Metin

### 6.1 Telif ve Lisanslama Politikası

- **Telifli içerik yasağı**: Pinterest, ArtStation, DeviantArt veya başka kaynaklardan telifli görseller **asla** doğrudan kopyalanmaz.
- **İzinli kaynaklar**:
  1. Site sahibi veya yetkili ajan tarafından üretilen **özgün** illüstrasyonlar / SVG'ler,
  2. Kendi projelerinden alınan **gerçek ekran görüntüleri**,
  3. Açık ve doğrulanabilir lisanslı (CC0 / MIT / uygun atıflı CC-BY) varlıklar.
- **Varlık kayıt şartı**: Uygulama fazında eklenecek her yeni görsel için kaynak, üretim yöntemi ve lisans bilgisi küçük bir varlık manifestinde (örn. `assets/ART_CREDITS.md` veya ilgili görev raporunda) belgelenir.

### 6.2 Dosya Yapısı, Boyut ve Performans Bütçeleri

| Görsel Türü | Önerilen Dizin | En-Boy Oranı | Hedef Çözünürlük | Format | Maksimum Dosya Boyutu |
| --- | --- | --- | --- | --- | --- |
| Blog kapak görselleri (14 adet) | `assets/img/blog/<slug>.webp` | `16:9` | `1200×675` (`640×360` mobil `srcset` opsiyonel) | `WebP` | `<= 120 KB` |
| Portfolyo proje görselleri (9 adet) | `assets/img/projects/<key>.webp` | `16:10` | `1200×750` | `WebP` | `<= 150 KB` |
| Oyun vitrin kapakları | `games/<game>/assets/...` | `16:9` / `2:1` | `1600×900` | `WebP` | `<= 220 KB` |
| Dekoratif vitray / yıldız motifleri | Inline veya `assets/img/ui/*.svg` | Vektör | — | Optimize `SVG` | `<= 10 KB` |

- **CLS (Layout Shift) ve Yükleme Kuralları**:
  - Her `<img>` üzerinde açık `width` ve `height` öznitelikleri + CSS `aspect-ratio` bulunur (`CLS < 0.05`).
  - İlk ekran üstündeki ana vitrin görseli (`games/index.html` kahraman görseli, makale kapak görseli) `loading="eager" fetchpriority="high" decoding="async"`; ekran altındaki tüm liste kartı görselleri `loading="lazy" decoding="async"` kullanır.
  - Görsel yüklenemezse kartın düzeni bozulmaz; tema uyumlu prizmatik gradyan yedek zemini görünür.

### 6.3 Alternatif Metin (`alt`) Kuralları

- Bilgilendirici her görsel (oyun kapakları, blog kapak illüstrasyonları, proje ekran görüntüleri) sahneyi veya proje arayüzünü kısa ve anlamlı biçimde betimleyen yerelleştirilebilir `alt` metnine sahip olmalıdır (örn. `games/index.html` içindeki mevcut boş `alt=""` anlamlı açıklamayla güncellenir).
- Yalnızca saf dekoratif arka plan dokuları, vitray süslemeleri ve metinle zaten ifade edilen yan ikonlar `alt=""` ve `aria-hidden="true"` alır.

---

## 7. Ölçülebilir Tasarım Kabul Kriterleri

Uygulama görevlerinin (`Ready for Review` → `Approved`) geçebilmesi için aşağıdaki ölçülebilir kriterler doğrulanmalıdır:

1. **Tema ve Kontrast**:
   - **Ana web sitesi** (`games/index.html`, `blog.html`, `blog/*.html`, `projects.html`, `index.html` yedek görünümü): Koyu Mor (*Midnight Prism*) ve Açık Lavanta (*Sunlit Watercolor*) temaları eksiksiz çalışır; tercih `fy_portfolio_state` ile kalıcıdır.
   - ***Butterfly Effect* (`games/butterfly-effect/`)**: Ayrı bir değişiklik onaylanmadıkça mevcut koyu atmosferik temasını korur; ana site tema geçişinden olumsuz etkilenmez.
   - **Kontrast doğrulaması**: Bölüm 2.4'teki statik renk çifti hesapları temel alınır; buna ek olarak yarı saydam cam yüzeyler, gradyanlar, görsel üstü bindirmeler (*image overlays*), `:hover` / `:active` / `:focus-visible` durumları ve gerçek tarayıcıda işlenen bileşenler tarayıcı denetimiyle WCAG 2.1 AA eşikleri (normal metin `>= 4.5:1`, büyük metin ve etkileşimli sınırlar/odak `>= 3.0:1`) açısından ayrıca doğrulanır.
2. **Responsive, Sıfır Taşma ve Başlık Bütünlüğü**:
   - `320px`, `375px`, `430px`, `768px`, `1280px` ve `1920px` genişliklerinin tamamında `document.documentElement.scrollWidth <= window.innerWidth` sağlanır (istenmeyen yatay taşma `0 px`).
   - Özgün makale başlıkları hiçbir genişlikte görsel olarak kırpılmaz (`ellipsis` / `line-clamp` / taşma kesmesi yoktur).
   - Bağımsız etkileşimli kontrollerde `44×44 px` proje dokunma hedefi sağlanır (WCAG 2.1 AA ayrımı gözetilerek satır içi metin/makale bağlantıları için istisna uygulanır).
3. **Erişilebilirlik ve Hareket**:
   - Tüm sayfalarda yalnızca klavye (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) ile tüm kontrollere ulaşılabilir ve `:focus-visible` halkası açıkça görünür.
   - Her sayfada tek `<h1>` ve anlamlı başlık hiyerarşisi (`h1 → h2 → h3`) bulunur; `.skip-link` çalışır.
   - `@media (prefers-reduced-motion: reduce)` etkinleştirildiğinde tüm animasyon ve geçişler devre dışı kalır.
   - Tüm içerik görsellerinde anlamlı `alt` metni, `width`/`height` öznitelikleri ve dosya boyutu bütçesi (`<= 120–220 KB`) doğrulanır.
4. **İçerik Bütünlüğü (Ön Koşul) ve İşlevsel Regresyon**:
   - **Uygulama öncesi ön koşul**: Özgün blog HTML dosyalarını değiştirecek herhangi bir görev başlamadan önce, 14 özgün makalenin başlık ve metinleri için otomatik içerik bütünlüğü referansı (*baseline*) ve doğrulama betiği kurulmuş ve doğrulanmış olmalıdır.
   - Blog sayfalarını etkileyen her değişiklik sonrasında çalıştırılan otomatik içerik bütünlüğü kontrolünde 14 özgün blog başlığı ve metninde **0 beklenmeyen değişiklik** raporlanır (çeviriler orijinallerden ayrı karşılaştırılır).
   - Blog arama, kategori filtreleme (`all/dusunce/akademik/muh`), sıralama (`date/title/read`), okuma ilerleme çubuğu, TOC, okuma süresi, duyurular, sonraki/önerilen yazılar ve 2 PDF bağlantısı/indirmesi sorunsuz çalışır.
   - 9 portfolyo projesinin tüm bağlantıları ve başlık/açıklamaları eksiksiz korunur; uydurma başarı yoktur.
   - `Butterfly Effect` oyunu tüm görünümleriyle (`library`, `play`, `timeline`, `settings`) çalışır; mevcut `localStorage['butterfly-effect:v1']` kayıtları veri kaybı olmadan okunur.
   - Mevcut public URL'ler, `robots.txt`, `sitemap.xml` ve `googlee5bff1a0675ba60a.html` değişmez.
5. **Yerelleştirme ve RTL**:
   - **Ana web sitesi**: `TR`, `EN` ve `DE` geçişleri tüm ana site sayfalarında kırılma veya taşma olmadan çalışır; tarayıcıda `<html dir="rtl">` simülasyonunda navigasyon, kartlar, kenarlıklar, yönlü oklar ve okuma sütunu düzeni bozulmadan aynalanır.
   - ***Butterfly Effect***: Ayrı bir görev onaylanmadıkça mevcut `TR / EN` dil desteği ve oyun içi dil seçicisi korunur (oyun içi `DE` desteği bu tasarım sisteminin kabul kriteri değildir).

---

## 8. Paralel Ajan Geliştirme İçin Arayüz ve Dosya Sahipliği Sözleşmeleri

`AGENTS.md` ve `WEB-001` (#2) koordinasyon ilkeleri uyarınca ortak dosyalar aynı anda birden fazla ajan tarafından düzenlenemez. Paralel geliştirme aşağıdaki kesin sınırlarla yürütülür:

### 8.1 Rol ve Dosya Sahipliği Matrisi

| Ajan | Sorumluluk Alanı | Birincil Dosya Sahipliği | Dokunmayacağı Alanlar |
| --- | --- | --- | --- |
| **ChatGPT** | Mimari koordinasyon, issue planlama, teknik inceleme | GitHub Issues, mimari kararlar, inceleme notları | Doğrudan kaynak kod / görsel üretimi |
| **Antigravity** | Görsel tasarım sistemi, CSS mimarisi, özgün illüstrasyonlar, responsive düzen | `DESIGN.md`, `styles.css` (görsel katman ve tokenlar), `assets/img/**`, sayfa içi görsel düzen sınıfları (`.fyd-*`, `.card-cover`, `.project-media`) | `script.js` iş mantığı, `assets/announcements.js`, `games/butterfly-effect/js/*`, `data/i18n/*.json` çeviri metinleri, özgün blog metinleri, CI/test betikleri |
| **Codex** | İşlevsellik, güvenlik, yerelleştirme, otomasyon ve regresyon testleri | `script.js`, `assets/announcements.js`, `data/i18n/*.json`, `data/announcements.*.json`, `games/butterfly-effect/js/*` (gerekirse), içerik bütünlüğü & test/CI betikleri | Görsel token değerleri ve illüstrasyon dosyaları |

> **Ortak HTML Dosyaları (`index.html`, `games/index.html`, `blog.html`, `blog/*.html`, `projects.html`) İçin Sıralı Kural**: Aynı HTML dosyasında aynı anda yalnızca **tek bir aktif görev/ajan** çalışır. Örneğin `Codex` semantik/i18n/erişilebilirlik DOM kancalarını hazırlayıp merge ettikten sonra `Antigravity` görsel sınıfları ve kapak görsellerini bağlar (veya ayrı sayfa dilimleri ayrı issue'larla paylaşılır).

### 8.2 Arayüz Sözleşmeleri (`Existing` vs `Proposed`)

Ajanların mevcut çalışan kodu kırmadan paralel çalışabilmesi için **mevcut sözleşmeler** ile **önerilen gelecek iyileştirmeler** kesin olarak ayrılır:

#### 8.2.1 Mevcut Değişmez Arayüz Sözleşmeleri (*Existing Interface Contracts*)

Mevcut kod tabanında aktif olan ve kırılmadan korunması gereken kontratlar:

1. **Tema & Dil Durumu (`localStorage` ve DOM)**:
   - Ana site deposu: `fy_portfolio_state` → `{ "theme": "dark" | "light", "lang": "tr" | "en" | "de" }`
   - Oyun deposu: `butterfly-effect:v1` → `{ "lang", "active", "progress" }` (şema değişmez)
   - Ana site tema DOM anahtarı: `body.light` (yoksa varsayılan koyu tema)
   - Ana site dil DOM anahtarı: `document.documentElement.lang` (`tr | en | de`)
   - Oyun dil & yön DOM anahtarları: `games/butterfly-effect/js/app.js` içinde `document.documentElement.lang` ve `document.documentElement.dir`
   - Mevcut özel olay: `document.dispatchEvent(new CustomEvent('i18n:lang-changed', { detail: { lang } }))` — **şu anda yalnızca `detail.lang` alanını taşır** (`script.js` üretir, `assets/announcements.js` dinler).
2. **Mevcut JS Davranış Kancaları (`Codex` sahiplenir; `Antigravity` kaldırmaz veya yeniden adlandırmaz)**:
   - Global: `body[data-page]`, `[data-i18n]`, `[data-i18n-attr]`, `.toggle.lang`, `.toggle.theme`, `#announcements[data-limit]`
   - Blog listesi: `#blog-grid`, `[data-card]`, `data-cat`, `data-title`, `data-date`, `data-read`, `[data-chip]`, `#search`, `#sortBy`
   - Blog yazısı: `.progress .bar`, `.toc`, `.toc nav`, `[data-reading-time]`, `[data-share]`, `#sonrakiYazi`, `#onerilenler`, `.i18n-link-or-pdf` (`data-open-href`, `data-download-href`, `a.open`, `a.download`)
   - Oyun: `#app`, `#nav`, `#language`, `#tagline`, `#notice`, `#portfolioLabel`, `#siteBlogLabel`, `#siteProjectsLabel`, `#langLabel`

#### 8.2.2 Önerilen Geriye Dönük Uyumlu İyileştirmeler (*Proposed Future Contracts*)

Aşağıdaki iyileştirmeler mevcut kodda henüz bulunmayan, uygulama görevlerinde açık onay ve ajan koordinasyonuyla geriye dönük uyumlu olarak eklenmesi önerilen genişletmelerdir:

1. **`i18n:lang-changed` olay genişletmesi (`Codex`)**: Mevcut `detail.lang` alanı aynen korunarak isteğe bağlı `detail.dir` (`'ltr' | 'rtl'`) alanının eklenmesi (`{ detail: { lang, dir } }`); eski dinleyiciler `detail.lang` okumaya devam eder.
2. **Ana site `dir` senkronizasyonu (`Codex`)**: Ana sitede dil değişiminde `document.documentElement.dir` özniteliğinin (`ltr` / `rtl`) otomatik güncellenmesi.
3. **`data-theme` seçici desteği (`Codex` + `Antigravity`)**: Mevcut `body.light` sınıfı kaldırılmadan, CSS tarafında `body.light, [data-theme="light"]` desteğinin ve isteğe bağlı JS tarafında `data-theme="dark" | "light"` senkronizasyonunun eklenmesi.
4. **Yeni Görsel Sınıflar ve Tokenlar (`Antigravity` sahiplenir; `Codex` iş mantığını bunlara bağlamaz)**:
   - Yeni görsel sınıflar `.fyd-*` ön ekiyle veya anlamsal görsel bileşen adlarıyla (`.card-cover`, `.project-media`, `.fyd-announcements-banner`, `.fyd-portfolio-grid`, `.fyd-games-grid`, `.skip-link`) tanımlanır.
   - Tüm renk, boşluk ve tipografi kuralları Bölüm 2'deki CSS custom property tokenlarından okunur; bileşenlere sabit hex renk yazılmaz.

#### 8.2.3 Önerilen Uygulama Sırası ve Ön Koşul Kapıları

- **Faz 0 (Zorunlu Ön Koşullar)**:
  1. `WEB-005` (`DESIGN.md`) teknik lider onayı.
  2. **Otomatik İçerik Bütünlüğü Kapısı (`Codex`)**: 14 özgün blog makalesinin başlık ve metin referansını (*baseline*) ve otomatik doğrulama betiğini oluşturup doğrulamak. **Bu ön koşul tamamlanmadan özgün blog HTML dosyalarını (`blog.html`, `blog/*.html`) değiştiren hiçbir uygulama görevi başlatılamaz.**
- **Faz 1**: Ortak `styles.css` token & bileşen temelinin kurulması (`Antigravity`) + i18n/RTL/erişilebilirlik DOM & JS iyileştirmeleri (`Codex`) — ayrı branch ve sıralı entegrasyon.
- **Faz 2**: Özgün 14 blog kapağı ve portfolyo görsellerinin üretimi/optimizasyonu (`Antigravity`) ile paralel otomatik regresyon/kontrast/içerik test paketi (`Codex`).
- **Faz 3**: Sayfa entegrasyonları (`Games`, `Blog`, `Portfolio`), 6 test genişliğinde ve gerçek tarayıcıda kontrast/erişilebilirlik doğrulaması ve teknik liderin nihai insan onayı.
