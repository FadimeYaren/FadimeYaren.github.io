'use strict';
const byId = id => document.getElementById(id);
const form = byId('post'), fields = form.elements, paper = byId('paper');
const statusText = text => { byId('status').textContent = text; };
const canvas = document.createElement('canvas');
canvas.width = 1200;
canvas.height = 675;
let source, cover = '', auto = true, serial = 0;
const today = new Date();
fields.date.value = new Date(+today - today.getTimezoneOffset()*60000).toISOString().slice(0,10);

function slug(title) {
  return title.toLowerCase().replaceAll('ı','i').normalize('NFD').replace(/[\u0300-\u036f]/g,'')
    .replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').replace(/^(?=\d)/,'yazi-').slice(0,90);
}
function add(parent, tag, text='') {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}
function inline(parent, text) {
  for (const token of text.split(/(\*\*[^*\n]+\*\*|\*[^*\n]+\*)/)) {
    if (/^\*\*[^*]+\*\*$/.test(token)) add(parent,'strong',token.slice(2,-2));
    else if (/^\*[^*]+\*$/.test(token)) add(parent,'em',token.slice(1,-1));
    else parent.append(token);
  }
}
function render() {
  const d = Object.fromEntries(new FormData(form));
  if (auto) fields.slug.value = slug(d.title);
  paper.replaceChildren();
  paper.lang = d.lang;
  const content = document.createElement('div');
  for (const block of d.body.trim().split(/\n[ \t]*\n+/)) {
    const lines = block.split('\n');
    const list = lines.every(s=>s.startsWith('- ')) ? 'ul' :
      lines.every(s=>/^\d+\. /.test(s)) ? 'ol' : '';
    if (list) {
      const node = add(content,list);
      for (const line of lines) inline(add(node,'li'),line.slice(line.indexOf(' ')+1));
    } else {
      const prefix = block.match(/^(### |## |> )/)?.[0] || '';
      inline(add(content,({'### ':'h3','## ':'h2','> ':'blockquote'})[prefix] || 'p'),block.slice(prefix.length));
    }
  }
  const words = [...content.querySelectorAll('p,li,h2,h3,blockquote')]
    .reduce((n,e)=>n+(e.textContent.match(/\S+/g)||[]).length,0);
  const read = Math.max(1,Math.round(words/200));
  byId('count').textContent = words+' kelime · '+read+' dk · '+(cover ? Math.floor(cover.split(',')[1].length*3/4)+' bayt' : 'Kapak seçilmedi');
  const card = paper.classList.contains('card');
  function picture() {
    if (cover) {
      const img = add(paper,'img');
      img.src = cover;
      img.alt = d.alt;
    }
  }
  if (card) picture();
  add(paper,'h2',d.title || 'Yazı başlığı');
  add(paper,'div',[d.date,read+' dk',fields.category.selectedOptions[0]?.text,d.tags].filter(Boolean).join(' · '));
  if (card) add(paper,'p',d.description || d.title);
  else { picture(); paper.append(content); }
}
function crop() {
  if (!source) return;
  const w=source.naturalWidth,h=source.naturalHeight;
  const factor=Math.max(1200/w,675/h)*Number(byId('zoom').value);
  const ctx=canvas.getContext('2d',{alpha:false});
  ctx.fillStyle='#291850';
  ctx.fillRect(0,0,1200,675);
  ctx.drawImage(source,(1200-w*factor)*byId('x').value/100,(675-h*factor)*byId('y').value/100,w*factor,h*factor);
  cover='';
  for (let q=94;q>=10;q-=4) {
    const data=canvas.toDataURL('image/webp',q/100);
    if (data.startsWith('data:image/webp;base64,') && atob(data.split(',')[1]).length<=120000) {
      cover=data;
      break;
    }
  }
  statusText(cover ? 'Kapak hazır · 1200 × 675 WebP' : 'Kapak bütçeyi aşıyor. Başka bir görsel seçin.');
  render();
}
async function load(file, draft=false) {
  if (!file) return;
  const id=++serial;
  source=null;
  cover='';
  render();
  try {
    if (!file.size || file.size > (draft ? 1000000 : 10000000)) throw Error('Dosya boyutu geçersiz.');
    const data=draft ? JSON.parse(await file.text()) : null;
    if (draft && (!data || typeof data.cover!=='string' ||
        [...form.querySelectorAll('[name]')].some(e=>typeof data[e.name]!=='string'))) throw Error('Taslak geçersiz.');
    let src=draft ? data.cover : await new Promise((resolve,reject)=>{
      const reader=new FileReader();
      reader.onload=()=>resolve(reader.result);
      reader.onerror=reject;
      reader.readAsDataURL(file);
    });
    let img=null;
    if (src) {
      if (!/^data:image\/(png;base64,iVBORw0KGgo|jpeg;base64,\/9j\/|webp;base64,UklGR)/.test(src))
        throw Error('Yalnız PNG, JPEG veya WebP seçin.');
      img=new Image();
      img.src=src;
      await img.decode();
      if (img.naturalWidth*img.naturalHeight>24000000) throw Error('Görsel 24 MP sınırını aşıyor.');
    }
    if (serial!==id) return;
    byId('zoom').value=1;
    byId('x').value=byId('y').value=50;
    source=img;
    if (draft) {
      for (const e of form.querySelectorAll('[name]')) e.value=data[e.name];
      auto=!data.slug || data.slug===slug(data.title);
      cover=src;
      statusText('Taslak açıldı.');
      render();
    } else crop();
  } catch (e) { statusText('Açılamadı. '+e.message); }
}
function download(ready) {
  const data={...Object.fromEntries(new FormData(form)),cover};
  if (ready && (!cover || !data.title.trim() || !data.body.trim() || !data.alt.trim() ||
      !/^data:image\/webp;base64,/.test(cover) || !data.tags.split(',').every(t=>t.trim()))) {
    statusText('Yazı, etiket, WebP kapak ve açıklamasını kontrol edin.');
    return;
  }
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([JSON.stringify(data)],{type:'application/json'}));
  link.download=(slug(data.slug)||'yazi')+(ready ? '.post.json' : '.draft.json');
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),10000);
  statusText(ready?'Paket indirildi. Yerel ön kontrol ve yazar onayı bekleniyor.':'Taslak indirildi.');
}
byId('open').onclick=()=>byId('load').click();
byId('load').onchange=e=>load(e.target.files[0],true);
byId('image').onchange=e=>load(e.target.files[0]);
byId('drop').ondragover=e=>e.preventDefault();
byId('drop').ondrop=e=>{e.preventDefault();load(e.dataTransfer.files[0]);};
form.oninput=e=>{
  if (e.target===fields.slug) auto=false;
  if(e.target.type==='range') crop();
  else render();
};
for(const id of ['card','phone','dark']) byId(id).onclick=e=>{
  e.currentTarget.setAttribute('aria-pressed',paper.classList.toggle(id));
  render();
};
byId('save').onclick=()=>download(false);
form.onsubmit=e=>{e.preventDefault();download(true);};
render();
