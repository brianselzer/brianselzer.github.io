/* Home icons. Strategy: scan, merge into the 7, pick. Studio: a block opens around the 7. Lab: a turning helix. */
(()=>{
const arts=[...document.querySelectorAll('.door__art')];
if(arts.length!==2||!window.Path2D||!window.ResizeObserver||!window.IntersectionObserver)return;
const C='#00C9DE',I='#F2F0E9',K='#0C121B',TAU=Math.PI*2,SEVEN=new Path2D('M56.8,104.2C47.1,94.5 43.0,89.7 43.0,88.1C43.0,86.9 48.0,76.0 54.0,63.9C60.0,51.9 65.0,41.6 65.0,41.0C65.0,40.4 58.8,40.0 48.3,40.0L31.7,40.0L17.8,26.3C2.8,11.4 1.4,8.8 6.5,5.4C8.6,4.0 12.2,3.9 33.7,4.2L58.5,4.5L63.9,7.5C71.8,11.8 75.9,17.6 78.6,27.8C78.8,28.5 79.5,29.2 80.2,29.4C80.9,29.6 83.4,30.3 85.8,31.0C97.6,34.6 106.2,50.2 102.9,62.2C101.6,67.0 78.7,113.5 76.3,116.2C73.2,119.7 70.9,118.3 56.8,104.2ZM93.0,56.7C93.0,51.4 89.3,45.3 84.3,42.3C81.2,40.5 79.3,40.0 78.4,40.6C77.0,41.6 55.0,84.7 55.0,86.6C55.0,87.2 58.7,91.2 63.2,95.5L71.3,103.4L82.2,81.6C88.9,68.0 93.0,58.7 93.0,56.7ZM68.0,28.3C68.0,25.6 62.5,18.9 58.6,17.1L54.3,14.9L38.4,15.2L22.6,15.5L28.9,22.2L35.3,29.0L51.6,29.0C60.6,29.0 68.0,28.7 68.0,28.3Z');
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ease=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
let g;
const line=(a,b,col,al,w)=>{g.globalAlpha=al;g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke()};
const circle=(p,r,fill,stroke,al=1,sa=al,w=1.5)=>{g.beginPath();g.arc(p[0],p[1],r,0,TAU);if(fill){g.globalAlpha=al;g.fillStyle=fill;g.fill()}if(stroke){g.globalAlpha=sa;g.strokeStyle=stroke;g.lineWidth=w;g.stroke()}};
const P=(a,r)=>[100+Math.cos(a)*r,100+Math.sin(a)*r];
function seven(al=1,z=1){g.save();g.translate(100,100);g.scale(z,z);g.translate(-100,-100);circle([100,100],36,K,I,al,.25*al,1);const s=48/115;g.save();g.globalAlpha=al;g.translate(100-52*s,100-61*s);g.scale(s,s);g.fillStyle=C;g.fill(SEVEN,'evenodd');g.restore();g.restore()}
/* three points scan the ring, merge at the center into the 7, then the 7 picks one node */
function strategy(t){const u=still?.9:(t%7.5)/7.5,back=ease((u-.93)/.07),gather=ease((u-.42)/.16)*(1-back),scan=1-gather,form=ease((u-.54)/.11)*(1-back),pick=ease((u-.66)/.12)*(1-back),tip=P(-Math.PI/6,82);
 circle([100,100],82,null,I,.35,.35,1);
 for(const n of[0,4,6,8,10])line([100,100],P(-Math.PI/2+n*TAU/12,82),I,.22*(1-scan),1);
 const hubs=[0,1,2].map(k=>-Math.PI/2+.35+TAU*(k/3+u)),hp=hubs.map(a=>P(a,44*scan)),lit=[];
 for(let n=0;n<12;n++){const a=-Math.PI/2+n*TAU/12,p=P(a,82);let m=0;hubs.forEach((h,k)=>{const v=Math.max(0,1-Math.abs(Math.atan2(Math.sin(a-h),Math.cos(a-h)))/1.15)*scan;m=Math.max(m,v);if(v>0)line(hp[k],p,I,Math.min(1,v*1.7),1.8)});lit.push([p,m])}
 if(pick>0)line([100,100],[100+(tip[0]-100)*pick,100+(tip[1]-100)*pick],C,1,2.5);
 lit.forEach(([p,m],n)=>{circle(p,7,K,I);if(m>0)circle(p,1+3*m,I,null,m);if(n===2){const w=ease((pick-.8)/.2);if(w>0)circle(p,7,C,C,w)}});
 const ping=ease((u-.76)/.15);if(ping>0&&ping<1)circle(tip,7+13*ping,null,C,1,1-ping);
 hp.forEach(p=>{if(form<1)circle(p,4.5+2*gather,C,null,1-form)});
 if(form>0)seven(form,.4+.6*form)}
const cubes=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])cubes.push({x,y,z,d:x+y+z});cubes.sort((p,q)=>p.d-q.d);
function face(pts,fill,al){g.beginPath();pts.forEach((p,i)=>g[i?'lineTo':'moveTo'](100+(p[0]-p[1])*.866,100+(p[0]+p[1])*.5-p[2]));g.closePath();g.globalAlpha=al;g.fillStyle=fill;g.fill();g.globalAlpha=al*.75;g.stroke()}
function cube(c,m,al){const a=15,X=c.x*m,Y=c.y*m,Z=c.z*m;g.strokeStyle=c.z>0?C:I;g.lineWidth=1.4;g.lineJoin='round';
 face([[X-a,Y-a,Z+a],[X+a,Y-a,Z+a],[X+a,Y+a,Z+a],[X-a,Y+a,Z+a]],'#1B2836',al);
 face([[X+a,Y-a,Z+a],[X+a,Y+a,Z+a],[X+a,Y+a,Z-a],[X+a,Y-a,Z-a]],'#121B25',al);
 face([[X-a,Y+a,Z+a],[X+a,Y+a,Z+a],[X+a,Y+a,Z-a],[X-a,Y+a,Z-a]],'#0B1118',al)}
function studio(t){const o=still?1:ease(.65-.9*Math.cos(TAU*(t%6)/6)),m=17+13*o;
 cubes.forEach(c=>{if(c.d<3)cube(c,m,1)});seven(o);if(o<1)cube(cubes[7],m,1-o)}
/* The Lab: a slowly turning double helix, one strand digital (cyan), one human (bone) */
function helix(t){const ph=still?.6:t*.8+.6;
 for(let i=0;i<9;i++){const a=ph+i*.62,y=22+i*19.5,x=62*Math.sin(a),z=Math.cos(a);
  line([100+x,y],[100-x,y],I,.45,1.5);
  [[100+x,z,C],[100-x,-z,I]].sort((p,q)=>p[1]-q[1]).forEach(([px,d,col])=>circle([px,y],7.5+3*d,col,null,.72+.28*d))}}
const lab=document.querySelector('.lab-mini__art');if(lab)arts.push(lab);
const items=arts.map((art,i)=>{const cv=document.createElement('canvas');art.replaceChildren(cv);return{cv,ctx:cv.getContext('2d'),draw:[strategy,studio,helix][i],w:0}});
let last=0;
function paint(it,t){if(!it.w)return;g=it.ctx;const k=it.cv.width/182;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,it.cv.width,it.cv.height);g.setTransform(k,0,0,k,-9*k,-9*k);it.draw(t)}
const ro=new ResizeObserver(es=>es.forEach(e=>{const it=items.find(x=>x.cv===e.target),d=Math.min(devicePixelRatio||1,2);it.w=e.contentRect.width;it.cv.width=it.cv.height=Math.round(it.w*d);paint(it,last)}));
items.forEach(it=>ro.observe(it.cv));
if(still)return;
let seen=false;const vis=new Set();
const io=new IntersectionObserver(es=>{es.forEach(e=>vis[e.isIntersecting?'add':'delete'](e.target));seen=vis.size>0});arts.forEach(a=>io.observe(a));
(function step(ms){if(seen){last=ms/800;items.forEach(it=>paint(it,last))}requestAnimationFrame(step)})(0);
})();
