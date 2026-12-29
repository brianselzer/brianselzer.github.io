/* BlueSe7en reality sculpture: three orthogonal planes, canvas 2D, no dependencies */
(()=>{const root=document.querySelector('[data-sculpture]');if(!root)return;
const cv=document.createElement('canvas'),g=cv.getContext&&cv.getContext('2d');
if(!g||!window.Path2D||!window.PointerEvent||!window.ResizeObserver)return;
cv.tabIndex=0;cv.setAttribute('aria-label','Rotatable sculpture of three intersecting circles around the BlueSe7en globe. Arrow keys rotate, zero resets.');
root.innerHTML='';root.classList.add('is-live');root.appendChild(cv);
root.insertAdjacentHTML('beforeend','<button type="button" class="sc-word sc-w0">Digital</button><button type="button" class="sc-word sc-w1">Physical</button><button type="button" class="sc-word sc-w2">Human</button><button type="button" class="sc-snd" role="switch" aria-checked="false" aria-label="Sound" title="Sound"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 7.5h3L10.5 4v12L6 12.5H3z"/><path class="on" d="M13 7.5a3.5 3.5 0 0 1 0 5M15.2 5.3a6.6 6.6 0 0 1 0 9.4"/><path class="off" d="M13.5 8l4 4M17.5 8l-4 4"/></svg><i aria-hidden="true"></i></button><p class="sc-sr" aria-live="polite"></p>');
const TAU=Math.PI*2,still=matchMedia('(prefers-reduced-motion:reduce)').matches,mark=new Path2D('M56.8,104.2C47.1,94.5 43.0,89.7 43.0,88.1C43.0,86.9 48.0,76.0 54.0,63.9C60.0,51.9 65.0,41.6 65.0,41.0C65.0,40.4 58.8,40.0 48.3,40.0L31.7,40.0L17.8,26.3C2.8,11.4 1.4,8.8 6.5,5.4C8.6,4.0 12.2,3.9 33.7,4.2L58.5,4.5L63.9,7.5C71.8,11.8 75.9,17.6 78.6,27.8C78.8,28.5 79.5,29.2 80.2,29.4C80.9,29.6 83.4,30.3 85.8,31.0C97.6,34.6 106.2,50.2 102.9,62.2C101.6,67.0 78.7,113.5 76.3,116.2C73.2,119.7 70.9,118.3 56.8,104.2ZM93.0,56.7C93.0,51.4 89.3,45.3 84.3,42.3C81.2,40.5 79.3,40.0 78.4,40.6C77.0,41.6 55.0,84.7 55.0,86.6C55.0,87.2 58.7,91.2 63.2,95.5L71.3,103.4L82.2,81.6C88.9,68.0 93.0,58.7 93.0,56.7ZM68.0,28.3C68.0,25.6 62.5,18.9 58.6,17.1L54.3,14.9L38.4,15.2L22.6,15.5L28.9,22.2L35.3,29.0L51.6,29.0C60.6,29.0 68.0,28.7 68.0,28.3Z');
const COL=['#00C9DE','#93A2AD','#F2F0E9'],NAME=['Digital','Physical','Human'],INK='#080B12';
/* planes: digital = side wall, physical = floor, human = front wall */
const PL=[{a:[0,0,1],b:[0,1,0]},{a:[1,0,0],b:[0,0,1]},{a:[1,0,0],b:[0,1,0]}];
/* quaternions */
const qm=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]];
const qa=(x,y,z,an)=>{const s=Math.sin(an/2);return[Math.cos(an/2),x*s,y*s,z*s]};
const qn=q=>{const l=Math.hypot(...q);return q.map(v=>v/l)};
const HOME=qm(qa(1,0,0,Math.atan(1/Math.SQRT2)),qa(0,1,0,Math.PI/4));
let q=HOME.slice(),vx=0,vy=0,homing=false,idle=0,px=0,py=0,tx=0,ty=0;
let W=0,H=0,S=1,cx=0,cy=0,dpr=1,M;
const rot=v=>[M[0]*v[0]+M[1]*v[1]+M[2]*v[2],M[3]*v[0]+M[4]*v[1]+M[5]*v[2],M[6]*v[0]+M[7]*v[1]+M[8]*v[2]];
function matrix(Q){const[w,x,y,z]=Q;M=[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]}
const P=v=>{const r=rot(v);return[cx+S*r[0],cy-S*r[1],r[2]]};
let basis=[];
function ray(x,y){let best=-1,bz=-1e9;basis.forEach((B,i)=>{const det=B.a[0]*B.b[1]-B.b[0]*B.a[1];if(Math.abs(det)<.05)return;
 const X=(x-cx)/S,Y=(cy-y)/S,u=(X*B.b[1]-B.b[0]*Y)/det,v=(B.a[0]*Y-X*B.a[1])/det;if(u*u+v*v>1.02)return;const z=u*B.a[2]+v*B.b[2];if(z>bz){bz=z;best=i}});return best}
const k=[0,0,0],grow=[0,0,0];let hover=-1,pinned=-1,labelOn=-1;
const ease=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
/* ---------- surface experiences, drawn in plane space, radius 200 ---------- */
const rand=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const nodes=(()=>{const r=rand(5),n=[];for(let ring=0;ring<2;ring++){const c=ring?14:9;for(let i=0;i<c;i++){const an=i/c*TAU+ring*.2+(r()-.5)*.3,d=(ring?160:98)+(r()-.5)*26;n.push([Math.cos(an)*d,Math.sin(an)*d])}}return n})();
const links=[];nodes.forEach((a,i)=>nodes.map((b,j)=>[Math.hypot(a[0]-b[0],a[1]-b[1]),j]).filter(d=>d[1]>i).sort((x,y)=>x[0]-y[0]).slice(0,2).forEach(d=>d[0]<115&&links.push([i,d[1]])));
function line(a,b,c,d){g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()}
function dot(x,y,r){g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}
function digital(t,a,p){g.strokeStyle=g.fillStyle=COL[0];g.lineWidth=1.1;
 g.globalAlpha=a*.4;links.forEach(([i,j])=>line(...nodes[i],...nodes[j]));
 g.globalAlpha=a*.9;nodes.forEach(n=>dot(n[0],n[1],2.6));
 links.forEach(([i,j],n)=>{if(n%2)return;const f=(t*.45+n*.137)%1,A=nodes[i],B=nodes[j];dot(A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,2.2)});
 g.save();g.scale(1,-1);g.font='500 12px "IBM Plex Mono",monospace';g.textAlign='center';
 for(let c=0;c<17;c++){const x=-184+c*23,sp=34+(c*29%40),head=((t*sp+c*83)%520)-260;
  for(let j=0;j<9;j++){const y=Math.floor((head-j*16)/16)*16;g.globalAlpha=a*.85*(1-j/9);g.fillText(((c*13+Math.floor(y/16)*7+(j?0:Math.floor(t*6)))&3)%2?'1':'0',x,y)}}
 g.restore()}
function petalPath(L){g.beginPath();g.moveTo(0,0);g.bezierCurveTo(L*.15,-L*.55,L*.95,-L*.68,L,-L*.16);g.lineTo(L*.88,0);g.lineTo(L,L*.16);g.bezierCurveTo(L*.95,L*.68,L*.15,L*.55,0,0)}
function flower(x,y,L,o,turn,a){if(o<=0)return;g.save();g.translate(x,y);g.rotate(turn+(1-o)*1.2);
 for(let i=0;i<5;i++){g.save();g.rotate(i*TAU/5);g.scale(o,o*(.35+.65*o));petalPath(L);g.globalAlpha=a*.14;g.fill();g.globalAlpha=a*.95;g.lineWidth=1.3;g.stroke();g.restore()}
 const h=ease(o*2-1);g.globalAlpha=a*h;for(let i=0;i<7;i++){const an=i*TAU/7,d=L*.42*h;g.lineWidth=.7;line(0,0,Math.cos(an)*d,Math.sin(an)*d);dot(Math.cos(an)*d,Math.sin(an)*d,1.3)}g.restore()}
function physical(t,a,p){g.strokeStyle=g.fillStyle=COL[1];g.lineCap='round';
 for(let v=0;v<5;v++){g.save();g.rotate(v*TAU/5+.3);
  const at=f=>{const r=50+112*f,an=1.05*f;return[r*Math.cos(an),r*Math.sin(an)]},reach=ease(p*1.7);
  g.globalAlpha=a*.85;for(let i=0;i<30*reach;i++){g.lineWidth=2.4-1.7*i/30;line(...at(i/30),...at(Math.min(reach,(i+1)/30)))}
  for(const[f,side]of[[.3,1],[.52,-1],[.72,1]]){const o=ease((p-f*.55)*3.4);if(!o)continue;const[x,y]=at(f);g.save();g.translate(x,y);g.rotate(1.05*f+side*1.05+.55);
   g.scale(o,o);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(11,-9,26,0);g.quadraticCurveTo(11,9,0,0);g.globalAlpha=a*.13;g.fill();g.globalAlpha=a*.8;g.lineWidth=1;g.stroke();line(0,0,20,0);g.restore()}
  const[x,y]=at(1);flower(x,y,27,ease((p-.45)*1.9),v*.5+(still?0:Math.sin(t*.7+v)*.05),a);g.restore()}
 g.fillStyle=COL[1];for(let n=1;n<150;n++){const an=n*2.39996,r=176+n*.14;if(n/150>p)break;g.globalAlpha=a*.45;dot(r*Math.cos(an),r*Math.sin(an),1.1)}}
const thump=x=>Math.exp(-(((x-.08)/.05)**2))+.65*Math.exp(-(((x-.3)/.06)**2));
/* a simplified figure after Leonardo: two arm and two leg positions, circle and square */
function human(t,a,p){const T=1.25,ph=still?.6:(t%T)/T,b=thump(ph),d=ease(p*1.5),c=COL[2];g.save();g.scale(1,-1);g.strokeStyle=g.fillStyle=c;g.lineCap=g.lineJoin='round';
 for(const o of[0,.33,.66]){const f=((still?.3:t/(T*2))+o)%1;g.globalAlpha=a*.4*(1-f);g.lineWidth=1.2;g.beginPath();g.arc(0,0,58+f*140,0,TAU);g.stroke()}
 g.globalAlpha=a*.35;g.lineWidth=1;g.strokeRect(-124,-128,248,278);g.beginPath();g.arc(0,0,172,0,TAU);g.stroke();
 /* solid silhouette, with the second pose of arms and legs as a faint echo */
 g.setLineDash([]);const limb=(pts,w)=>{g.lineWidth=w;g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke()};
 g.globalAlpha=a*d*.28;for(const s of[-1,1]){limb([[s*34,-60],[s*88,-92],[s*142,-108]],13);limb([[s*18,38],[s*52,92],[s*84,142]],17)}
 g.globalAlpha=a*d;g.strokeStyle=g.fillStyle=b>.45?'#F2F0E9':'#C9C9C6';
 g.beginPath();g.ellipse(0,-108,19,23,0,0,TAU);g.fill();
 g.beginPath();g.moveTo(-8,-88);g.lineTo(8,-88);g.quadraticCurveTo(9,-76,42,-70);g.quadraticCurveTo(48,-62,38,-50);g.bezierCurveTo(27,-20,22,-4,30,40);g.quadraticCurveTo(14,56,0,54);g.quadraticCurveTo(-14,56,-30,40);g.bezierCurveTo(-22,-4,-27,-20,-38,-50);g.quadraticCurveTo(-48,-62,-42,-70);g.quadraticCurveTo(-9,-76,-8,-88);g.fill();
 for(const s of[-1,1]){limb([[s*38,-61],[s*84,-60]],17);limb([[s*84,-60],[s*138,-60]],11);
  limb([[s*17,40],[s*17,96]],23);limb([[s*17,96],[s*16,142]],14);limb([[s*16,146],[s*30,148]],9)}
 g.restore()}
const FX=[digital,physical,human];
/* ---------- sound: off until asked for, then follows each pattern ---------- */
const SND=['digital-reality','physical-reality','human-experience'].map(n=>'/audio/'+n+'.mp3'),sbtn=root.querySelector('.sc-snd'),env=[0,0,0];let ac=null,gains=[],sound=false;
async function startAudio(){ac=new(window.AudioContext||window.webkitAudioContext)();
 gains=SND.map(()=>{const n=ac.createGain();n.gain.value=0;n.connect(ac.destination);return n});ac.resume();
 bufs=await Promise.all(SND.map(u=>fetch(u).then(r=>r.arrayBuffer()).then(b=>ac.decodeAudioData(b))));
 SND.forEach((_,i)=>play(i));if(still)paint()}
/* each loop restarts when its plane wakes, so the first note lands right away; the heart stays in step with the rings */
let bufs=[],srcs=[];
function play(i){if(!bufs[i])return;if(srcs[i])srcs[i].stop();const src=srcs[i]=ac.createBufferSource();src.buffer=bufs[i];src.loop=true;src.loopStart=.25;src.loopEnd=10.25;src.connect(gains[i]);
 src.start(0,.25+(i===2?(performance.now()/1000)%1.25:0))}
sbtn.onclick=()=>{sound=!sound;sbtn.setAttribute('aria-checked',sound);
 if(sound&&!ac)startAudio();else if(ac&&sound)ac.resume();if(ac&&!sound)gains.forEach(n=>n.gain.setTargetAtTime(0,ac.currentTime,.1));else if(still)paint()};
function mix(dt){const on=active();for(let i=0;i<3;i++){
  /* in within half a second, out a little quicker, without waiting for the drawing */
  if(on===i){if(!env[i]&&ac&&sound)play(i);env[i]=still?1:Math.min(1,env[i]+Math.max(dt,.001)/.5)}else env[i]=still?0:Math.max(0,env[i]-dt/.35);
  if(ac&&gains[i])gains[i].gain.setTargetAtTime(sound?env[i]*.8:0,ac.currentTime,still?.15:.03)}}
document.addEventListener('visibilitychange',()=>{if(!ac)return;document.hidden?ac.suspend():sound&&ac.resume()});
/* ---------- render ---------- */
function quad(i,sa,sb,t){const D=fade(i);const B=basis[i],col=COL[i],a0=Math.atan2(0,sa),mid=Math.atan2(sb,sa),lo=mid-Math.PI/4,
 pt=an=>[cx+S*(B.a[0]*Math.cos(an)+B.b[0]*Math.sin(an)),cy-S*(B.a[1]*Math.cos(an)+B.b[1]*Math.sin(an))];
 const sector=()=>{g.beginPath();g.moveTo(cx,cy);for(let n=0;n<=24;n++)g.lineTo(...pt(lo+n/24*Math.PI/2));g.closePath()};
 sector();g.globalAlpha=(.055+.05*k[i])*D;g.fillStyle=col;g.fill();
 if(k[i]>.01){g.save();sector();g.clip();g.transform(S*B.a[0]/200,-S*B.a[1]/200,S*B.b[0]/200,-S*B.b[1]/200,cx,cy);FX[i](t,k[i],grow[i]);g.restore()}
 g.strokeStyle=col;g.globalAlpha=(.16)*D;g.lineWidth=.8;line(cx,cy,...pt(lo));line(cx,cy,...pt(lo+Math.PI/2));
 /* rim: nearer segments are heavier */
 g.lineCap='butt';for(let n=0;n<24;n++){const an=lo+n/24*Math.PI/2,z=B.a[2]*Math.cos(an)+B.b[2]*Math.sin(an),A=pt(an),C=pt(an+Math.PI/48);
  g.globalAlpha=(.55+.4*z)*D;g.lineWidth=(1.8+.9*z)*(1+.5*k[i]);g.strokeStyle=col;line(A[0],A[1],C[0],C[1])}
 g.globalAlpha=(.3)*D;g.lineWidth=1.4;g.lineCap='round';g.setLineDash([.1,9]);g.beginPath();for(let n=0;n<=30;n++){const an=lo+n/30*Math.PI/2,p=pt(an);const x=cx+(p[0]-cx)*.94,y=cy+(p[1]-cy)*.94;n?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();g.setLineDash([]);
 const o=(still?.9:t*.16)*(i===1?-1:1)+i*2.1;let d=((o-lo)%TAU+TAU)%TAU;if(d<Math.PI/2){const p=pt(o);g.globalAlpha=(1)*D;g.fillStyle=col;dot(p[0],p[1],4)}}
/* the logo is sampled into outlines once, then wrapped onto the sphere */
const STAMP=(()=>{const d='M56.8,104.2C47.1,94.5 43.0,89.7 43.0,88.1C43.0,86.9 48.0,76.0 54.0,63.9C60.0,51.9 65.0,41.6 65.0,41.0C65.0,40.4 58.8,40.0 48.3,40.0L31.7,40.0L17.8,26.3C2.8,11.4 1.4,8.8 6.5,5.4C8.6,4.0 12.2,3.9 33.7,4.2L58.5,4.5L63.9,7.5C71.8,11.8 75.9,17.6 78.6,27.8C78.8,28.5 79.5,29.2 80.2,29.4C80.9,29.6 83.4,30.3 85.8,31.0C97.6,34.6 106.2,50.2 102.9,62.2C101.6,67.0 78.7,113.5 76.3,116.2C73.2,119.7 70.9,118.3 56.8,104.2ZM93.0,56.7C93.0,51.4 89.3,45.3 84.3,42.3C81.2,40.5 79.3,40.0 78.4,40.6C77.0,41.6 55.0,84.7 55.0,86.6C55.0,87.2 58.7,91.2 63.2,95.5L71.3,103.4L82.2,81.6C88.9,68.0 93.0,58.7 93.0,56.7ZM68.0,28.3C68.0,25.6 62.5,18.9 58.6,17.1L54.3,14.9L38.4,15.2L22.6,15.5L28.9,22.2L35.3,29.0L51.6,29.0C60.6,29.0 68.0,28.7 68.0,28.3Z',subs=d.match(/[Mm][^Mm]*/g),NS='http://www.w3.org/2000/svg';
 return subs.map(sub=>{const el=document.createElementNS(NS,'path');el.setAttribute('d',sub);const L=el.getTotalLength(),n=Math.max(60,Math.ceil(L*2)),out=[];
  for(let i=0;i<n;i++){const p=el.getPointAtLength(L*i/n);out.push([(p.x-53.800000000000004)/115.8,(61.800000000000004-p.y)/115.8])}return out})})();
function globe(t){const G=.27*S,w=t*.34,spin=still?0:w-.38*Math.sin(2*w),cs=Math.cos(spin),sn=Math.sin(spin);
 /* poles sit on the upright line where the digital and human planes meet; it only spins about that line */
 const at=v=>rot([v[0]*cs+v[2]*sn,v[1],-v[0]*sn+v[2]*cs]);
 const xy=r=>[cx+G*r[0],cy-G*r[1]];
 g.globalAlpha=1;g.fillStyle=INK;g.beginPath();g.arc(cx,cy,G,0,TAU);g.fill();
 g.strokeStyle=COL[0];g.lineWidth=.8;
 const sp=(la,lo)=>at([Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo)]);
 const curve=f=>{let p=f(0);for(let n=1;n<=48;n++){const c=f(n/48);g.globalAlpha=p[2]+c[2]>0?.45:.1;line(...xy(p),...xy(c));p=c}};
 for(let m=0;m<6;m++)curve(u=>sp((u-.5)*TAU,m*Math.PI/6));for(const la of[-60,-30,0,30,60])curve(u=>sp(la*Math.PI/180,u*TAU));
 /* two stamps on opposite sides, so one is usually in view */
 const lat=.3,size=1.1;
 for(const lon of[-Math.PI/4,Math.PI*3/4]){
  const n=[Math.cos(lat)*Math.sin(lon),Math.sin(lat),Math.cos(lat)*Math.cos(lon)],rt=[Math.cos(lon),0,-Math.sin(lon)],up=[-Math.sin(lat)*Math.sin(lon),Math.cos(lat),-Math.sin(lat)*Math.cos(lon)];
  const facing=at(n)[2];if(facing<-.2)continue;
  g.beginPath();
  for(const poly of STAMP){poly.forEach(([a,b],i)=>{const v=[0,1,2].map(j=>n[j]+size*(a*rt[j]+b*up[j])),l=Math.hypot(...v),r=at(v.map(c=>c/l));
    let x=r[0],y=r[1];if(r[2]<0){const h=Math.hypot(x,y)||1;x/=h;y/=h}const X=cx+G*x,Y=cy-G*y;i?g.lineTo(X,Y):g.moveTo(X,Y)});g.closePath()}
  g.globalAlpha=Math.max(0,Math.min(1,(facing+.2)*1.8));g.lineJoin='round';g.strokeStyle=INK;g.lineWidth=G*.07;g.stroke();g.fillStyle=COL[0];g.fill('evenodd')}
 g.strokeStyle=COL[0];g.globalAlpha=1;g.lineWidth=1.4;g.beginPath();g.arc(cx,cy,G,0,TAU);g.stroke()}
const WORD=[...root.querySelectorAll('.sc-word')],ANCHOR=[160,135,20].map(d=>d*Math.PI/180),focus=()=>Math.max(...k);
const fade=i=>1-.72*Math.max(0,focus()-k[i]);
function words(){const at=basis.map((B,i)=>{const c=Math.cos(ANCHOR[i]),n=Math.sin(ANCHOR[i]),x=B.a[0]*c+B.b[0]*n,y=B.a[1]*c+B.b[1]*n,z=B.a[2]*c+B.b[2]*n,l=Math.hypot(x,y)||1;
  const rim=[cx+S*x,cy-S*y];return{i,z,rim,x:rim[0]+x/l*34,y:rim[1]-y/l*26}});
 /* never let two words sit on top of each other */
 for(let n=0;n<4;n++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){const p=at[a],q=at[b],dy=q.y-p.y;if(Math.abs(q.x-p.x)<120&&Math.abs(dy)<30){const push=(30-Math.abs(dy))/2*(dy<0?-1:1);p.y-=push;q.y+=push}}
 for(const w of at){const el=WORD[w.i],half=el.offsetWidth/2,x=Math.max(half,Math.min(W-half,w.x)),y=Math.max(14,Math.min(H-14,w.y));
  el.style.left=x+'px';el.style.top=y+'px';el.style.opacity=((w.z<0?.72+.28*k[w.i]:1)*(1-.65*Math.max(0,focus()-k[w.i]))).toFixed(2);
  g.strokeStyle=g.fillStyle=COL[w.i];g.globalAlpha=.9*fade(w.i);dot(...w.rim,3+2*k[w.i]);g.globalAlpha=.4*fade(w.i);g.lineWidth=.8;line(...w.rim,w.rim[0]+(x-w.rim[0])*.45,w.rim[1]+(y-w.rim[1])*.45)}}
function draw(t){g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,W,H);
 matrix(qn(qm(qm(qa(1,0,0,py),qa(0,1,0,px)),q)));
 S=Math.min(W*.4,H*.37);cx=W/2;cy=H/2;
 basis=PL.map(p=>({a:rot(p.a),b:rot(p.b)}));
 const R0=Math.min(W*.4,H*.37);g.strokeStyle='#93A2AD';g.lineWidth=.6;g.globalAlpha=.05;
 for(let n=-4;n<=4;n++){const d=n*R0/4;line(cx+d,cy-R0*1.15,cx+d,cy+R0*1.15);line(cx-R0*1.15,cy+d,cx+R0*1.15,cy+d)}
 g.globalAlpha=.22;g.setLineDash([3,7]);g.beginPath();g.arc(cx,cy,S,0,TAU);g.stroke();g.setLineDash([]);g.globalAlpha=1;g.fillStyle='rgba(90,225,240,.85)';
 const turn=still?0:t*.05,dr=2.5*Math.max(2.712*S,460)/1000;for(let n=0;n<92;n++){const an=n/92*TAU+turn;g.beginPath();g.arc(cx+S*1.12*Math.cos(an),cy+S*1.12*Math.sin(an),dr,0,TAU);g.fill()}
 const list=[];basis.forEach((B,i)=>{for(const sa of[-1,1])for(const sb of[-1,1])list.push({i,sa,sb,z:sa*B.a[2]+sb*B.b[2]})});
 list.sort((a,b)=>a.z-b.z).forEach(o=>quad(o.i,o.sa,o.sb,t));
 g.fillStyle='#F2F0E9';for(const ax of[[1,0,0],[0,1,0],[0,0,1]])for(const s of[-1,1]){const p=P(ax.map(v=>v*s));g.globalAlpha=.5+.45*p[2];dot(p[0],p[1],2.6+p[2])}
 words();globe(t);g.globalAlpha=1}
/* ---------- interaction ---------- */
const ptr=new Map();let moved=0,lastTap=0,tapTimer;
const pos=e=>{const b=cv.getBoundingClientRect();return[e.clientX-b.left,e.clientY-b.top]};
const spin=(dx,dy)=>{q=qn(qm(qm(qa(1,0,0,dy),qa(0,1,0,dx)),q))};
const wake=()=>{idle=0;homing=false;if(still)requestAnimationFrame(paint)};
function reset(){homing=true;vx=vy=0;pinned=-1;hover=-1;if(still){q=HOME.slice();requestAnimationFrame(paint)}}
cv.addEventListener('pointerdown',e=>{ptr.set(e.pointerId,pos(e));cv.setPointerCapture(e.pointerId);if(ptr.size===1)moved=0;vx=vy=0;cv.classList.add('drag');wake();});
cv.addEventListener('pointermove',e=>{const p=pos(e);
 if(e.pointerType==='mouse'&&!still){tx=(p[0]/W-.5)*.14;ty=(p[1]/H-.5)*.1}
 if(!ptr.has(e.pointerId)){if(e.pointerType==='mouse'){hover=ray(...p);idle=0;if(still)requestAnimationFrame(paint)}return}
 const o=ptr.get(e.pointerId);ptr.set(e.pointerId,p);wake();
 if(ptr.size>1)return;
 const dx=p[0]-o[0],dy=p[1]-o[1];moved+=Math.abs(dx)+Math.abs(dy);if(moved<6)return;hover=-1;
 spin(dx*.008,dy*.008);if(!still){vx=dx*.008*60;vy=dy*.008*60}});
function up(e){if(!ptr.has(e.pointerId))return;const p=pos(e);ptr.delete(e.pointerId);if(!ptr.size)cv.classList.remove('drag');
 if(e.type==='pointercancel'||moved>=6||ptr.size)return;const now=performance.now();
 if(now-lastTap<300){reset();lastTap=0;return}lastTap=now;const h=ray(...p);pinned=pinned===h?-1:h;if(pinned<0&&e.pointerType!=='mouse')hover=-1;wake()}
cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
cv.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){hover=-1;tx=ty=0;if(still)requestAnimationFrame(paint)}});
cv.addEventListener('keydown',e=>{const m={ArrowLeft:[-.2,0],ArrowRight:[.2,0],ArrowUp:[0,-.2],ArrowDown:[0,.2]}[e.key];
 if(m){spin(...m);wake()}else if(e.key==='0'||e.key==='Escape')reset();else return;e.preventDefault()});
root.querySelectorAll('.sc-word').forEach((b,i)=>{const set=v=>{labelOn=v;wake()};
 b.onpointerenter=e=>{if(e.pointerType==='mouse')set(i)};b.onpointerleave=e=>{if(e.pointerType==='mouse')set(-1)};
 b.onfocus=()=>{if(b.matches(':focus-visible'))set(i)};b.onblur=()=>set(-1);
 b.onclick=()=>{pinned=pinned===i?-1:i;labelOn=-1;root.querySelector('.sc-sr').textContent=pinned<0?'':NAME[i]+' shown';wake()}});
const active=()=>labelOn>=0?labelOn:hover>=0?hover:pinned;
function update(dt){const on=active();
 for(let i=0;i<3;i++){const h=on===i;k[i]=still?+h:k[i]+(h-k[i])*Math.min(1,dt*(h?5:3));grow[i]=still?1:h?Math.min(1,grow[i]+dt/2.6):k[i]<.02?0:grow[i]}
 mix(dt);
 root.querySelectorAll('.sc-word').forEach((b,i)=>{b.classList.toggle('on',on===i);b.setAttribute('aria-pressed',pinned===i)})}
function paint(){update(0);draw(.6)}
let last=0,seen=true;
function step(ms){requestAnimationFrame(step);const t=ms/1000,dt=Math.min(.05,t-last);last=t;if(!seen||document.hidden)return;
 if(!ptr.size){spin(vx*dt,vy*dt);const f=Math.exp(-dt*2.8);vx*=f;vy*=f;idle+=dt}
 if(idle>12){homing=true;pinned=-1}
 if(homing){const sign=q[0]*HOME[0]+q[1]*HOME[1]+q[2]*HOME[2]+q[3]*HOME[3]<0?-1:1,f=Math.min(1,dt*(idle>12?1:5));q=qn(q.map((v,i)=>v+(sign*HOME[i]-v)*f))}
 px+=(tx-px)*Math.min(1,dt*4);py+=(ty-py)*Math.min(1,dt*4);
 update(dt);draw(t)}
function size(){W=cv.clientWidth;H=cv.clientHeight;dpr=Math.min(2,devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;if(still)paint()}
new ResizeObserver(size).observe(cv);size();
if('IntersectionObserver'in window)new IntersectionObserver(e=>{seen=e[0].isIntersecting;if(!seen){pinned=hover=labelOn=-1;env.fill(0);k.fill(0);if(ac)gains.forEach(n=>n.gain.setTargetAtTime(0,ac.currentTime,.1))}}).observe(cv);
if(still)document.fonts.ready.then(paint);else requestAnimationFrame(step)})();
