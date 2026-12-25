/* Pure narrative engine; UI and language are intentionally independent. */
BE.Engine = (() => {
 const fresh=()=>({current:null,run:0,clues:[],endings:[],visited:[],edges:[],path:[]});
 const add=(arr,val)=>{if(!arr.includes(val))arr.push(val)};
 const endings=g=>Object.entries(g.nodes).filter(([,n])=>n.ending).sort((a,b)=>a[1].ending-b[1].ending);
 const available=(g,p)=> (g.nodes[p.current]?.choices||[]).filter(c=>(c.requires||[]).every(k=>p.clues.includes(k)));
 function enter(g,p,id){const n=g.nodes[id];if(!n)throw Error('Unknown node '+id);p.current=id;add(p.visited,id);(n.grants||[]).forEach(k=>add(p.clues,k));const isNew=!!n.ending&&!p.endings.includes(id);if(n.ending)add(p.endings,id);return isNew;}
 function start(g,p){p.run++;p.path=[];return enter(g,p,g.start)}
 function choose(g,p,id){const c=available(g,p).find(x=>x.id===id);if(!c)throw Error('Unavailable choice '+id);const from=p.current;add(p.edges,from+'|'+c.id);p.path.push({from,choice:c.id,to:c.to});return enter(g,p,c.to)}
 function normalize(g,v){const p=fresh();if(!v||typeof v!=='object')return p;p.current=Object.hasOwn(g.nodes,v.current)?v.current:null;p.run=Number.isSafeInteger(v.run)&&v.run>=0?v.run:0;for(const [key,allowed] of [['clues',g.clues],['endings',endings(g).map(([k])=>k)],['visited',Object.keys(g.nodes)],['edges',Object.entries(g.nodes).flatMap(([k,n])=>(n.choices||[]).map(c=>k+'|'+c.id))]])p[key]=Array.isArray(v[key])?[...new Set(v[key].filter(x=>allowed.includes(x)))]:[];p.path=Array.isArray(v.path)?v.path.filter(x=>x&&Object.hasOwn(g.nodes,x.from)&&g.nodes[x.from].choices?.some(c=>c.id===x.choice&&c.to===x.to)):[];return p;}
 return {fresh,endings,available,start,choose,normalize};
})();
