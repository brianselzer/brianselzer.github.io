/* Home doorways. Studio: a block opens to show our globe, then closes. Strategy: a signal runs the lit route. */
(()=>{
const NS='http://www.w3.org/2000/svg',C='#00C9DE',I='#F2F0E9',TAU=Math.PI*2;
const art=document.querySelector('.door--studio .door__art'),strat=document.querySelector('.door:not(.door--studio) .door__art svg');
if(!art||!strat)return;
const cv=document.createElement('canvas'),g=cv.getContext('2d');if(!g||!window.ResizeObserver||!window.IntersectionObserver)return;
cv.style.cssText='display:block;width:100%;height:'+getComputedStyle(art.querySelector('svg')).height;
art.innerHTML='';art.appendChild(cv);
let W=0,H=0,dpr=1,last=0;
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
const el=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);strat.appendChild(e);return e};
const route=strat.querySelector('path[stroke="'+C+'"]'),len=route.getTotalLength();
const tail=el('path',{d:route.getAttribute('d'),stroke:I,'stroke-width':3,fill:'none','stroke-dasharray':`26 ${len+60}`});
const ping=el('circle',{cx:436,cy:55,r:16,stroke:C,'stroke-width':1.5,fill:'none'});
function draw(t){last=t;block(t);const ph=(t%4)/4,run=Math.min(1,ph/.7),a=Math.max(0,(ph-.62)/.38);
 tail.setAttribute('stroke-dashoffset',(26-run*(len+26)).toFixed(1));ping.setAttribute('r',(16+26*a).toFixed(1));ping.setAttribute('stroke-opacity',(a?1-a:0).toFixed(2))}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
new ResizeObserver(()=>{const r=cv.getBoundingClientRect();W=r.width;H=r.height;dpr=Math.min(devicePixelRatio||1,2);cv.width=W*dpr;cv.height=H*dpr;draw(still?2:last)}).observe(cv);
if(still)return;
let seen=false;new IntersectionObserver(e=>e.forEach(x=>seen=x.isIntersecting)).observe(cv.closest('.hp-what__grid'));
(function step(ms){if(seen&&W)draw(ms/1000);requestAnimationFrame(step)})(0);
})();
