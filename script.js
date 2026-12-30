(function(){
  const STATE_KEY = 'fy_portfolio_state';
  const languages = ['tr', 'en', 'de'];
  const state = { theme: 'dark', lang: 'tr' };

  function saveState() {
    try {
      localStorage.setItem(STATE_KEY, JSON.stringify(state));
    } catch {
      // Keep controls usable in memory when storage is unavailable.
    }
  }

  let raw;
  try {
    raw = localStorage.getItem(STATE_KEY);
  } catch {
    // A failed read must not overwrite an existing preference.
  }
  if (raw != null) {
    try {
      const saved = JSON.parse(raw);
      if (saved?.theme === 'light') state.theme = 'light';
      if (languages.includes(saved?.lang)) state.lang = saved.lang;
      // The deferred announcements script also reads this record directly.
      if (saved?.theme !== state.theme || saved?.lang !== state.lang) saveState();
    } catch {
      saveState();
    }
  }
  document.documentElement.lang = state.lang;

  function applyTheme() {
    const light = state.theme === 'light';
    document.documentElement.dataset.theme = state.theme;
    document.body.classList.toggle('light', light);
    document.querySelectorAll('.toggle.theme').forEach(button => {
      button.classList.toggle('light', light);
      button.setAttribute('aria-pressed', String(light));
    });
  }

  async function applyLanguage() {
    const { lang } = state;
    const dir = 'ltr';
    document.documentElement.lang = lang;
    document.documentElement.dir = dir;

    // buton işaretleri (TR→EN→DE arasında geçiş)
    document.querySelectorAll('.toggle.lang').forEach(t => {
      t.classList.toggle('on-en', lang === 'en');
      t.classList.toggle('on-de', lang === 'de');

      // erişilebilirlik için buton etiketi
      const label =
        lang === 'en' ? 'Language: English' :
        lang === 'de' ? 'Sprache: Deutsch' :
        'Dil: Türkçe';
      t.setAttribute('aria-label', label);
    });


    // sayfa adını al (örneğin index.html, blog.html)
    const page = (document.body.dataset.page ||
                  (location.pathname.split('/').pop() || 'index')
                  .replace(/\.html?$/,''));

    // sözlükleri yükle
    async function loadJSON(url){
      try {
        const res = await fetch(url, {cache:'no-store'});
        if(res.ok) return await res.json();
      } catch {}
      return {};
    }

    // sözlük fetch’leri:
    const common   = await loadJSON(new URL(`/data/i18n/common.${lang}.json`, location.origin).href);
    if (lang !== state.lang) return;
    document.querySelectorAll('.toggle.theme').forEach(button => {
      const fallback = { tr: 'Açık tema', en: 'Light theme', de: 'Helles Design' };
      button.setAttribute('aria-label', common?.toggle_theme_label || fallback[lang]);
    });
    const pageDict = await loadJSON(new URL(`/data/i18n/${page}.${lang}.json`, location.origin).href);

    // A later language selection may have finished loading first.
    if (lang !== state.lang) return;
    const dict = {...common, ...pageDict};

    // sayfadaki [data-i18n] öğelerini güncelle
    // ==== gelişmiş i18n sistemi (nested key + attribute desteği) ====
    function getDeep(obj, path) {
      return path.split('.').reduce((o, k) => (o && o[k] != null ? o[k] : undefined), obj);
    }

    // PDF/Link satırlarını (i18n + href) hydrate et
  function hydrateLinkOrPdf(){
    // alt dizin güvenliği: <base> varsa onu baz al
    const baseURL = document.querySelector('base')?.href || (new URL('.', location.href)).href;

    document.querySelectorAll('.i18n-link-or-pdf').forEach(row=>{
      const aOpen = row.querySelector('a.open');
      const aDl   = row.querySelector('a.download');

      // data-* kaynakları
      const openHref = row.dataset.openHref;
      const dlHref   = row.dataset.downloadHref || openHref;

      if (aOpen && openHref){
        // new URL ile normalize → hem mutlak hem göreli çalışır
        aOpen.href = new URL(openHref, baseURL).href;
        aOpen.target = '_blank';
        aOpen.rel = 'noopener';
      }
      if (aDl && dlHref){
        aDl.href = new URL(dlHref, baseURL).href;
        aDl.setAttribute('download', ''); // her dilde indir tetiklesin
      }
    });
  }


    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.dataset.i18n;
      const val = getDeep(dict, key);
      if (val == null) return;

      // attribute çevirisi gerekiyorsa (örn. placeholder, aria-label)
      const attrs = (el.dataset.i18nAttr || '').trim();
      if (attrs) {
        attrs.split(/\s+/).forEach(attr => {
          el.setAttribute(attr, val);
        });
      } else {
        el.textContent = val;
      }
    });


    const dates = new Intl.DateTimeFormat(lang, { dateStyle: 'medium', timeZone: 'UTC' });
    document.querySelectorAll('[data-card][data-date][data-read]').forEach(card => {
      const date = card.querySelector('time[datetime]');
      const minutes = card.querySelector('[data-card-minutes]');
      if (date) date.textContent = dates.format(new Date(card.dataset.date));
      if (minutes && dict.card_minutes) minutes.textContent = dict.card_minutes.replace('{n}', card.dataset.read);
    });

    document.querySelectorAll('time[data-written]').forEach(el => {
      el.textContent = new Intl.DateTimeFormat(lang, { dateStyle: 'long', timeZone: 'UTC' })
        .format(new Date(el.dateTime));
    });
    const metaTime = document.querySelector('[data-reading-time]');
    if (metaTime && dict.reading_time) {
      const text = document.querySelector('.content')?.innerText || '';
      const minutes = Math.max(1, Math.round(text.trim().split(/\s+/).length / 200));
      metaTime.textContent = dict.reading_time.replace('{n}', minutes);
    }

    // Dili diğer scriptlere bildir (örneğin announcements yeniden yüklesin)
    document.dispatchEvent(new CustomEvent('i18n:lang-changed', { detail: { lang, dir } }));
    hydrateLinkOrPdf();

  };


  function setupToc(nav, hasLinks) {
    const box = nav.closest('.toc');
    box.hidden = !hasLinks;
    if (!hasLinks) return;

    const button = box.querySelector('button[data-toc-toggle]');
    const toggle = button || box.querySelector('h3');
    if (!toggle) return;
    const desktop = window.matchMedia('(min-width: 1024px)');
    nav.id ||= 'article-toc';

    function setOpen(open) {
      box.classList.toggle('open', open);
      nav.hidden = !open;
      if (button || !desktop.matches) {
        toggle.setAttribute('aria-controls', nav.id);
        toggle.setAttribute('aria-expanded', String(open));
      } else {
        toggle.removeAttribute('aria-controls');
        toggle.removeAttribute('aria-expanded');
      }
    }

    function syncMode() {
      if (button) {
        button.disabled = desktop.matches;
      } else if (desktop.matches) {
        toggle.removeAttribute('role');
        toggle.removeAttribute('tabindex');
      } else {
        toggle.setAttribute('role', 'button');
        toggle.tabIndex = 0;
      }
      if (!desktop.matches && nav.contains(document.activeElement)) toggle.focus();
      setOpen(desktop.matches);
    }

    function activate() {
      if (!desktop.matches) setOpen(nav.hidden);
    }
    toggle.addEventListener('click', activate);
    if (!button) {
      toggle.addEventListener('keydown', event => {
        if (!desktop.matches && (event.key === 'Enter' || event.key === ' ')) {
          event.preventDefault();
          activate();
        }
      });
    }
    desktop.addEventListener('change', syncMode);
    syncMode();
  }

  document.addEventListener('DOMContentLoaded', async ()=>{

    document.querySelectorAll('.toggle.theme .icon, .toggle.lang .face').forEach(el => {
      el.setAttribute('aria-hidden', 'true');
    });
    document.querySelectorAll('.toggle.theme').forEach(button => {
      button.addEventListener('click', () => {
        state.theme = state.theme === 'light' ? 'dark' : 'light';
        saveState();
        applyTheme();
      });
    });
    document.querySelectorAll('.toggle.lang').forEach(button => {
      button.addEventListener('click', () => {
        state.lang = languages[(languages.indexOf(state.lang) + 1) % languages.length];
        saveState();
        applyLanguage();
      });
    });

    applyTheme();
    await applyLanguage();

    // blog list filters
    const chips  = document.querySelectorAll('[data-chip]');
    const search = document.querySelector('#search');
    const grid   = document.querySelector('#blog-grid');
    const cards  = Array.from(document.querySelectorAll('[data-card]')); // Array olarak tut
    const sortBySel = document.querySelector('#sortBy');

    function sortCards(){
      if(!grid) return;
      const val = sortBySel?.value || 'date:desc';
      const [key, dir] = val.split(':'); // key = 'date'|'title'|'read' ; dir='asc'|'desc'
      const m = dir === 'asc' ? 1 : -1;

      const getKey = (card)=>{
        switch(key){
          case 'title': return (card.dataset.title || card.querySelector('h3')?.textContent || '').toLowerCase();
          case 'read':  return parseInt(card.dataset.read || '0', 10) || 0;
          case 'date': {
            const d = card.dataset.date ? new Date(card.dataset.date) : new Date(0);
            return d.getTime();
          }
          default: return 0;
        }
      };

      const sorted = cards.slice().sort((a,b)=>{
        const ka = getKey(a), kb = getKey(b);
        if (typeof ka === 'string' && typeof kb === 'string') {
          return ka.localeCompare(kb, 'tr') * m;
        }
        return (ka > kb ? 1 : ka < kb ? -1 : 0) * m;
      });

      // DOM'u yeni sırada yeniden ekle
      sorted.forEach(el => grid.appendChild(el));
    }

    function applyFilters(){
      const activeCat = document.querySelector('.chip.active')?.dataset.chip || 'all';
      const q = (search?.value || '').trim().toLocaleLowerCase('tr');

      // Önce sıralamayı uygula, sonra görünürlük filtreleri
      sortCards();

      cards.forEach(card => {
        const cat  = card.dataset.cat;
        const text = (card.textContent || '').toLocaleLowerCase('tr');
        const matchCat = (activeCat==='all' || activeCat===cat);
        const matchQ = q.startsWith('#')
          ? [...card.querySelectorAll('.tag')].some(tag => tag.textContent.trim().toLocaleLowerCase('tr') === q.slice(1))
          : text.includes(q);
        card.style.display = (matchCat && matchQ) ? '' : 'none';
      });
    }

    function selectCategory(selected) {
      chips.forEach(chip => {
        const active = chip === selected;
        chip.classList.toggle('active', active);
        chip.setAttribute('aria-pressed', String(active));
      });
    }

    // Support the previous tab markup until all pages use native buttons.
    if (chips.length) {
      chips[0].closest('[role="tablist"]')?.setAttribute('role', 'group');
      selectCategory(document.querySelector('[data-chip].active') || chips[0]);
      chips.forEach(chip => {
        if (chip.getAttribute('role') === 'tab') {
          chip.removeAttribute('role');
          chip.removeAttribute('aria-selected');
        }
        chip.addEventListener('click', () => {
          selectCategory(chip);
          applyFilters();
        });
      });
    }
    if (search) search.addEventListener('input', applyFilters);
    if (sortBySel) sortBySel.addEventListener('change', applyFilters);

    applyFilters(); // ilk yüklemede hem sıralama hem filtre

    // blog post enhancements
    const progressBar = document.querySelector('.progress .bar');
    const article = document.querySelector('.post article');
    if (progressBar && article) {
      function updateProgress() {
        const rect = article.getBoundingClientRect();
        const start = window.scrollY + rect.top;
        const range = rect.height - window.innerHeight;
        const offset = window.scrollY - start;
        // A short article is complete as soon as its bottom is in view.
        const fraction = range > 0 ? offset / range : Number(rect.bottom <= window.innerHeight);
        progressBar.style.width = Math.min(1, Math.max(0, fraction)) * 100 + '%';
      }
      document.addEventListener('scroll', updateProgress, { passive: true });
      window.addEventListener('resize', updateProgress);
      const observer = new ResizeObserver(updateProgress);
      observer.observe(article);
      observer.observe(document.body);
      updateProgress();
    }
    // TOC build
    const tocNav = document.querySelector('.toc nav');
    if (tocNav){
      const headings = document.querySelectorAll('.content h2, .content h3');
      headings.forEach((h,i)=>{
        const id = h.id || 'sec-' + (i+1);
        h.id = id;
        const a = document.createElement('a');
        a.href = '#' + id;
        a.textContent = h.textContent;
        a.addEventListener('click', ()=>{ setTimeout(()=>highlightActive(), 150);});
        tocNav.appendChild(a);
      });
      const anchorEls = tocNav.querySelectorAll('a');
      setupToc(tocNav, anchorEls.length > 0);
      function highlightActive(){
        let idx = 0;
        headings.forEach((h,i)=>{ if (h.getBoundingClientRect().top < 120) idx = i; });
        anchorEls.forEach(a=>a.classList.remove('active'));
        if (anchorEls[idx]) anchorEls[idx].classList.add('active');
      }
      document.addEventListener('scroll', highlightActive, {passive:true});
      highlightActive();
    }
    // share copy
    document.querySelector('[data-share]')?.addEventListener('click', async ()=>{
      try{ await navigator.clipboard.writeText(window.location.href); const btn = document.querySelector('[data-share]'); const t=btn.textContent; btn.textContent='Kopyalandı!'; setTimeout(()=>btn.textContent=t, 1200);}catch(e){}
    });
  });

})();

// ========== BLOG.HTML'DEN BESLENEN BASIT RANDOM RECOMMENDER ========== //
(async function(){
  // Blog listesi sayfasında veya hedef divler yoksa çalıştırma
  if (location.pathname.endsWith('/blog.html')) return;
  const lang = document.documentElement.lang;
  const locale =
    lang === 'en' ? 'en-US' :
    lang === 'de' ? 'de-DE' : 'tr-TR';

  const $rec  = document.getElementById('onerilenler');
  const $next = document.getElementById('sonrakiYazi');
  if (!$rec && !$next) return;

  // 1) blog.html'i çek ve kartlardan veri çıkar
  let html;
  try {
    const res = await fetch('/blog.html', { cache: 'no-store' });
    html = await res.text();
  } catch(e) {
    console.warn('blog.html alınamadı:', e);
    return;
  }

  const dom = new DOMParser().parseFromString(html, 'text/html');
  const cards = [...dom.querySelectorAll('article.card[data-card]')];

  const posts = cards.map(card => {
    const title = card.getAttribute('data-title')?.trim() || card.querySelector('h3')?.textContent?.trim() || '';
    const date  = card.getAttribute('data-date')?.trim() || '';
    const cat   = card.getAttribute('data-cat')?.trim() || '';
    const read  = Number(card.getAttribute('data-read') || '0');
    const href  = card.querySelector('.btn-row a[href]')?.getAttribute('href') || '#';
    const url   = new URL(href, location.origin).pathname; // normalleştir
    const tags  = [...card.querySelectorAll('.meta .tag')].map(t => t.textContent.trim());
    const excerpt = card.querySelector('p')?.textContent?.trim() || '';
    return { title, date, category:cat, read, url, tags, excerpt };
  }).filter(p => p.url && p.url !== '#');

  if (!posts.length) return;

  // 2) Mevcut yazıyı URL'den bul
  const path = location.pathname; // örn: /blog/MuhendisligeTanimsalBirGiris.html
  let me = posts.find(p => path.endsWith(p.url) || p.url.endsWith(path) || p.url === path);
   if (!me) {
    // URL eşlemesi hassassa basitleştir: sadece dosya adını karşılaştır
    const file = path.split('/').pop();
    const alt = posts.find(p => p.url.split('/').pop() === file);
    if (!alt) return;
    me = alt; 
  }

  // 3) Önerilenler: rastgele 3 (kendisi hariç)
  const others = posts.filter(p => p.url !== me.url);
  const recommended = others.sort(() => Math.random() - 0.5).slice(0, 3);

  // 4) Sonraki: tarihe göre sıradaki (wrap-around)
  const ordered = [...posts].sort((a,b) => {
    const ad = a.date ? +new Date(a.date) : 0;
    const bd = b.date ? +new Date(b.date) : 0;
    return ad - bd; // eski -> yeni
  });
  const idx = ordered.findIndex(p => p.url === me.url);
  const nextPost = ordered[(idx + 1 + ordered.length) % ordered.length];

  // Recommendations are plain text, even when the author included markup examples.
  function plain(value) {
    const span = document.createElement('span');
    span.textContent = value;
    return span.innerHTML;
  }

  // 5) Render — Önerilenler
  if ($rec && recommended.length) {
    $rec.innerHTML = `
      <h3 style="margin:8px 0 6px;">Önerilenler</h3>
      ${recommended.map(p => `
        <a class="card" href="${p.url}">
          <div class="title" style="font-weight:600;margin:8px 0 4px;">${plain(p.title)}</div>
          <div class="excerpt" style="font-size:.9rem;opacity:.8;">${plain(p.excerpt)}</div>
          <div class="meta" style="font-size:.85rem;opacity:.7;margin-top:6px;">
            ${p.date ? ` • ${new Date(p.date).toLocaleDateString(locale)}` : ''}
          </div>
        </a>
      `).join('')}
    `;
  }

  // 6) Render — Sonrakine Geç
  // ---- Sonrakine Geç ----
  if ($next && nextPost) {
    $next.innerHTML = `
      <h3 style="margin:8px 0 6px;">Sonrakine geç</h3>
      <div class="card">
        <div class="title">${plain(nextPost.title)}</div>
        <a class="btn" href="${nextPost.url}" aria-label="Sonraki yazıya geç">
          Devam et →
        </a>
      </div>
    `;
  }
})();
