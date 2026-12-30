/* Strategy hero: technology and audience scan, meet in the overlap as the 7, and mark the opportunity. */
(()=>{
const fig=document.querySelector('.st-hero__art'),img=fig&&fig.querySelector('img');
if(!img||!window.Path2D||!window.IntersectionObserver||!window.ResizeObserver)return;
const cv=document.createElement('canvas'),g=cv.getContext('2d'),C='#00C9DE',I='#F2F0E9',K='#0C121B',TAU=Math.PI*2,SEVEN=new Path2D('M56.8,104.2C47.1,94.5 43.0,89.7 43.0,88.1C43.0,86.9 48.0,76.0 54.0,63.9C60.0,51.9 65.0,41.6 65.0,41.0C65.0,40.4 58.8,40.0 48.3,40.0L31.7,40.0L17.8,26.3C2.8,11.4 1.4,8.8 6.5,5.4C8.6,4.0 12.2,3.9 33.7,4.2L58.5,4.5L63.9,7.5C71.8,11.8 75.9,17.6 78.6,27.8C78.8,28.5 79.5,29.2 80.2,29.4C80.9,29.6 83.4,30.3 85.8,31.0C97.6,34.6 106.2,50.2 102.9,62.2C101.6,67.0 78.7,113.5 76.3,116.2C73.2,119.7 70.9,118.3 56.8,104.2ZM93.0,56.7C93.0,51.4 89.3,45.3 84.3,42.3C81.2,40.5 79.3,40.0 78.4,40.6C77.0,41.6 55.0,84.7 55.0,86.6C55.0,87.2 58.7,91.2 63.2,95.5L71.3,103.4L82.2,81.6C88.9,68.0 93.0,58.7 93.0,56.7ZM68.0,28.3C68.0,25.6 62.5,18.9 58.6,17.1L54.3,14.9L38.4,15.2L22.6,15.5L28.9,22.2L35.3,29.0L51.6,29.0C60.6,29.0 68.0,28.7 68.0,28.3Z');
const ease=v=>{v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)};
const line=(a,b,col,al,w)=>{g.globalAlpha=al;g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()};
const circle=(p,r,fill,st,al=1,sa=al,w=1.5)=>{g.beginPath();g.arc(...p,r,0,TAU);if(fill){g.globalAlpha=al;g.fillStyle=fill;g.fill()}if(st){g.globalAlpha=sa;g.strokeStyle=st;g.lineWidth=w;g.stroke()}};
const R=120,A=[190,216],B=[330,216],M=[260,216],TOP=[260,216-Math.sqrt(R*R-4900)],BOT=[260,216+Math.sqrt(R*R-4900)];
const nodes=(c,o)=>Array.from({length:12},(_,n)=>{const a=-Math.PI/2+n*TAU/12;return[c[0]+Math.cos(a)*R,c[1]+Math.sin(a)*R]}).filter(p=>Math.hypot(p[0]-o[0],p[1]-o[1])>R+6&&[TOP,BOT].every(q=>Math.hypot(p[0]-q[0],p[1]-q[1])>24));
const label=(s,x,y,col,al)=>{g.globalAlpha=al;g.fillStyle=col;g.font='500 15px "IBM Plex Mono",ui-monospace,monospace';g.textAlign='center';g.letterSpacing='2px';g.fillText(s,x,y)};
function draw(u){const k=cv.width/520;g.setTransform(k,0,0,k,0,0);g.clearRect(0,0,520,400);
 const back=ease((u-.93)/.07),gather=ease((u-.42)/.16)*(1-back),scan=1-gather,form=ease((u-.54)/.11)*(1-back),pick=ease((u-.66)/.12)*(1-back);
 circle(A,R,C,C,.07,.55);circle(B,R,I,I,.04,.45);
 [[A,B,C,-1],[B,A,I,1]].forEach(([c,o,col,dir],side)=>{const ns=[...nodes(c,o),TOP,BOT];
  const dots=[0,1].map(k=>{const a=TAU*(u*dir+k/2)+side*1.2+.4,home=[c[0]+dir*14+Math.cos(a)*34,c[1]+Math.sin(a)*58];return[home[0]+(M[0]-home[0])*gather,home[1]+(M[1]-home[1])*gather]});
  dots.forEach(d=>ns.map(p=>[p,Math.hypot(p[0]-d[0],p[1]-d[1])]).sort((a,b)=>a[1]-b[1]).slice(0,3).forEach(([p,l])=>line(d,p,col,.75*scan*ease((150-l)/80),1.4)));
  nodes(c,o).forEach(p=>circle(p,5.5,K,col,1,.9));
  dots.forEach(d=>{if(form<1)circle(d,4.5+2*gather,col===I&&gather<.5?I:C,null,1-form)})});
 if(pick>0)line(M,[M[0],M[1]+(TOP[1]-M[1])*pick],C,1,2.5);
 const lit=ease((pick-.8)/.2);circle(TOP,7,K,I);circle(BOT,7,K,I);if(lit>0)circle(TOP,7,C,C,lit);
 const ping=ease((u-.76)/.15);if(ping>0&&ping<1)circle(TOP,7+14*ping,null,C,1,1-ping);
 if(form>0){g.save();g.translate(...M);g.scale(.4+.6*form,.4+.6*form);circle([0,0],36,K,I,form,.25*form,1);const s=48/115;g.translate(-52*s,-61*s);g.scale(s,s);g.globalAlpha=form;g.fillStyle=C;g.fill(SEVEN,'evenodd');g.restore()}
 label('TECHNOLOGY',128,372,I,.9);label('AUDIENCE',392,372,I,.9);label('THE OPPORTUNITY',260,56,lit>0?C:I,.3+.7*lit);
 if(lit>0)line([260,66],[260,TOP[1]-12],C,.5*lit,1)}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
let u=still?.86:0,start=null,seen=false;
cv.setAttribute('role','img');cv.setAttribute('aria-label',img.alt);
img.replaceWith(cv);
new ResizeObserver(([e])=>{const w=e.contentRect.width;cv.width=Math.round(w*Math.min(devicePixelRatio||1,2));cv.height=Math.round(cv.width*400/520);draw(u)}).observe(cv);
if(document.fonts)document.fonts.load('500 15px "IBM Plex Mono"').then(()=>draw(u));
if(still)return;
new IntersectionObserver(([e])=>{seen=e.isIntersecting}).observe(cv);
(function step(ms){if(seen){if(start===null)start=ms;u=((ms-start)/6000)%1;draw(u)}requestAnimationFrame(step)})(0);
})();
