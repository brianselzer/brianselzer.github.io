/* Home doorways. Studio: a block opens to show our globe, then closes. Strategy: a signal runs the lit route. */
(()=>{
const NS='http://www.w3.org/2000/svg',C='#00C9DE',I='#F2F0E9',TAU=Math.PI*2;
const art=document.querySelector('.door--studio .door__art'),strat=document.querySelector('.door:not(.door--studio) .door__art svg');
if(!art||!strat)return;
const cv=document.createElement('canvas'),g=cv.getContext('2d');if(!g||!window.ResizeObserver||!window.IntersectionObserver)return;
cv.style.cssText='display:block;width:100%;height:'+getComputedStyle(art.querySelector('svg')).height;
art.innerHTML='';art.appendChild(cv);
let W=0,H=0,dpr=1,last=0;
const still0=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cubes=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])cubes.push({x,y,z,d:x+y+z});cubes.sort((p,q)=>p.d-q.d);
function face(pts,fill){g.beginPath();pts.forEach((p,i)=>g[i?'lineTo':'moveTo']((p[0]-p[1])*.866,(p[0]+p[1])*.5-p[2]));g.closePath();g.fillStyle=fill;g.fill();g.stroke()}
function cube(c,m,a,e){const X=c.x*m,Y=c.y*m,Z=c.z*m;
 g.globalAlpha=(.55+.15*c.d/3+.2*e)*(c.d===3?1-e:1);g.strokeStyle=c.z>0?C:I;g.lineWidth=1.3;g.lineJoin='round';
 face([[X-a,Y-a,Z+a],[X+a,Y-a,Z+a],[X+a,Y+a,Z+a],[X-a,Y+a,Z+a]],'#1B2836');
 face([[X+a,Y-a,Z+a],[X+a,Y+a,Z+a],[X+a,Y+a,Z-a],[X+a,Y-a,Z-a]],'#121B25');
 face([[X-a,Y+a,Z+a],[X+a,Y+a,Z+a],[X+a,Y+a,Z-a],[X-a,Y+a,Z-a]],'#0B1118');g.globalAlpha=1}
/* the same globe as the top of the page (globe.js), turning on a tilted axis */
function globe(t,e){if(!window.BlueSphere)return;const R=18+19*e,z=R/364,w=t*.45,cs=Math.cos(w),sn=Math.sin(w),ct=Math.cos(.3),st=Math.sin(.3);
 const c=[[cs,0,-sn],[0,1,0],[sn,0,cs]].map(v=>[v[0],v[1]*ct-v[2]*st,v[1]*st+v[2]*ct]);
 g.save();g.globalAlpha=e;g.fillStyle="#080B12";g.beginPath();g.arc(0,0,R,0,TAU);g.fill();g.scale(z,z);g.translate(-499,-500);window.BlueSphere.draw(g,[c[0][0],c[1][0],c[2][0],c[0][1],c[1][1],c[2][1],c[0][2],c[1][2],c[2][2]],.62/z);g.restore()}
function block(t){const o=Math.max(0,Math.min(1,.5-.85*Math.cos(TAU*(t%4)/4))),e=o*o*(3-2*o),a=17,m=a+e*15,s=Math.min(H/200,W/240);
 g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,W,H);g.translate(W/2,H/2);g.scale(s,s);
 cubes.forEach(c=>{if(c.d<0)cube(c,m,a,e)});if(e>.01)globe(t,e);cubes.forEach(c=>{if(c.d>0)cube(c,m,a,e)})}
/* Strategy: three viewpoints sweep a ring of options, meet in the middle, then commit to one. 7s loop. */
const sc=document.createElement('canvas'),q=sc.getContext('2d'),sart=strat.parentNode;
sc.style.cssText='display:block;width:100%;height:'+getComputedStyle(strat).height;sart.replaceChild(sc,strat);
let SW=0,SH=0;
const ease=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const line=(a,b,col,al,w)=>{q.globalAlpha=al;q.strokeStyle=col;q.lineWidth=w;q.beginPath();q.moveTo(a[0],a[1]);q.lineTo(b[0],b[1]);q.stroke()};
const dot=(p,r,col,al)=>{q.globalAlpha=al;q.fillStyle=col;q.beginPath();q.arc(p[0],p[1],r,0,TAU);q.fill()};
function field(t){const u=(t%7)/7,meet=ease((u-.52)/.16)*(1-ease((u-.9)/.1)),pick=ease((u-.66)/.12)*(1-ease((u-.9)/.08)),s=Math.min(SH/200,SW/220);
 q.setTransform(dpr,0,0,dpr,0,0);q.clearRect(0,0,SW,SH);q.translate(SW/2,SH/2);q.scale(s,s);
 const P=(a,r)=>[Math.cos(a)*r,Math.sin(a)*r],R=82,hubs=[0,1,2].map(k=>-Math.PI/2+.35+TAU*(k+u)/3),hp=hubs.map(a=>P(a,50*(1-meet))),chosen=-Math.PI/6;
 q.globalAlpha=.35;q.strokeStyle=I;q.lineWidth=1;q.beginPath();q.arc(0,0,R,0,TAU);q.stroke();
 const lit=[];for(let n=0;n<12;n++){const a=-Math.PI/2+n*TAU/12,p=P(a,R);let m=0;hubs.forEach((h,k)=>{const d=Math.abs(Math.atan2(Math.sin(a-h),Math.cos(a-h))),v=Math.max(0,1-d/1.15)*(1-meet);m=Math.max(m,v);if(v>0)line(hp[k],p,I,Math.min(1,v*1.3),1.3)});lit.push([p,m])}
 hp.forEach((p,k)=>line(p,hp[(k+1)%3],C,.55*(1-meet),1.2));
 const tp=P(chosen,R);if(pick>0)line([0,0],[tp[0]*pick,tp[1]*pick],C,1,2.5);
 lit.forEach(([p,m],n)=>{const win=n===2?ease((pick-.8)/.2):0;dot(p,6,'#0C121B',1);q.globalAlpha=.5+.5*Math.max(m,win);q.strokeStyle=win?C:I;q.lineWidth=1.3;q.stroke();dot(p,1.5+2.5*m,I,.3+.7*m);if(win)dot(p,6,C,win)});
 if(pick>.8){const g2=ease((u-.76)/.14);q.globalAlpha=(1-g2)*(1-ease((u-.9)/.08));q.strokeStyle=C;q.lineWidth=1.5;q.beginPath();q.arc(tp[0],tp[1],6+14*g2,0,TAU);q.stroke()}
 hp.forEach(p=>dot(p,4+2*meet,C,1));q.globalAlpha=1}
new ResizeObserver(()=>{const r=sc.getBoundingClientRect();SW=r.width;SH=r.height;dpr=Math.min(devicePixelRatio||1,2);sc.width=SW*dpr;sc.height=SH*dpr;field(still0?5.7:last)}).observe(sc);
function draw(t){last=t;block(t);if(SW)field(still0?5.7:t)}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
new ResizeObserver(()=>{const r=cv.getBoundingClientRect();W=r.width;H=r.height;dpr=Math.min(devicePixelRatio||1,2);cv.width=W*dpr;cv.height=H*dpr;draw(still?2:last)}).observe(cv);
if(still)return;
let seen=false;new IntersectionObserver(e=>e.forEach(x=>seen=x.isIntersecting)).observe(cv.closest('.hp-what__grid'));
(function step(ms){if(seen&&W)draw(ms/1000);requestAnimationFrame(step)})(0);
})();
