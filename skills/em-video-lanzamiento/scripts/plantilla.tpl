<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>
@font-face{font-family:'Figtree';src:url('assets/figtree.ttf');font-weight:300 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Figtree';-webkit-font-smoothing:antialiased}
.capa{position:absolute;inset:0;overflow:hidden}
.lienzo{position:absolute;left:0;top:0;width:1080px;height:1920px}
.luz{position:absolute;border-radius:50%}
.c{position:absolute;left:540px;top:960px;width:0;height:0}
.t{position:absolute;white-space:nowrap;line-height:1.25}
.caja{position:absolute;overflow:hidden;background:#0b0d3a}
.in{position:absolute;left:50%;top:50%;width:0;height:0}
.in>*{position:absolute}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">

<!-- A: la consulta -->
<div id="eA" class="clip capa" data-start="0" data-duration="7.75" data-track-index="1" style="z-index:1">
 <div class="capa" style="background:#02030c">
  <div id="l1" class="luz" style="left:240px;top:1520px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(40,86,255,.85),rgba(24,62,235,.28) 55%,rgba(24,62,235,0))"></div>
  <div id="l2" class="luz" style="left:-500px;top:1600px;width:1000px;height:1000px;background:radial-gradient(closest-side,rgba(120,190,255,.55),rgba(80,130,255,0))"></div>
  <div id="camA" class="capa">
   <svg class="lienzo" viewBox="0 0 1080 1920">
    <defs><linearGradient id="gr" gradientUnits="userSpaceOnUse" x1="170" y1="0" x2="910" y2="0"><stop id="g1" offset="0" stop-color="#183eeb"/><stop id="g2" offset=".5" stop-color="#8fd0ff"/><stop offset="1" stop-color="#183eeb"/></linearGradient>
    <filter id="bl" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="16"/></filter></defs>
    <rect id="fondoP" fill="#0a0c24"/>
    <rect id="haloP" fill="none" stroke="url(#gr)" stroke-width="14" filter="url(#bl)" pathLength="100"/>
    <rect id="bordeP" fill="none" stroke="url(#gr)" stroke-width="3.5" stroke-linecap="round" pathLength="100"/>
   </svg>
   <div id="pl" class="capa">
    <div class="t" style="left:208px;top:928px;font-size:52px;color:#8b90b8;font-weight:300">+</div>
    <div id="consulta" class="t" style="left:270px;top:932px;font-size:44px;color:#fff;font-weight:400"></div>
    <div id="cur" style="position:absolute;left:270px;top:936px;width:3px;height:48px;background:#8fd0ff"></div>
    <div id="ir" style="position:absolute;left:800px;top:914px;width:92px;height:92px;border-radius:46px;background:#183eeb"><svg viewBox="0 0 92 92" width="92" height="92"><path d="M46 64V30M31 44l15-15 15 15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
   </div>
   <svg id="raton" viewBox="-6 -6 80 106" style="position:absolute;left:0;top:0;width:58px;height:77px"><path d="M0 0L0 78L21 60L36 94L52 87L37 54L64 52Z" fill="#fff" stroke="#02030c" stroke-width="6"/></svg>
  </div>
  <div id="inunda" style="position:absolute;left:500px;top:920px;width:80px;height:80px;border-radius:50%;background:#fff;opacity:0"></div>
 </div>
</div>

<!-- B: la marca -->
<div id="eB" class="clip capa" data-start="7.74" data-duration="3.9" data-track-index="2" style="z-index:2">
 <div class="capa" style="background:#fff">
  <div id="l3" class="luz" style="left:140px;top:560px;width:800px;height:800px;background:radial-gradient(closest-side,rgba(143,180,255,.28),rgba(143,180,255,0))"></div>
  <svg class="lienzo" viewBox="0 0 1080 1920"><path id="marca" fill="#183eeb"/></svg>
 </div>
</div>

<!-- C: lo que hacemos -->
<div id="eC" class="clip capa" data-start="11.61" data-duration="5.82" data-track-index="1" style="z-index:3">
 <div id="noche" class="capa" style="background:#010028">
  <canvas id="puntos" class="lienzo" width="1080" height="1920"></canvas>
  <div id="caja" class="caja">
   <div id="nom0" class="in"><div class="t" style="font-size:54px;color:#fff;transform:translate(-50%,-50%)">{{s0}}</div></div>
   <div id="k0" class="in"></div>
   <div id="nom1" class="in"><div class="t" style="font-size:54px;color:#fff;transform:translate(-50%,-50%)">{{s1}}</div></div>
   <div id="k1" class="in"></div>
   <div id="nom2" class="in"><div class="t" style="font-size:54px;color:#fff;transform:translate(-50%,-50%)">{{s2}}</div></div>
   <div id="k2" class="in"></div>
  </div>
  <div id="m0" class="caja"><div class="in"></div></div>
  <div id="m1" class="caja"><div class="in"></div></div>
  <div id="m2" class="caja"><div class="in"></div></div>
 </div>
</div>

<!-- D: la frase -->
<div id="eD" class="clip capa" data-start="17.42" data-duration="3.88" data-track-index="2" style="z-index:4">
 <div class="capa" style="background:#eef2ff">
  <div id="l4" class="luz" style="left:-350px;top:1050px;width:1200px;height:1200px;background:radial-gradient(closest-side,rgba(24,62,235,.34),rgba(24,62,235,0))"></div>
  <div id="l5" class="luz" style="left:300px;top:1180px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(143,208,255,.65),rgba(143,208,255,0))"></div>
  <div id="frase" class="capa" style="font-size:80px;font-weight:500;color:#00024f;letter-spacing:-.015em">
   <div style="position:absolute;top:790px;width:1080px;text-align:center;line-height:1.2">{{frase1}}</div>
   <div style="position:absolute;top:886px;width:1080px;text-align:center;line-height:1.2">{{frase2}}</div>
  </div>
  <div id="voz" style="position:absolute;left:310px;top:1070px;width:460px;height:96px;border-radius:48px;background:#fff;box-shadow:0 14px 50px rgba(24,62,235,.18)"><svg id="ondas" viewBox="0 0 460 96" width="460" height="96"></svg></div>
 </div>
</div>

<!-- E: cierre -->
<div id="eE" class="clip capa" data-start="21.29" data-duration="3.871" data-track-index="1" style="z-index:5">
 <div class="capa" style="background:#fff">
  <svg class="lienzo" viewBox="0 0 1080 1920"><defs><linearGradient id="ge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f9dff"/><stop offset=".55" stop-color="#183eeb"/><stop offset="1" stop-color="#00024f"/></linearGradient></defs><path id="icono" fill="url(#ge)"/></svg>
  <div id="url" class="t" style="left:0;width:1080px;text-align:center;top:1060px;font-size:48px;color:#00024f;font-weight:500">{{web}}</div>
 </div>
</div>

<audio id="pista" src="assets/pista.wav" data-start="0" data-duration="__DUR__" data-volume="1" data-track-index="10"></audio>
</div>
<script>
const TXT=__TXT__, CONSULTA=__CONSULTA__, TECLAS=__TECLAS__, LOGO=__LOGO__, OJOS=__OJOS__, N=260, b=60/124, DUR=__DUR__;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const cl=x=>Math.max(0,Math.min(1,x)), mix=(a,c,u)=>a+(c-a)*u;
const suave=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2, expo=u=>u>=1?1:1-Math.pow(2,-10*u);
const res=(u,a=7,f=9)=>u<=0?0:u>=1?1:1-Math.exp(-a*u)*(Math.cos(f*u)+a/f*Math.sin(f*u));
const d=p=>'M'+p.map(q=>q[0].toFixed(2)+' '+q[1].toFixed(2)).join('L')+'Z';
const poner=(p,x,y,s=1)=>p.map(q=>[x+q[0]*s,y+q[1]*s]);
const morf=(a,c,u)=>a.map((q,i)=>[mix(q[0],c[i][0],u),mix(q[1],c[i][1],u)]);
const polar=(x,y,r,{e=2,n=0,a=0,giro=0}={})=>Array.from({length:N},(_,i)=>{const g=i/N*2*Math.PI,h=g+giro;
  const k=Math.pow(Math.pow(Math.abs(Math.sin(g)),e)+Math.pow(Math.abs(Math.cos(g)),e),-1/e)*(1+a*Math.cos(n*g));return [x+r*k*Math.sin(h),y-r*k*Math.cos(h)];});
const centro=p=>[p.reduce((s,q)=>s+q[0],0)/N,p.reduce((s,q)=>s+q[1],0)/N];
function ojitos(x,y,w,abre=1,mira=0){return OJOS.map(([p])=>{const q=poner(p,0,0,w/1000),c=centro(q);
  return q.map(v=>[x+v[0]+mira,y+c[1]+(v[1]-c[1])*abre]);});}
// t en pulsos: p(T,a,c) = avance entre los pulsos a y c
const p=(T,a,c)=>cl((T/b-a)/(c-a));
const parpadeo=(T,n)=>1-.92*Math.sin(Math.PI*p(T,n,n+.45));
const op=(el,v)=>{el.style.opacity=v;};
// aparece desenfocado y enfoca
const foco=(el,u,extra='')=>{const e=expo(u);el.style.opacity=cl(u*1.6);el.style.filter=e>.995?'none':`blur(${(1-e)*16}px)`;el.style.transform=`translateY(${(1-e)*26}px) ${extra}`;};
const rr=(el,x,y,w,h,r)=>{el.setAttribute('x',x-w/2);el.setAttribute('y',y-h/2);el.setAttribute('width',Math.max(0,w));el.setAttribute('height',Math.max(0,h));el.setAttribute('rx',Math.max(0,Math.min(r,h/2,w/2)));};

function escenaA(T){
  const l=suave(p(T,0,3)), baja=suave(p(T,3,6));
  $('#l1').style.transform=`translate(${-520*l}px,${mix(500,-120,expo(p(T,.2,3)))+260*baja}px)`; op($('#l1'),p(T,.1,1.2)*(1-.55*baja));
  $('#l2').style.transform=`translate(${420*l}px,${-200*expo(p(T,.5,4))}px)`; op($('#l2'),p(T,.6,2)*(1-.6*baja));
  // la píldora: la luz la dibuja, se teclea y al final se recoge en un punto
  const dib=suave(p(T,1.7,4)), rec=suave(p(T,13,14.6)), W=mix(760,80,rec), H=mix(124,80,rec);
  for(const id of ['#bordeP','#haloP','#fondoP']) rr($(id),540,960,W,H,62);
  for(const id of ['#bordeP','#haloP']){const e=$(id);e.setAttribute('stroke-dasharray',`${dib*100} 100`);e.setAttribute('stroke-dashoffset',String(mix(40,0,dib)));op(e,p(T,1.7,2)*(1-rec));}
  op($('#fondoP'),expo(p(T,3.2,4.6)));$('#fondoP').setAttribute('fill',`rgb(${mix(10,255,rec)},${mix(12,255,rec)},${mix(36,255,rec)})`);
  const giro=(T*260)%1480; $('#g2').setAttribute('offset',String(cl(.1+.8*Math.abs(1-giro/740))));
  const n=TECLAS.filter(k=>k<=T).length, c=$('#consulta');
  if(n){c.textContent=CONSULTA.slice(0,n);c.style.color='#fff';}else{c.textContent=TXT.marcador;c.style.color='#8b90b8';}
  $('#cur').style.left=(273+(n?c.offsetWidth:-6))+'px';
  op($('#cur'),T>TECLAS[0]-.5&&(n<CONSULTA.length&&n>0||Math.floor(T*2.4)%2===0)?1:0);
  const clic=Math.sin(Math.PI*p(T,11.85,12.3));
  const pl=$('#pl'); foco(pl,p(T,3.5,5)); pl.style.opacity=cl(p(T,3.5,5)*1.6)*(1-p(T,13,13.5));
  $('#ir').style.transform=`scale(${res(p(T,4.2,5.4))*(1-.14*clic)})`;
  $('#ir').style.boxShadow=`0 0 ${60*Math.sin(Math.PI*p(T,11.9,13.2))}px ${12*Math.sin(Math.PI*p(T,11.9,13.2))}px rgba(79,157,255,.8)`;
  const m=suave(p(T,10.4,11.8)), R=$('#raton');
  R.style.transform=`translate(${mix(1000,838,m)}px,${mix(1220,958,m)}px) scale(${1-.16*clic})`; op(R,p(T,10.4,10.8)*(1-p(T,12.6,13.2)));
  $('#camA').style.transform=`scale(${1+.16*suave(p(T,5,12))-.16*rec})`;
  const inu=suave(p(T,15,16)), I=$('#inunda'); op(I,p(T,14.3,14.7)); I.style.transform=`scale(${mix(1,30,inu*inu)})`;
}
function escenaB(T){
  const w=300, y=960, partes=[];
  const grande=ojitos(540,y,210,parpadeo(T,17.6),12*(suave(p(T,18.1,18.4))-2*suave(p(T,18.5,18.8))+suave(p(T,18.85,19.05))));
  const nace=res(p(T,16,17.1));
  if(T<19*b){ $('#marca').setAttribute('d',grande.map(q=>d(morf(polar(540,y,40),q,nace))).join('')); }
  else{
    const E=w/960, yL=y, sale=p(T,22,23.6);
    [[0,0,1],[1,4,5]].forEach(([io,il,ih],lado)=>{const u=res(p(T,19+lado*.1,20.6+lado*.1),6,8);
      partes[il]=morf(grande[io],poner(LOGO[il][0],540,yL,E),u);
      const h=poner(LOGO[ih][0],540,yL,E),c=centro(h);partes[ih]=morf(polar(c[0],c[1],0),h,suave(p(T,19.8,20.5)));});
    [[2,19.3],[3,19.6]].forEach(([il,n0])=>{const c=centro(poner(LOGO[il][0],540,yL,E)),g=res(p(T,n0,n0+1)),f=res(p(T,n0+.4,n0+1.6));
      partes[il]=morf(polar(mix(540,c[0],g),yL,30*g),poner(LOGO[il][0],540,yL,E),f);});
    // cada letra se vuelve gota y las gotas se juntan en un punto
    const letra=[0,1,2,3];const out=partes.map((q,il)=>{const k=[0,0,1,2,3,3][il],c=centro(q),hueco=il===1||il===5;
      const g=res(p(T,22+k*.12,23+k*.12)),j=suave(p(T,23.1,24));
      const gota=polar(mix(c[0],540,j),mix(y-46*Math.sin(Math.PI*p(T,22.2+k*.12,23.2+k*.12)),y,j),hueco?0:mix(34,20,j));
      return d(morf(q,gota,g));});
    $('#marca').setAttribute('d',out.join(''));
  }
  $('#marca').setAttribute('fill-rule',T<19.8*b?'nonzero':T<23*b?'evenodd':'nonzero');
  op($('#l3'),p(T,16,18)); $('#l3').style.transform=`scale(${.7+.5*suave(p(T,16,23))})`;
}
// ---------- piezas de la escena C ----------
const NS='http://www.w3.org/2000/svg';
const lienzo=(w,h,c)=>`<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" style="left:${-w/2}px;top:${-h/2}px;position:absolute">${c}</svg>`;
const rot=(x,y,s,txt,c='#fff',p=500)=>`<text x="${x}" y="${y}" font-family="Figtree" font-size="${s}" font-weight="${p}" fill="${c}">${txt}</text>`;
function pieza(i,id){
  if(i===0) return lienzo(520,380,rot(40,66,40,TXT.servicios[0][0])+rot(40,110,30,TXT.servicios[0][1],'#a9aed6',400)
    +['#183eeb','#4f9dff','#8fd0ff','#dbdfe2','#ffffff'].map((c,k)=>`<circle class="sw${id}" cx="${76+k*92}" cy="195" r="36" fill="${c}"/>`).join('')
    +`<g class="oj${id}"></g>`);
  if(i===1) return lienzo(520,380,rot(40,66,40,TXT.servicios[1][0])+rot(40,110,30,TXT.servicios[1][1],'#a9aed6',400)+rot(48,270,120,'Aa','#fff',500)
    +`<path class="fo${id}" fill="#4f9dff"/><rect x="40" y="328" width="440" height="6" rx="3" fill="#232766"/><rect class="sl${id}" x="40" y="328" height="6" rx="3" fill="#8fd0ff"/><circle class="pt${id}" cy="331" r="14" fill="#fff"/>`);
  return lienzo(520,380,`<circle cx="42" cy="44" r="8" fill="#4f9dff"/><circle cx="68" cy="44" r="8" fill="#3a3f80"/><circle cx="94" cy="44" r="8" fill="#3a3f80"/>`
    +rot(40,108,40,TXT.servicios[2][0])+`<rect class="b1${id}" x="40" y="142" height="22" rx="11" fill="#fff"/><rect class="b2${id}" x="40" y="182" height="14" rx="7" fill="#4a5096"/><rect class="b3${id}" x="40" y="208" height="14" rx="7" fill="#4a5096"/>
    <g class="bt${id}"><rect x="40" y="260" width="170" height="60" rx="30" fill="#183eeb"/>`+rot(77,299,25,TXT.boton)+`</g><rect x="300" y="142" width="180" height="178" rx="26" fill="#12155a"/><path class="on${id}" fill="#8fd0ff"/><path class="cu${id}" d="M0 0L0 78L21 60L36 94L52 87L37 54L64 52Z" fill="#fff" stroke="#010028" stroke-width="6"/>`);
}
['a','b'].forEach((id,v)=>[0,1,2].forEach(i=>{(v?$('#m'+i+' .in'):$('#k'+i)).innerHTML=pieza(i,id);}));
function vivo(T,i,id,n0){ // animación interior de cada pieza, desde el pulso n0
  if(i===0){$$('.sw'+id).forEach((c,k)=>c.setAttribute('r',Math.max(0,36*res(p(T,n0+k*.12,n0+.7+k*.12)))));
    $('.oj'+id).innerHTML=`<rect x="40" y="262" width="440" height="80" rx="24" fill="#12155a"/><path fill="#fff" d="${ojitos(100,302,70,parpadeo(T,n0+1.3)).map(d).join('')}"/>`+rot(160,313,30,TXT.marca,'#fff',600);}
  if(i===1){const u=res(p(T,n0+.2,n0+1.2)),v=res(p(T,n0+1.1,n0+2)),X=380,Y=222;
    $('.fo'+id).setAttribute('d',d(morf(morf(polar(X,Y,74),polar(X,Y,66,{e:5}),u),polar(X,Y,78,{n:8,a:.11,giro:T*1.2}),v)));
    const s=440*suave(p(T,n0,n0+2));$('.sl'+id).setAttribute('width',s);$('.pt'+id).setAttribute('cx',40+s);}
  if(i===2){[['b1',220],['b2',190],['b3',140]].forEach(([c,w],k)=>$('.'+c+id).setAttribute('width',Math.max(0,w*res(p(T,n0+k*.25,n0+1.2+k*.25)))));
    const m=suave(p(T,n0+.4,n0+1.25)),cli=Math.sin(Math.PI*p(T,n0+1.3,n0+1.7));
    $('.cu'+id).setAttribute('transform',`translate(${mix(470,140,m)} ${mix(370,292,m)}) scale(${.5-.08*cli})`);
    $('.bt'+id).setAttribute('transform',`translate(125 290) scale(${1-.08*cli}) translate(-125 -290)`);
    $('.on'+id).setAttribute('d',d(polar(390,231,48*res(p(T,n0+.3,n0+1.4)),{n:6,a:.12,giro:-T})));}
}
const caja=(el,x,y,w,h,r)=>{el.style.left=(x-w/2)+'px';el.style.top=(y-h/2)+'px';el.style.width=w+'px';el.style.height=h+'px';el.style.borderRadius=r+'px';};
const borde=el=>el.style.boxShadow='inset 0 -26px 46px -22px rgba(79,157,255,.75), inset 0 0 0 2px rgba(143,208,255,.22), 0 0 60px rgba(24,62,235,.35)';
['#caja','#m0','#m1','#m2'].forEach(i=>borde($(i)));
function puntos(T){
  const c=$('#puntos').getContext('2d');c.clearRect(0,0,1080,1920);
  for(let j=0;j<64;j++)for(let i=0;i<36;i++){const x=i*31+6,y=j*31+6;
    const o=Math.sin(x*.008+T*1.1)+Math.sin(y*.006-T*.9+x*.003);
    const borde=Math.pow(cl(Math.hypot((x-540)/700,(y-960)/900)),2.2);
    const a=cl((o+.2)*.5)*borde*.75;if(a<.02)continue;
    c.fillStyle=`rgba(96,150,255,${a.toFixed(3)})`;c.beginPath();c.arc(x,y,1.2+2.2*cl(o*.5),0,7);c.fill();}
}
function escenaC(T){
  puntos(T);
  // punto → nombre → tarjeta, tres veces, sin cortar
  const pasos=[[24,[40,40,20]],[24.1,[380,128,64]],[25,[730,540,56]],[27,[350,128,64]],[28,[730,540,56]],[30,[290,128,64]],[31,[730,540,56]]];
  let v=[40,40,20];
  for(let k=1;k<pasos.length;k++){const u=res(p(T,pasos[k][0],pasos[k][0]+.9),7,8);if(u>0)v=v.map((q,i)=>mix(q,pasos[k][1][i],u));}
  const col=p(T,33,33.4), fin=suave(p(T,35.4,36));
  caja($('#caja'),540,960,v[0],v[1],v[2]); op($('#caja'),1-col);
  [[24.2,25,27],[27.1,28,30],[30.1,31,33.4]].forEach(([a,c,z],i)=>{
    const nom=$('#nom'+i),k=$('#k'+i);
    const un=p(T,a,a+.6)*(1-p(T,c-.15,c+.1)); op(nom,un); nom.style.filter=un<.98?`blur(${(1-un)*10}px)`:'none';
    const uk=p(T,c+.1,c+.8)*(1-p(T,z-.2,z+.05)); op(k,uk); k.style.filter=uk<.98?`blur(${(1-uk)*12}px)`:'none'; k.style.transform=`scale(${1.35*mix(.86,1,expo(p(T,c+.1,c+1)))})`;
    vivo(T,i,'a',c+.1);
    // columna final: las tres piezas juntas sobre una grilla fina
    const m=$('#m'+i),u=res(p(T,33+i*.45,34.2+i*.45),6,8),y=mix(960,[480,960,1440][i],u);
    caja(m,540,mix(y,960,fin),mix(730,600,u)*(1-fin*.8),mix(540,444,u)*(1-fin*.8),48);
    m.querySelector('.in').style.transform=`scale(${mix(1.35,1.11,u)*(1-fin*.8)})`; op(m,(i===2?col:p(T,33+i*.45,33.5+i*.45))*(1-fin));
    vivo(T,i,'b',n0b[i]);
  });
  $('#noche').style.opacity=1; op($('#puntos'),p(T,24,25.5));
}
const n0b=[25.1,28.1,31.1];
function escenaD(T){
  op($('#l4'),1);op($('#l5'),1);
  $('#l4').style.transform=`translate(${160*suave(p(T,36,44))}px,${-90*Math.sin(T*.8)}px)`;
  $('#l5').style.transform=`translate(${-220*suave(p(T,36,44))}px,${-120*suave(p(T,36,42))}px)`;
  $$('#frase .w').forEach((w,i)=>{const u=p(T,36.3+i*.55,37.8+i*.55),e=expo(u);w.style.display='inline-block';w.style.opacity=cl(u*1.5);w.style.filter=e>.995?'none':`blur(${(1-e)*18}px)`;w.style.transform=`translateY(${(1-e)*30}px)`;});
  const V=$('#voz'),u=res(p(T,39,40.2));V.style.opacity=cl(u*3);V.style.transform=`scale(${mix(.3,1,u)})`;
  const habla=p(T,39.6,40.4)*(1-p(T,43,43.8));
  let s='';for(let i=0;i<34;i++){const env=Math.exp(-Math.pow((i-16.5)/9,2)),h=5+52*habla*env*Math.abs(Math.sin(i*1.7+T*9)*Math.sin(i*.6-T*5));
    s+=`<rect x="${47+i*11}" y="${48-h/2}" width="5" height="${h}" rx="2.5" fill="${i%3?'#183eeb':'#4f9dff'}"/>`;}
  $('#ondas').innerHTML=s;
  $('#frase').style.transform=`scale(${.97+.05*p(T,36,44)})`;
}
function escenaE(T){
  // formas que cambian a cada medio pulso y terminan en los ojitos
  const X=540,Y=960,formas=[polar(X,Y,8),polar(X,Y,96),polar(X,Y,86,{e:6}),polar(X,Y,104,{n:8,a:.11}),polar(X,Y,104,{n:3,a:.16}),polar(X,Y,110,{e:1.25}),polar(X,Y,100,{n:5,a:.13})];
  let q=formas[0];
  for(let k=1;k<formas.length;k++){const u=res(p(T,44+(k-1)*.5,44+(k-1)*.5+.5),7,7);if(u>0)q=morf(q,formas[k],u);}
  const s=res(p(T,47,48.4));
  if(s<=0) $('#icono').setAttribute('d',d(q));
  else{const mira=10*(suave(p(T,48.6,48.9))-2*suave(p(T,49.1,49.4))+suave(p(T,49.6,49.9)));
    $('#icono').setAttribute('d',ojitos(X,Y,220,parpadeo(T,50.2),mira).map(o=>d(morf(q,o,s))).join(''));}
  foco($('#url'),p(T,48,49.6));
}
function render(T){
  if(T<7.75) escenaA(T);
  if(T>=7.7&&T<11.7) escenaB(T);
  if(T>=11.55&&T<17.45) escenaC(T);
  if(T>=17.4&&T<21.35) escenaD(T);
  if(T>=21.25) escenaE(T);
}
const reloj={t:0}, tl=gsap.timeline({paused:true});
tl.to(reloj,{t:DUR,duration:DUR,ease:'none',onUpdate:()=>render(reloj.t)},0);
render(0);
window.__timelines=window.__timelines||{}; window.__timelines['main']=tl;
</script></body></html>
