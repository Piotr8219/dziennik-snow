/* Dziennik Snow - silnik grafik do postow FB (1080x1080). Uzycie: dsGrafika({styl:'noc',l:['Tytul','*Zlota linia'],p:'Podtytul',big:'9'}) -> canvas.
   Linie zaczynajace sie od * maja kolor akcentu. Style: noc, swit, szmaragd, papier, zloto, morze, liczba, pytanie */
(function(){
const SANS="'Segoe UI',Roboto,'Helvetica Neue','DejaVu Sans',Arial,sans-serif", SERIF="Georgia,'DejaVu Serif','Times New Roman',serif";
const W=1080;
function rnd(s){return()=>{s=(s*16807)%2147483647;return(s-1)/2147483646}}
function grad(c,stops,x0=0,y0=0,x1=0,y1=W){const g=c.createLinearGradient(x0,y0,x1,y1);stops.forEach(([o,col])=>g.addColorStop(o,col));return g}
function stars(c,seed,n,y0,y1,col='#fff'){const r=rnd(seed);c.fillStyle=col;for(let i=0;i<n;i++){const x=r()*W,y=y0+r()*(y1-y0),s=r()<.15?3:r()<.5?2:1.2;c.globalAlpha=.4+r()*.6;c.beginPath();c.arc(x,y,s,0,7);c.fill()}c.globalAlpha=1}
function crescent(c,x,y,r,col,bg){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.globalCompositeOperation='destination-out';c.beginPath();c.arc(x+r*.38,y-r*.15,r*.88,0,7);c.fill();c.globalCompositeOperation='source-over'}
function crescentOn(c,x,y,r,col,bgcol){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.fillStyle=bgcol;c.beginPath();c.arc(x+r*.4,y-r*.15,r*.88,0,7);c.fill()}
function block(c,lines,o){
  const font=o.font,maxW=o.maxW||880;let s=o.size||110;const clean=lines.map(t=>t.replace(/^\*/,''));
  for(;s>34;s-=2){c.font=font(s);if(Math.max(...clean.map(t=>c.measureText(t).width))<=maxW)break}
  const lh=s*(o.lh||1.16),h=lines.length*lh;let y=o.y-h/2+lh*.82;c.textAlign=o.align||'center';c.textBaseline='alphabetic';
  lines.forEach(t=>{const hi=t.startsWith('*');c.font=font(s);c.fillStyle=hi?o.hi:o.col;if(o.shadow){c.shadowColor=o.shadow;c.shadowBlur=18}c.fillText(hi?t.slice(1):t,o.x,y);c.shadowBlur=0;y+=lh});
  return {size:s,bottom:o.y+h/2}}
function sub(c,t,o){if(!t)return;c.font=o.font;c.fillStyle=o.col;c.textAlign=o.align||'center';c.fillText(t,o.x,o.y)}
function foot(c,col,x,al,y,txt='Dziennik Snów  ·  dzienniksnow.pl'){c.font='600 30px '+SANS;c.fillStyle=col;c.textAlign=al||'center';c.fillText(txt,x,y||1030)}
const bold=f=>s=>`800 ${s}px ${f}`;
const S={
noc(c,o){c.fillStyle=grad(c,[[0,'#2c1163'],[1,'#10062a']]);c.fillRect(0,0,W,W);stars(c,3,110,0,W);
  crescentOn(c,540,230,95,'#f2c75c','#241058');
  const b=block(c,o.l,{font:bold(SANS),x:540,y:560,col:'#fff',hi:'#f2c75c',size:112});
  sub(c,o.p,{font:'500 44px '+SANS,col:'#cfc4f5',x:540,y:b.bottom+90});foot(c,'#b3a6e6',540)},
swit(c,o){c.fillStyle=grad(c,[[0,'#ffd1a1'],[.45,'#ff8fb1'],[1,'#5b3aa8']]);c.fillRect(0,0,W,W);
  const rg=c.createRadialGradient(540,1080,60,540,1080,520);rg.addColorStop(0,'#fff3c4');rg.addColorStop(.5,'rgba(255,230,160,.7)');rg.addColorStop(1,'rgba(255,200,150,0)');c.fillStyle=rg;c.fillRect(0,400,W,700);
  c.fillStyle='#ffe9a8';c.beginPath();c.arc(540,1090,270,Math.PI,0);c.fill();
  const b=block(c,o.l,{font:bold(SERIF),x:540,y:300,col:'#2a1366',hi:'#ffffff',size:104,shadow:null});
  sub(c,o.p,{font:'italic 46px '+SERIF,col:'#3a1a78',x:540,y:b.bottom+80});foot(c,'#3a1a78',540)},
szmaragd(c,o){c.fillStyle=grad(c,[[0,'#04201f'],[.6,'#0f766e'],[1,'#0b3b4a']],0,0,W,W);c.fillRect(0,0,W,W);stars(c,9,70,0,500,'#d7fff7');
  c.strokeStyle='rgba(215,255,247,.8)';c.lineWidth=5;c.beginPath();c.arc(850,220,110,0,7);c.stroke();c.strokeStyle='rgba(215,255,247,.25)';c.lineWidth=3;c.beginPath();c.arc(850,220,150,0,7);c.stroke();
  for(let i=0;i<5;i++){c.fillStyle=`rgba(180,255,240,${.05+i*.02})`;c.beginPath();c.ellipse(300+i*110,820+i*40,520,90,0,0,7);c.fill()}
  const b=block(c,o.l,{font:bold(SERIF),x:90,y:560,col:'#f4fffc',hi:'#fbd56a',size:120,align:'left',maxW:900});
  c.fillStyle='#fbd56a';c.fillRect(90,b.bottom+40,140,6);sub(c,o.p,{font:'500 44px '+SANS,col:'#b9f3e8',x:90,y:b.bottom+110,align:'left'});foot(c,'#8fd9cc',90,'left')},
papier(c,o){c.fillStyle='#f6efe2';c.fillRect(0,0,W,W);c.strokeStyle='#b8892b';c.lineWidth=5;c.strokeRect(40,40,1000,1000);c.lineWidth=2;c.strokeRect(58,58,964,964);
  crescentOn(c,540,190,62,'#b8892b','#f6efe2');
  const b=block(c,o.l,{font:bold(SERIF),x:540,y:540,col:'#2b1d5c',hi:'#b8892b',size:130,maxW:820});
  c.fillStyle='#b8892b';c.fillRect(440,b.bottom+40,200,4);sub(c,o.p,{font:'italic 48px '+SERIF,col:'#5a4a86',x:540,y:b.bottom+120});foot(c,'#8b7a52',540,'center',1005)},
zloto(c,o){c.fillStyle='#09090f';c.fillRect(0,0,W,W);c.strokeStyle='rgba(212,168,67,.35)';c.lineWidth=2;for(let a=-80;a<=80;a+=8){c.beginPath();c.moveTo(540,1180);c.lineTo(540+Math.tan(a*Math.PI/180)*1500,-300);c.stroke()}
  c.fillStyle='#09090f';c.beginPath();c.arc(540,540,330,0,7);c.fill();c.strokeStyle='#d4a843';c.lineWidth=6;c.beginPath();c.arc(540,540,330,0,7);c.stroke();c.lineWidth=2;c.beginPath();c.arc(540,540,352,0,7);c.stroke();
  const b=block(c,o.l.map(t=>t.toUpperCase()),{font:bold(SERIF),x:540,y:520,col:'#f3deb0',hi:'#d4a843',size:92,maxW:560,lh:1.2});
  sub(c,o.p,{font:'500 38px '+SANS,col:'#e9d7a4',x:540,y:b.bottom+60});foot(c,'#d4a843',540)},
morze(c,o){c.fillStyle=grad(c,[[0,'#0a2468'],[1,'#1fb6c9']]);c.fillRect(0,0,W,W);stars(c,5,50,0,380,'#e8f6ff');
  crescentOn(c,930,110,52,'#fff1c9','#0e3380');
  for(let k=0;k<5;k++){c.fillStyle=`rgba(${10+k*10},${60+k*35},${120+k*25},${.35+k*.1})`;c.beginPath();c.moveTo(0,W);for(let x=0;x<=W;x+=10){c.lineTo(x,700+k*70+Math.sin(x/90+k*1.3)*26)}c.lineTo(W,W);c.fill()}
  const b=block(c,o.l,{font:bold(SANS),x:80,y:380,col:'#fff',hi:'#ffe08a',size:118,align:'left',maxW:860});
  sub(c,o.p,{font:'500 44px '+SANS,col:'#d6f4ff',x:80,y:b.bottom+80,align:'left'});foot(c,'#e9fbff',540)},
liczba(c,o){c.fillStyle=grad(c,[[0,'#3a0a6e'],[1,'#b01fc4']],0,0,W,W);c.fillRect(0,0,W,W);c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=2;for(let r=120;r<900;r+=90){c.beginPath();c.arc(540,380,r,0,7);c.stroke()}
  c.fillStyle='#2a0a52';c.beginPath();c.arc(540,360,200,0,7);c.fill();c.strokeStyle='#f6c85f';c.lineWidth=10;c.stroke();
  c.font='800 300px '+SANS;c.fillStyle='#f6c85f';c.textAlign='center';c.fillText(o.big||'9',540,465);
  const b=block(c,o.l,{font:bold(SANS),x:540,y:760,col:'#fff',hi:'#f6c85f',size:78,maxW:900,lh:1.15});
  sub(c,o.p,{font:'500 40px '+SANS,col:'#f0d6ff',x:540,y:b.bottom+66});foot(c,'#e7c3f7',540)},
pytanie(c,o){c.fillStyle=grad(c,[[0,'#ff6f61'],[1,'#ffb347']],0,0,W,W);c.fillRect(0,0,W,W);c.fillStyle='rgba(255,255,255,.14)';[[150,150,170],[930,860,230],[900,150,90]].forEach(([x,y,r])=>{c.beginPath();c.arc(x,y,r,0,7);c.fill()});
  c.fillStyle='#fff';c.beginPath();c.roundRect(90,170,900,560,70);c.fill();c.beginPath();c.moveTo(250,725);c.lineTo(190,860);c.lineTo(400,725);c.fill();
  const b=block(c,o.l,{font:bold(SANS),x:540,y:450,col:'#2a1366',hi:'#e0453a',size:120,maxW:760});
  sub(c,o.p,{font:'700 46px '+SANS,col:'#3a1a5a',x:540,y:900});foot(c,'#4a2650',540)}
};
window.dsGrafika=function(o){const cv=document.createElement('canvas');cv.width=cv.height=W;const c=cv.getContext('2d');(S[o.styl]||S.noc)(c,o);return cv};
window.dsStyle=Object.keys(S);
})();
