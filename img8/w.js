(function(){
const M='5cee0a99c4efc60001a5fe6b',A='/api/admin/v1/'+M,LL=['en','ja','ko','th','id','de','fr'];
window.LL=LL;
const db=()=>new Promise((r,j)=>{const q=indexedDB.open('jsy_backup');q.onupgradeneeded=()=>q.result.createObjectStore('bk');q.onsuccess=()=>r(q.result);q.onerror=()=>j(q.error)});
window.IG=async k=>{const d=await db();return new Promise((r,j)=>{const q=d.transaction('bk').objectStore('bk').get(k);q.onsuccess=()=>{d.close();r(q.result)};q.onerror=j})};
window.IP=async(k,v)=>{const d=await db();return new Promise((r,j)=>{const t=d.transaction('bk','readwrite');t.objectStore('bk').put(v,k);t.oncomplete=()=>{d.close();r(1)};t.onerror=j})};
window.INIT=async sha=>{window.BASE='https://raw.githubusercontent.com/kennychang279/jsy-seo-dashboard/'+sha+'/img8/';
 const g=f=>fetch(BASE+f); (0,eval)(await (await g('r.js')).text()); window.OVR=await (await g('ov.json')).json(); window.PL={};(await (await g('p.json')).json()).forEach(x=>PL[x.i]=x);
 const u=await (await g('use.json')).json(); window.X2I=u.x2i; window.SER=u.ser; window.BM={}; window.NEW=(await IG('i18n_img_map'))||{}; return Object.keys(PL).length};
window.GB=async i=>{if(BM[i])return BM[i];const r=await fetch(BASE+i+'.'+PL[i].e);if(!r.ok)throw 'img '+i;return BM[i]=await createImageBitmap(await r.blob())};
window.OVL=h=>{let d=document.getElementById('zz');if(!d){d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;background:#fff;z-index:2147483647;overflow:auto';document.body.append(d)}d.innerHTML='';if(h)d.append(h);d.scrollTop=0;return d};
window.SHEET=async(list,langs,h)=>{const W=1500;let x=0,y=0,rh=0;const it=[],wn=[];for(const i of list){const b=await GB(i);for(const l of langs){const [c,w]=await RD(PL[i],PL[i].T,b,l,OVR[i]);if(w.length)wn.push(i+l+w.join());const ww=Math.round(c.width*h/c.height);if(x+ww>W&&x){x=0;y+=rh+14;rh=0}it.push([c,x,y,ww,h,i+l]);x+=ww+4;rh=Math.max(rh,h)}}
 const cv=document.createElement('canvas');cv.width=W;cv.height=y+rh+14;const c=cv.getContext('2d');c.fillStyle='#bbb';c.fillRect(0,0,W,cv.height);c.imageSmoothingQuality='high';for(const[a,x,y,w,h2,t]of it){c.drawImage(a,x,y+12,w,h2);c.fillStyle='red';c.font='11px sans-serif';c.fillText(t,x,y+10)}
 cv.style.cssText='width:100%;display:block';OVL(cv);return [cv.height,wn.join(' ')].join()};
const csrf=()=>document.querySelector('meta[name=csrf-token]').content;
window.UPB=async(blob,name)=>{for(let k=0;k<3;k++){const f=new FormData();f.append('media[image_clip]',blob,name);const r=await fetch(A+'/media',{method:'POST',headers:{'X-CSRF-Token':csrf()},body:f});if(r.ok){const j=await r.json();return j.data||j.media||j}await new Promise(q=>setTimeout(q,1500))}throw 'upload '+name};
// key = original media id
window.CAN=(x,l)=>{const i=X2I[x];if(SER[x])return true;return i!=null&&PL[i]};
window.MKN=async(x,l)=>{if(NEW[x]&&NEW[x][l])return NEW[x][l];let blob,name;
 if(SER[x]){blob=await (await fetch(BASE+SER[x]+'_'+l+'.jpg')).blob();name=SER[x]+'_'+l+'.jpg'}
 else{const i=X2I[x],J=PL[i];const [c]=await RD(J,J.T,await GB(i),l,OVR[i]);blob=await new Promise(r=>c.toBlob(r,J.e==='png'?'image/png':'image/jpeg',.92));name='b'+i+'_'+l+'.'+J.e}
 const m=await UPB(blob,name);(NEW[x]=NEW[x]||{})[l]=m;await IP('i18n_img_map',NEW);return m};
window.PG=async id=>(await (await fetch(A+'/pages/'+id)).json()).data;
const FL=['media_translations','mobile_media_translations'];
window.needs=(p,skip)=>{const N=new Set();const O=[...p.rows.flatMap(r=>r.items||[])];for(const it of O){if(it.type==='image')for(const f of FL){const T=it[f]||{},z=T['zh-hant']||[];for(const l of LL){const a=T[l]||[];for(const m of (a.length?a:z))if(CAN(m._id,l))N.add(m._id+' '+l)}}
  for(const l of LL){const h=(it.content_translations||{})[l]||'';for(const m of h.matchAll(/[0-9a-f]{24}/g))if(CAN(m[0],l))N.add(m[0]+' '+l)}}return [...N]};
window.patch=p=>{let n=0;for(const it of p.rows.flatMap(r=>r.items||[])){if(it.type==='image'){let ch={};for(const f of FL){const T=it[f];if(!T)continue;const z=T['zh-hant']||[];for(const l of LL){const a=(T[l]||[]);const src=a.length?a:z;if(!src.some(m=>NEW[m._id]&&NEW[m._id][l]))continue;T[l]=src.map(m=>{const q=NEW[m._id]&&NEW[m._id][l];if(q){n++;return JSON.parse(JSON.stringify(q))}return JSON.parse(JSON.stringify(m))});ch[l]=1}}
   for(const l in ch){for(const f of FL){const T=it[f];if(T&&!(T[l]||[]).length&&(T['zh-hant']||[]).length)T[l]=JSON.parse(JSON.stringify(T['zh-hant']))}const Q=it.properties_translations;if(Q&&!(Q[l]||[]).some(q=>q&&q.url)&&(Q['zh-hant']||[]).length)Q[l]=JSON.parse(JSON.stringify(Q['zh-hant']))}}
  for(const l of LL){let h=(it.content_translations||{})[l];if(!h)continue;const g=h.replace(/[0-9a-f]{24}/g,m=>{const q=NEW[m]&&NEW[m][l];if(q){n++;return q._id||q.id}return m});if(g!==h)it.content_translations[l]=g}}return n};
const nor0=p=>JSON.stringify(p.rows.map(r=>(r.items||[]).map(it=>({t:it.type,h:!!it.hide_title,d:!!it.hide_description,a:it.title_translations,c:it.content_translations,p:it.properties_translations,m:FL.map(f=>Object.fromEntries(Object.entries(it[f]||{}).filter(([k,v])=>v&&v.length).map(([k,v])=>[k,v.map(z=>z._id)]))),e:(it.product_ids||[]).length,fw:it.full_width,rp:it.remove_padding}))),(k,v)=>v===''||v===null||(Array.isArray(v)&&!v.length)?undefined:v);
const nor=p=>nor0(p)+JSON.stringify(p.rows.flatMap(r=>r.items||[]).map(i=>[(i.product_category||{})._id,i.product_id||(i.product||{})._id,i.product_items_per_page,i.show_category_name,i.is_quick_cart,i.opens_in_new_tab,i.row,i.column]));window.nor=nor;
window.DOP=async(id,save)=>{let p=await PG(id);const N=needs(p);const q=N.slice();let er=[];await Promise.all([0,1,2,3].map(async()=>{while(q.length){const [x,l]=q.shift().split(' ');try{await MKN(x,l)}catch(e){er.push(x+l+e)}}}));if(er.length)return id.slice(-6)+' ERR '+er.slice(0,3);
 p=await PG(id);const bk='page_'+id+'_20261223_img';if(!(await IG(bk)))await IP(bk,p);const n=patch(p);if(!n)return id.slice(-6)+' none';if(!save)return id.slice(-6)+' dry '+n;const want=nor(p);const meta=JSON.stringify([p.title_translations,p.seo_title_translations,p.seo_description_translations,p.status]);
 const sv=angular.element(document.body).injector().get('customPageService');p.rows=sv.initializeRowItems(p.rows,true);try{await sv.updatePage(id,p)}catch(e){return id.slice(-6)+' SAVEFAIL '+(e.status||e)}
 const b=await PG(id);const ok=nor(b)===want,mo=JSON.stringify([b.title_translations,b.seo_title_translations,b.seo_description_translations,b.status])===meta;return id.slice(-6)+' '+(ok&&mo?'ok ':'DIFF!'+ok+mo+' ')+n};
window.LIST=async()=>{const o=[];for(let k=1;k<20;k++){const j=await (await fetch(A+'/pages?page='+k)).json();const a=j.data.items||j.data||[];const n=o.length;for(const x of a)if(!o.some(q=>q._id===x._id))o.push(x);if(o.length===n)break}return o};
window.SCAN=async()=>{window.PGS={};const q=await LIST();await Promise.all([1,2,3,4,5,6].map(async()=>{while(q.length){const x=q.shift();const p=await PG(x._id);const n=p.rows?needs(p):[];if(n.length)PGS[x._id]={t:x.title_translations['zh-hant'],n}}}));return Object.keys(PGS).length};
window.PRE=async()=>{window.ERR=[];const q=[...new Set(Object.values(PGS).filter(v=>!/首頁/.test(v.t)).flatMap(v=>v.n))].filter(k=>{const[x,l]=k.split(' ');return !(NEW[x]&&NEW[x][l])});window.LEFT=q;await Promise.all([1,2,3,4,5,6].map(async()=>{while(q.length){const [x,l]=q.shift().split(' ');try{await MKN(x,l)}catch(e){ERR.push(x+l+e)}}}));window.PDONE=1};
window.RUN2=async()=>{window.LOG=[];window.STOP=0;for(const i of Object.keys(PGS).filter(k=>!/首頁/.test(PGS[k].t))){if(STOP)break;let r;try{r=await DOP(i,true)}catch(e){r=i.slice(-6)+' EX '+e}LOG.push(r);if(/DIFF|SAVEFAIL|EX/.test(r))STOP=1}LOG.push('END')};
window.RUN=async(ids,save)=>{window.LOG=window.LOG||[];for(const i of ids){let r;try{r=await DOP(i,save)}catch(e){r=i.slice(-6)+' EX '+e}LOG.push(r)}LOG.push('END')};
})();
