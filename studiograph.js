/* Studio model: the doorway block opens into the four teams around the 7; blue is the team, gray is added for scope, white is the client. */
(()=>{
const img=document.querySelector('.st-model__fig img');
if(!img||!window.Path2D||!window.IntersectionObserver||!window.ResizeObserver)return;
const cv=document.createElement('canvas'),g=cv.getContext('2d'),C='#00C9DE',I='#F2F0E9',K='#0C121B',TAU=Math.PI*2,SEVEN=new Path2D('M56.8,104.2C47.1,94.5 43.0,89.7 43.0,88.1C43.0,86.9 48.0,76.0 54.0,63.9C60.0,51.9 65.0,41.6 65.0,41.0C65.0,40.4 58.8,40.0 48.3,40.0L31.7,40.0L17.8,26.3C2.8,11.4 1.4,8.8 6.5,5.4C8.6,4.0 12.2,3.9 33.7,4.2L58.5,4.5L63.9,7.5C71.8,11.8 75.9,17.6 78.6,27.8C78.8,28.5 79.5,29.2 80.2,29.4C80.9,29.6 83.4,30.3 85.8,31.0C97.6,34.6 106.2,50.2 102.9,62.2C101.6,67.0 78.7,113.5 76.3,116.2C73.2,119.7 70.9,118.3 56.8,104.2ZM93.0,56.7C93.0,51.4 89.3,45.3 84.3,42.3C81.2,40.5 79.3,40.0 78.4,40.6C77.0,41.6 55.0,84.7 55.0,86.6C55.0,87.2 58.7,91.2 63.2,95.5L71.3,103.4L82.2,81.6C88.9,68.0 93.0,58.7 93.0,56.7ZM68.0,28.3C68.0,25.6 62.5,18.9 58.6,17.1L54.3,14.9L38.4,15.2L22.6,15.5L28.9,22.2L35.3,29.0L51.6,29.0C60.6,29.0 68.0,28.7 68.0,28.3Z');
const ease=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const M=[240,196],A=14;
const iso=(x,y,z)=>[(x-y)*.866,(x+y)*.5-z];
const groups=[{at:[92,88],name:['CREATIVE','DEVELOPMENT'],col:C,max:3},{at:[388,88],name:['TECHNICAL','DEVELOPMENT'],col:C,max:4},{at:[92,286],name:['PRODUCTION','PARTNERS'],col:C,max:3},{at:[388,286],name:['CLIENT','TEAM'],col:I,max:2}];
/* slots inside a cluster: two to start, more as the scope grows */
const slots=[[-A,0,0],[A,0,0],[-A,0,2*A],[A,0,2*A]];
/* the closed block: each cluster owns one vertical pair */
const block=[[[-A,-A,-A],[-A,-A,A]],[[A,-A,-A],[A,-A,A]],[[-A,A,-A],[-A,A,A]],[[A,A,-A],[A,A,A]]];
function cube(c,col,al){const G=col==='#7C8796';if(al<=0)return;const P=(x,y,z)=>{const p=iso(x*A,y*A,z*A);return[c[0]+p[0],c[1]+p[1]]};
 const face=(v,f)=>{g.beginPath();v.forEach((q,i)=>g[i?'lineTo':'moveTo'](...P(...q)));g.closePath();g.globalAlpha=al;g.fillStyle=f;g.fill();g.globalAlpha=al*.85;g.strokeStyle=col;g.lineWidth=1.4;g.lineJoin='round';g.stroke()};
 face([[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],G?'#3A4351':'#1B2836');face([[1,-1,1],[1,1,1],[1,1,-1],[1,-1,-1]],G?'#2A313C':'#121B25');face([[-1,1,1],[1,1,1],[1,1,-1],[-1,1,-1]],G?'#1C222B':'#0B1118')}
const text=(s,x,y,col,al,size=14)=>{g.globalAlpha=al;g.fillStyle=col;g.font='500 '+size+'px "IBM Plex Mono",ui-monospace,monospace';g.textAlign='center';g.letterSpacing='1.5px';g.fillText(s,x,y)};
function draw(u){const z=cv.width/480;g.setTransform(z,0,0,z,0,0);g.clearRect(0,0,480,420);
 const out=ease((u-.1)/.18)*(1-ease((u-.86)/.12)),link=ease((u-.24)/.12)*(1-ease((u-.82)/.07));
 groups.forEach(q=>{if(link>0){const e=[M[0]+(q.at[0]-M[0])*(.24+.5*link),M[1]+(q.at[1]-M[1])*(.24+.5*link)],s=[M[0]+(q.at[0]-M[0])*.24,M[1]+(q.at[1]-M[1])*.24];g.globalAlpha=.9*link;g.strokeStyle=q.col;g.lineWidth=1.8;g.beginPath();g.moveTo(...s);g.lineTo(...e);g.stroke();g.beginPath();g.arc(...e,3.5,0,TAU);g.fillStyle=q.col;g.fill()}});
 const form=ease((u-.14)/.14)*(1-ease((u-.9)/.08));
 if(form>0){g.save();g.translate(...M);g.scale(.5+.5*form,.5+.5*form);g.beginPath();g.arc(0,0,36,0,TAU);g.globalAlpha=form;g.fillStyle=K;g.fill();g.globalAlpha=.3*form;g.strokeStyle=I;g.lineWidth=1;g.stroke();const s=48/115;g.translate(-52*s,-61*s);g.scale(s,s);g.globalAlpha=form;g.fillStyle=C;g.fill(SEVEN,'evenodd');g.restore()}
 const list=[];
 groups.forEach((q,k)=>{for(let n=0;n<q.max;n++){const extra=n>1,t=extra?ease((u-.44-(n-2)*.09-k*.015)/.09)*(1-ease((u-.77)/.06)):1;
   const b=iso(...(block[k][n]||[0,0,0])),h=iso(...slots[n]),end=[q.at[0]+h[0],q.at[1]+h[1]],start=[M[0]+b[0],M[1]+b[1]];
   const p=extra?[end[0],end[1]-22*(1-t)]:[start[0]+(end[0]-start[0])*out,start[1]+(end[1]-start[1])*out];
   const bd=block[k][n]?block[k][n][0]+block[k][n][1]+block[k][n][2]:0,sd=slots[n][0]+slots[n][2];
   list.push({p,col:extra?'#7C8796':q.col,al:t,d:bd*(1-out)+(k*1000+sd)*out})}});
 list.sort((a,b)=>a.d-b.d).forEach(c=>cube(c.p,c.col,c.al));
 groups.forEach(q=>q.name.forEach((s,i)=>text(s,q.at[0],q.at[1]+54+i*17,q.col===I?I:I,.3+.65*out)));
 const lit=ease((u-.2)/.1)*(1-ease((u-.9)/.08));
 text('EXECUTIVE PRODUCTION',M[0],30,C,.3+.7*lit,13);text('BRIAN SELZER',M[0],48,I,.3+.7*lit,13);if(lit>0){g.globalAlpha=.5*lit;g.strokeStyle=C;g.lineWidth=1;g.beginPath();g.moveTo(M[0],60);g.lineTo(M[0],M[1]-44);g.stroke()}
 text('ASSEMBLED FOR EACH PROJECT, SCALED TO THE SCOPE',240,408,I,.75,11.5)}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
let u=still?.72:0,start=null,seen=false;
cv.setAttribute('role','img');cv.setAttribute('aria-label',img.alt);
cv.style.cssText='display:block;width:100%;height:auto;aspect-ratio:480/420';
img.replaceWith(cv);
new ResizeObserver(([e])=>{const w=e.contentRect.width;cv.width=Math.round(w*Math.min(devicePixelRatio||1,2));cv.height=Math.round(cv.width*420/480);draw(u)}).observe(cv);
if(document.fonts)document.fonts.load('500 14px "IBM Plex Mono"').then(()=>draw(u));
if(still)return;
new IntersectionObserver(([e])=>{seen=e.isIntersecting}).observe(cv);
(function step(ms){if(seen){if(start===null)start=ms;u=((ms-start)/8000)%1;draw(u)}requestAnimationFrame(step)})(0);
})();
