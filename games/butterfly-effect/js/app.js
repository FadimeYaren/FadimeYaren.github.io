(() => {
'use strict';
const E=BE.Engine, KEY='butterfly-effect:v1', app=document.querySelector('#app'), notice=document.querySelector('#notice'), sel=document.querySelector('#language');
let stored={}, storageOK=true;try{stored=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch{storageOK=false;}
const graphs=Object.values(BE.stories).sort((a,b)=>a.number-b.number);
let lang=BE.languages[stored.lang]?stored.lang:(navigator.language.toLowerCase().startsWith('tr')?'tr':'en');
if(!BE.languages[lang])lang=Object.keys(BE.languages)[0];
let active=graphs.find(g=>g.id===stored.active)?.id||graphs[0]?.id, view='library', newEnding=false, newClue=false, toastTimer;
const progress=Object.fromEntries(graphs.map(g=>[g.id,E.normalize(g,stored.progress?.[g.id])]));
const t=k=>BE.languages[lang]?.strings[k]??BE.languages.en?.strings[k]??BE.languages.tr?.strings[k]??k;
const textLang=g=>[lang,g.defaultLanguage,'en',...Object.keys(BE.translations[g.id]||{})].find(x=>BE.translations[g.id]?.[x]);
const texts=g=>BE.translations[g.id]?.[textLang(g)];
const current=()=>BE.stories[active];
function save(){try{localStorage.setItem(KEY,JSON.stringify({lang,active,progress}));storageOK=true}catch{storageOK=false;}}
function toast(s){notice.textContent=s;notice.classList.add('visible');clearTimeout(toastTimer);toastTimer=setTimeout(()=>notice.classList.remove('visible'),3000)}
function el(tag,cls='',value){const e=document.createElement(tag);if(cls)e.className=cls;if(value!==undefined)e.textContent=value;return e}
function btn(value,fn,cls=''){const b=el('button','button '+cls,value);b.type='button';b.addEventListener('click',fn);return b}
function art(src,cls=''){const img=el('img',cls);img.src=src;img.alt='';img.decoding='async';img.addEventListener('error',()=>img.classList.add('missing'));return img}
function sectionTitle(title,sub){const h=el('div','section-title');h.append(el('h2','',title),el('p','muted',sub));return h}
function stats(g,p){const x=el('div','stats');x.append(el('span','','✧ '+t('endings')+' '+p.endings.length+'/'+E.endings(g).length),el('span','','◈ '+t('clues')+' '+p.clues.length+'/'+g.clues.length));return x}
function fallback(g){return textLang(g)!==lang?el('p','fallback',t('fallback')):null}
function show(v,focus=true){view=v;render();if(focus){app.focus({preventScroll:true});window.scrollTo({top:0,behavior:'instant'});}}
function begin(g,restart=false){active=g.id;const p=progress[active];if(restart&&p.current&&!g.nodes[p.current].ending&&!confirm(t('restartConfirm')))return;if(!p.current||restart||g.nodes[p.current].ending)E.start(g,p);newEnding=false;newClue=false;save();show('play');}
function library(){app.append(sectionTitle(t('libraryTitle'),t('librarySub')));if(!graphs.length){app.append(el('p','',t('noStory')));return}const grid=el('div','library-grid');for(const g of graphs){const p=progress[g.id],d=texts(g);const card=el('article','story-card');card.append(art(g.cover,'cover'));const inner=el('div','story-copy');inner.lang=textLang(g);inner.append(el('p','eyebrow',t('story')+' '+String(g.number).padStart(2,'0')+' · '+d.genre),el('h3','',d.title),el('p','description',d.description),el('p','muted',d.characters+' · '+g.minutes+' '+t('minute')),stats(g,p));const f=fallback(g);if(f)inner.append(f);const controls=el('div','actions');const running=p.current&&!g.nodes[p.current].ending;controls.append(btn(running?t('resume'):p.current?t('replay'):t('play'),()=>begin(g), 'primary'));if(running)controls.append(btn(t('restart'),()=>begin(g,true)));controls.append(btn(t('timeline'),()=>{active=g.id;save();show('timeline')}));inner.append(controls);card.append(inner);grid.append(card)}const next=el('article','coming');next.append(el('span','ornament','✧'),el('h3','',t('coming')),el('p','muted',t('comingText')));grid.append(next);app.append(grid)}
function play(){const g=current();if(!g){show('library');return}const p=progress[g.id],n=g.nodes[p.current];if(!n){show('library');return}const d=texts(g),s=d.nodes[p.current];const top=el('div','scene-top');top.append(btn('← '+t('back'),()=>show('library')),el('span','muted',d.title+' · '+t('loop')+' '+p.run),btn(t('restart'),()=>begin(g,true)));app.append(top);const panel=el('article','scene'+(n.ending?' ending':''));panel.append(art(n.image,'scene-art'));const copy=el('div','scene-copy');copy.lang=textLang(g);copy.append(el('div','eyebrow',n.ending?(n.secret?'✧ '+t('secret'):t('readEnding')+' '+String(n.ending).padStart(2,'0')):n.time),el('h2','',s.title));if(n.ending)copy.append(el('div','clock',n.time));for(const paragraph of s.body)copy.append(el('p','narrative',paragraph));if(s.quote)copy.append(el('blockquote','',s.quote));const f=fallback(g);if(f)copy.append(f);
 if(n.ending){copy.append(el('p','signal',newEnding?t('discovered'):t('known')));if(!n.secret&&d.loopText)copy.append(el('p','muted',d.loopText));const controls=el('div','actions');controls.append(btn(n.secret?t('replay'):t('rewind'),()=>begin(g,true),'primary'),btn(t('timelineView'),()=>show('timeline')));copy.append(controls);}
 else{if(newClue)copy.append(el('p','signal','◈ '+t('newClue')+(p.clues.length===g.clues.length?' '+t('unlocked'):'')));const choices=E.available(g,p);const choiceList=el('div','choices');choiceList.append(el('p','eyebrow',choices.length>1?t('choice'):t('continue')));for(const [i,c] of choices.entries()){const b=btn('',()=>{const count=p.clues.length;newEnding=E.choose(g,p,c.id);newClue=p.clues.length>count;save();show('play')},'choice '+(c.requires?.length?'special':''));b.append(el('span','choice-letter',c.requires?.length?'✧':String.fromCharCode(65+i)),el('span','choice-text',s.choices[c.id]),el('span','arrow','›'));choiceList.append(b)}copy.append(choiceList);}
 panel.append(copy);app.append(panel,stats(g,p),el('p','save-info',storageOK?t('saved'):t('storageError')));if(p.path.length){const history=el('details','history');history.append(el('summary','',t('path')));const list=el('ol');for(const step of p.path)list.append(el('li','',d.nodes[step.from].choices[step.choice]));history.append(list);app.append(history)} }
function storySelect(onChange){const row=el('label','story-select');row.append(el('span','muted',t('chooseStory')));const s=el('select');for(const g of graphs){const o=el('option','',texts(g).title);o.value=g.id;o.selected=g.id===active;s.append(o)}s.addEventListener('change',()=>{active=s.value;save();onChange()});row.append(s);return row}
// A data-driven visual map: no story-specific coordinates or saved-state changes.
function timelineMap(g,p,d){
 const panel=el('section','timeline-map');
 const head=el('div','timeline-map-head');
 head.append(el('h3','',t('mapTitle')),el('p','muted',t('mapHint')));panel.append(head);
 const legend=el('div','map-legend');
 for(const [cls,key] of [['lit','mapVisited'],['dim','mapHidden'],['end','mapEnding']]){
  const item=el('span','legend-item');item.append(el('i','legend-dot '+cls),el('span','',t(key)));legend.append(item);
 }panel.append(legend);
 const scroller=el('div','map-scroll');scroller.tabIndex=0;scroller.setAttribute('role','region');scroller.setAttribute('aria-label',t('mapTitle'));
 const canvas=el('div','map-canvas');const nodes=[],links=[];let leaves=0,maxDepth=0;
 const cardW=182,cardH=74,stepX=234,stepY=96,pad=18;
 function walk(id,depth,ancestors=new Set()){
  const node=g.nodes[id];if(!node)return null;
  const item={id,node,depth,cycle:ancestors.has(id),children:[]};nodes.push(item);maxDepth=Math.max(maxDepth,depth);
  const next=new Set(ancestors);next.add(id);
  if(!item.cycle){for(const c of node.choices||[]){if((c.requires||[]).some(k=>!p.clues.includes(k)))continue;const child=walk(c.to,depth+1,next);if(child){item.children.push(child);links.push({from:item,to:child,lit:p.edges.includes(id+'|'+c.id)});}}}
  if(item.children.length)item.y=(item.children[0].y+item.children[item.children.length-1].y)/2;
  else item.y=pad+cardH/2+leaves++*stepY;
  item.x=pad+depth*stepX;return item;
 }
 walk(g.start,0);const width=pad*2+maxDepth*stepX+cardW,height=pad*2+cardH+Math.max(0,leaves-1)*stepY;
 canvas.style.minWidth=width+'px';canvas.style.height=height+'px';
 const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox',`0 0 ${width} ${height}`);svg.setAttribute('preserveAspectRatio','none');svg.setAttribute('aria-hidden','true');svg.classList.add('map-lines');
 for(const e of links){const x=e.from.x+cardW,y=e.from.y,x2=e.to.x,y2=e.to.y,m=(x+x2)/2;const path=document.createElementNS(ns,'path');path.setAttribute('d',`M${x} ${y} C${m} ${y},${m} ${y2},${x2} ${y2}`);path.setAttribute('class',e.lit?'map-edge lit':'map-edge');svg.append(path);}canvas.append(svg);
 for(const item of nodes){const {id,node,x,y,cycle}=item;const known=node.ending?p.endings.includes(id):p.visited.includes(id);const card=el('div','map-node '+(known?'seen':'unseen')+(node.ending?' endpoint':'')+(node.secret?' secret-node':''));
  card.style.left=(100*x/width)+'%';card.style.top=(y-cardH/2)+'px';card.style.width=(100*cardW/width)+'%';card.style.height=cardH+'px';
  if(known&&node.image)card.append(art(node.image,'map-thumb'));else {const symbol=el('span','map-symbol',node.ending?'◇':'·');symbol.setAttribute('aria-hidden','true');card.append(symbol);}
  const copy=el('div','map-node-copy');const label=node.ending?(node.secret?t('secret'):'#'+String(node.ending).padStart(2,'0')):known?node.time:'—';
  copy.append(el('small','',label),el('strong','', (cycle?'↻ ':'')+(known?d.nodes[id].title:t('unknown'))));card.append(copy);
  if(known)card.title=d.nodes[id].title;canvas.append(card);
 }scroller.append(canvas);panel.append(scroller);return panel;
}
function openEnding(g,id,d){const n=g.nodes[id],dialog=el('dialog','ending-dialog');dialog.append(art(n.image),el('h2','',d.nodes[id].title));for(const paragraph of d.nodes[id].body)dialog.append(el('p','',paragraph));if(d.nodes[id].quote)dialog.append(el('blockquote','',d.nodes[id].quote));dialog.append(btn(t('close'),()=>dialog.close(),'primary'));dialog.addEventListener('close',()=>dialog.remove());document.body.append(dialog);dialog.showModal();}
function timeline(){
 app.append(sectionTitle(t('timelineTitle'),t('timelineSub')));const g=current();if(!g){app.append(el('p','',t('noStory')));return}
 const p=progress[g.id],d=texts(g),ends=E.endings(g),total=ends.length;
 const hero=el('section','timeline-hero');hero.append(art(g.cover,'timeline-cover'));const intro=el('div','timeline-intro');intro.append(el('p','eyebrow',t('story')+' '+String(g.number).padStart(2,'0')),el('h3','',d.title),storySelect(()=>render()));hero.append(intro);
 const progressRow=el('div','timeline-progress');
 for(const [key,n,totalN] of [['endings',p.endings.length,total],['clues',p.clues.length,g.clues.length]]){const card=el('div','progress-tile');const row=el('div','progress-tile-head');row.append(el('span','',t(key)),el('strong','',n+' / '+totalN));card.append(row);const bar=el('progress','timeline-meter');bar.max=Math.max(1,totalN);bar.value=n;bar.setAttribute('aria-label',t(key));card.append(bar);progressRow.append(card);}
 app.append(hero,progressRow,timelineMap(g,p,d));
 const header=el('div','timeline-section-head');header.append(el('h3','',t('endingCollection')),el('span','muted',p.endings.length+' / '+total));app.append(header);
 const grid=el('div','ending-grid timeline-ending-grid');
 for(const [id,n] of ends){const known=p.endings.includes(id),card=el('article','ending-card '+(known?'found':'locked')+(n.secret?' secret-ending':''));const visual=el('div','ending-visual');if(known)visual.append(art(n.image));else {const lock=el('span','ending-lock','◇');lock.setAttribute('aria-hidden','true');visual.append(lock);}const status=el('span','ending-status',known?'✓ '+t('known'):t('locked'));visual.append(status);card.append(visual);
 const txt=el('div','ending-card-copy');txt.append(el('p','eyebrow',n.secret?'✧ '+t('secret'):'#'+String(n.ending).padStart(2,'0')),el('h3','',known?d.nodes[id].title:t('unknown')));if(known)txt.append(btn(t('viewEnding'),()=>openEnding(g,id,d)));else txt.append(el('p','muted ending-hint',t('endingHint')));card.append(txt);grid.append(card);}
 app.append(grid);const fragments=el('section','fragments timeline-fragments');const fh=el('div','timeline-section-head');fh.append(el('h3','',t('clues')),el('span','muted',p.clues.length+' / '+g.clues.length));fragments.append(fh);const fragmentGrid=el('div','fragment-grid');for(const k of g.clues){const known=p.clues.includes(k),item=el('div','fragment-tile '+(known?'found':''));const symbol=el('span','fragment-symbol',known?'◈':'◇');symbol.setAttribute('aria-hidden','true');item.append(symbol,el('span','',known?d.clueNames[k]:t('unknown')));fragmentGrid.append(item);}fragments.append(fragmentGrid);app.append(fragments);const actions=el('div','actions timeline-actions');actions.append(btn(t('replay'),()=>begin(g,true),'primary'),btn(t('back'),()=>show('library')));app.append(actions);
}
function settings(){app.append(sectionTitle(t('settingsTitle'),t('settingsSub')));const card=el('div','settings-card');card.append(el('p','',t('privacy')));if(current()){card.append(storySelect(()=>render()),btn(t('reset'),()=>{if(confirm(t('resetConfirm'))){progress[active]=E.fresh();save();render();toast(t('resetDone'))}},'danger'))}app.append(card);}
function render(){document.documentElement.lang=lang;document.documentElement.dir=BE.languages[lang].dir;document.querySelector('#tagline').textContent=t('tagline');document.querySelector('#portfolioLabel').textContent=t('games');document.querySelector('#siteBlogLabel').textContent=t('siteBlog');document.querySelector('#siteProjectsLabel').textContent=t('sitePortfolio');document.querySelector('#langLabel').textContent=t('language');sel.value=lang;sel.setAttribute('aria-label',t('language'));for(const b of document.querySelectorAll('#nav button')){b.textContent=t(b.dataset.view);b.classList.toggle('active',b.dataset.view===view);b.setAttribute('aria-pressed',String(b.dataset.view===view))}app.replaceChildren();({library,play,timeline,settings}[view]||library)();}
for(const [code,l] of Object.entries(BE.languages)){const o=el('option','',l.name);o.value=code;sel.append(o)}sel.addEventListener('change',()=>{lang=sel.value;save();render()});for(const b of document.querySelectorAll('#nav button'))b.addEventListener('click',()=>show(b.dataset.view));save();render();
})();
