(function(){
const LG=['en','ja','ko','th','id','de','fr'];
const SC={ja:'"GenRyuMin2 TW R"',ko:'"Nanum Myeongjo"',th:'"Sarabun"'};
const SCM={ja:'"GenRyuMin2 TW M"',ko:'"Nanum Myeongjo"',th:'"Sarabun"'};
const F=(l,m)=>'"Minion Pro",'+((m?SCM:SC)[l]||'"GenRyuMin2 TW R"')+',"GenRyuMin2 TW R","Hiragino Mincho ProN",serif';
const K={en:1.06,id:1.06,de:1.06,fr:1.06,ja:.94,ko:.96,th:.95};
const LS={en:.03,id:.025,de:.02,fr:.02,ja:.08,ko:.02,th:0};
const LH={en:1.2,id:1.2,de:1.2,fr:1.2,ja:1.35,ko:1.35,th:1.5};
function toks(t,l){ if(l==='ja'||l==='th'){ const s=[...new Intl.Segmenter(l,{granularity:'word'}).segment(t)].map(x=>x.segment),o=[];
  for(const w of s){ if(o.length&&(/^[、。，」』！？!?,.)）：:・ーっゃゅょのをがにはでとも×>→〉”ๆ]+$/.test(w)||/[「『(（“]$/.test(o[o.length-1])||w===' ')) o[o.length-1]+=w; else o.push(w);} return o;}
  return t.split(/(?<= )/);}
function wrap(c,t,l,w){ const T=toks(t,l),m=s=>c.measureText(s.trim()).width; let L=[],cur='';
  for(const k of T){ if(cur&&m(cur+k)>w){L.push(cur.trim());cur=k;} else cur+=k;} if(cur.trim())L.push(cur.trim()); return L;}
function bal(c,t,l,w){ let L=wrap(c,t,l,w); if(L.length<2)return L; const n=L.length; let lo=w/2.2,hi=w; for(let i=0;i<9;i++){const m=(lo+hi)/2; const q=wrap(c,t,l,m); if(q.length<=n&&Math.max(...q.map(s=>c.measureText(s).width))<=w)hi=m;else lo=m;} return wrap(c,t,l,hi);}
window.RD=async function(J,TR,img,lang,OV){
  const li=LG.indexOf(lang),W=J.W,H=J.H,S=Math.min(1,2400/W),cv=document.createElement('canvas');cv.width=Math.round(W*S);cv.height=Math.round(H*S);
  const c=cv.getContext('2d');c.imageSmoothingQuality='high';c.drawImage(img,0,0,cv.width,cv.height);c.scale(S,S);c.textBaseline='alphabetic';
  const warn=[];
  J.B.forEach((B,bi)=>{ const o=Object.assign(B.mn?{mn:B.mn}:{},(OV||{})[bi]||{},((OV||{})[bi]||{})[lang]||{}); const mw=o.mw||B.mw, a=o.a||B.a; const P=[];
    const big=Math.max(...B.p.map(p=>p.s));
    B.p.forEach((p,pi)=>{ let t=TR[p.k]&&TR[p.k][li]; if(!t)return; t=t.replace(/ ([·×｜:!?»>→〉])/g,'\u00a0$1').replace(/« /g,'«\u00a0'); const med=p.s>=big*.98&&B.p.length>1&&lang!=='ko';
      const setf=z=>{c.font=z+'px '+F(lang,med);c.letterSpacing=(z*LS[lang]*(t.length>45?.4:1)).toFixed(2)+'px';};
      let z0=p.s*K[lang]*(o.k||1),z=z0,L; const mn=o.mn||.8; for(;z>z0*mn;z*=.97){setf(z);L=wrap(c,t,lang,mw);if(L.length<=(o.n||p.n))break;}
      setf(z);L=wrap(c,t,lang,mw); if(L.length>(o.n||p.n)){z=z0*Math.max(.88,mn);setf(z);} for(let q=0;q<40&&Math.max(...wrap(c,t,lang,mw).map(s=>c.measureText(s).width))>mw*1.01;q++){z*=.96;setf(z);}
      const prev=B.p[pi-1]; const g=P.length&&prev?Math.max(p.y[0]-prev.y[1],p.s*.35):0; P.push({t,z,setf,p,g,med});});
    if(!P.length)return; for(const q of P){const m=P.filter(r=>Math.abs(r.p.s/q.p.s-1)<.12).map(r=>r.z/r.p.s);q.z2=Math.min(...m)*q.p.s;} P.forEach(q=>q.z=q.z2); let f=1,lay; const oh=B.b[3]-B.b[1],mh=(o.mh||Math.max(oh*1.35,oh+big*1.3));
    for(let it=0;it<22;it++){ let h=0; lay=P.map((q,i)=>{const z=q.z*f;q.setf(z);const L=bal(c,q.t,lang,mw);const lh=z*LH[lang];const g=i?q.g*Math.min(1,f*(it?.92:1)):0;const y=h+g;h=y+lh*(L.length-1)+z;return{z,L,lh,y,q};}); lay.h=h; if(h<=mh)break; f*=.96;}
    if(f<.72)warn.push(bi+':'+f.toFixed(2));
    let cy=(B.b[1]+B.b[3])/2+(o.dy||0), top=o.top!=null?o.top:B.va==='t'?B.b[1]:B.va==='b'?B.b[3]-lay.h:cy-lay.h/2; const cx=o.cx||(B.b[0]+B.b[2])/2+(o.dx||0), x0=B.b[0]+(o.dx||0);
    for(const r of lay){ r.q.setf(r.z); const col=o.c||r.q.p.c; c.fillStyle='rgb('+col.join()+')'; const lum=(col[0]+col[1]+col[2])/3;
      if(lum>190&&!o.ns){const hv=(B.bl||0)>95;c.shadowColor=hv?'rgba(35,22,10,.75)':'rgba(0,0,0,.28)';c.shadowBlur=r.z*(hv?.38:.25)*S;r._h=hv;}else c.shadowColor='transparent';
      const ls=parseFloat(c.letterSpacing)||0; r.L.forEach((s,i)=>{const w=c.measureText(s).width-ls;const x=a==='l'?x0:a==='r'?B.b[2]-w:cx-w/2;for(let q=0;q<(r._h?3:1);q++)c.fillText(s,x,top+r.y+r.lh*i+r.z*.84);
        if(w>mw*1.03)warn.push(bi+' wide');}); }
    c.shadowColor='transparent';
  });
  return [cv,warn];
};
window.LI=u=>new Promise((r,j)=>{const m=new Image();m.crossOrigin='anonymous';m.onload=()=>r(m);m.onerror=j;m.src=u;});
})();
