/* Living System sphere: 31 great circles in true 3D. Drag or swipe to spin, click for a ripple. */
(function(){
 var box=document.querySelector('[data-sphere]');if(!box||!window.PointerEvent)return;
 var cv=document.createElement('canvas'),g=cv.getContext&&cv.getContext('2d');if(!g)return;
 /* Fuller's 31 great circles: 6 + 10 + 15, from the vertices, faces and edges of an icosahedron */
 var TAU=Math.PI*2,TILT=14*Math.PI/180,CT=Math.cos(TILT),ST=Math.sin(TILT),R=364;
 function unit(v){var m=Math.hypot(v[0],v[1],v[2]);return [v[0]/m,v[1]/m,v[2]/m];}
 var V=[[0,1,0],[0,-1,0]],h=1/Math.sqrt(5),w=2/Math.sqrt(5);
 for(var i=0;i<5;i++){var a=i*TAU/5,c=a+TAU/10;
  V.push([w*Math.sin(a),h,w*Math.cos(a)],[w*Math.sin(c),-h,w*Math.cos(c)]);}
 function near(p,q){return Math.abs(p[0]*q[0]+p[1]*q[1]+p[2]*q[2]-h)<.01;}
 function sum(l){return unit([0,1,2].map(function(j){return l.reduce(function(t,p){return t+p[j];},0);}));}
 var edges=[],faces=[];
 V.forEach(function(p,i){V.forEach(function(q,j){
  if(j<=i||!near(p,q))return;edges.push(sum([p,q]));
  V.forEach(function(r,n){if(n>j&&near(p,r)&&near(q,r))faces.push(sum([p,q,r]));});
 });});
 function circles(normals){
  var out=[],seen=[];
  normals.forEach(function(n){
   if(seen.some(function(m){return Math.abs(n[0]*m[0]+n[1]*m[1]+n[2]*m[2])>.999;}))return;
   seen.push(n);
   var u=unit(Math.abs(n[1])>.99?[1,0,0]:[n[2],0,-n[0]]),
       v=[n[1]*u[2]-n[2]*u[1],n[2]*u[0]-n[0]*u[2],n[0]*u[1]-n[1]*u[0]],p=[];
   for(var i=0;i<=240;i++){var t=i/240*TAU;p.push([0,1,2].map(function(j){return u[j]*Math.cos(t)+v[j]*Math.sin(t);}));}
   out.push(p);
  });
  return out;
 }
 /* Flower of Life on a sphere: one circle round each of the 12 nodes, three meeting at every face centre */
 function petals(){
  var r=Math.atan(2);                 /* the spacing between nodes, so each circle runs through its neighbours */
  return V.map(function(n){
   var u=unit(Math.abs(n[1])>.99?[1,0,0]:[n[2],0,-n[0]]),
       v=[n[1]*u[2]-n[2]*u[1],n[2]*u[0]-n[0]*u[2],n[0]*u[1]-n[1]*u[0]],p=[];
   for(var i=0;i<=200;i++){var t=i/200*TAU;p.push([0,1,2].map(function(j){return n[j]*Math.cos(r)+Math.sin(r)*(u[j]*Math.cos(t)+v[j]*Math.sin(t));}));}
   return p;
  });
 }
 var LAYERS=[
  {c:petals(),w:1.4,near:'rgba(235,251,255,.85)',far:'rgba(190,235,248,.24)'},
  {c:circles(V),w:2.8,near:'#2ce6f8',far:'rgba(44,230,248,.45)',glow:true}
 ];
 function sphereDraw(g,M,k){
  function turn(q){
   var x=M[0]*q[0]+M[1]*q[1]+M[2]*q[2],y=M[3]*q[0]+M[4]*q[1]+M[5]*q[2],z=M[6]*q[0]+M[7]*q[1]+M[8]*q[2];
   return [499+x*R,500-y*R,z];
  }
  var f=g.createRadialGradient(499,500,270,499,500,R+2);
  f.addColorStop(0,'rgba(0,160,200,0)');f.addColorStop(.97,'rgba(0,200,235,.16)');f.addColorStop(1,'rgba(0,200,235,0)');
  g.fillStyle=f;g.beginPath();g.arc(499,500,R+2,0,TAU);g.fill();
  g.strokeStyle='rgba(80,215,240,.55)';g.lineWidth=1.4*k;g.beginPath();g.arc(499,500,R,0,TAU);g.stroke();
  var view=LAYERS.map(function(l){return l.c.map(function(p){return p.map(turn);});});
  function path(p,front){
   g.beginPath();var on=false;
   for(var i=1;i<p.length;i++){var a=p[i-1],b=p[i];
    if((a[2]+b[2]>=0)===front){if(!on)g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);on=true;}else on=false;}
  }
  g.lineCap=g.lineJoin='round';
  g.setLineDash([.1,8*k]);
  LAYERS.forEach(function(l,n){g.strokeStyle=l.far;g.lineWidth=(l.w+.8)*k;view[n].forEach(function(p){path(p,false);g.stroke();});});
  g.setLineDash([]);
  LAYERS.forEach(function(l,n){view[n].forEach(function(p){
   path(p,true);
   if(l.glow){g.strokeStyle='rgba(0,205,240,.14)';g.lineWidth=10*k;g.stroke();}
   g.strokeStyle=l.near;g.lineWidth=l.w*k;g.stroke();
  });});
  /* the twelve five-fold nodes */
  V.forEach(function(q){var p=turn(q),front=p[2]>=0;
   g.fillStyle=front?'#eefcff':'rgba(150,230,245,.45)';g.beginPath();g.arc(p[0],p[1],(front?5.5:3.5)*k,0,TAU);g.fill();});
 }
 window.BlueSphere={draw:sphereDraw};   /* sculpture.js draws the same globe at its centre */

 var calm=window.matchMedia('(prefers-reduced-motion: reduce)').matches,
     IDLE=calm?0:TAU/70,DRIFT=[IDLE*.22,IDLE,0],
     M=[1,0,0, 0,CT,-ST, 0,ST,CT],spin=DRIFT.slice(),
     ringA=0,size=0,k=1,drag=null,mouse=null,pulses=[],raf=0,last=0,seen=true;

 /* turn the sphere by a rotation vector given in screen space */
 function rotate(x,y,z){
  var t=Math.hypot(x,y,z);if(t<1e-7)return;x/=t;y/=t;z/=t;
  var c=Math.cos(t),s=Math.sin(t),C=1-c,
      A=[c+x*x*C,x*y*C-z*s,x*z*C+y*s, y*x*C+z*s,c+y*y*C,y*z*C-x*s, z*x*C-y*s,z*y*C+x*s,c+z*z*C],N=[];
  for(var r=0;r<3;r++)for(var q=0;q<3;q++)N[r*3+q]=A[r*3]*M[q]+A[r*3+1]*M[3+q]+A[r*3+2]*M[6+q];
  /* keep it a clean rotation over long sessions */
  var a=unit(N.slice(0,3)),d=a[0]*N[3]+a[1]*N[4]+a[2]*N[5],
      b=unit([N[3]-d*a[0],N[4]-d*a[1],N[5]-d*a[2]]);
  M=a.concat(b,[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]);
 }
 function draw(){
  var s=size/1000;g.setTransform(s,0,0,s,0,0);g.clearRect(0,0,1000,1000);
  g.fillStyle='rgba(90,225,240,.85)';
  for(var i=0;i<92;i++){var a=i/92*TAU+ringA;g.beginPath();g.arc(499+413*Math.cos(a),500+413*Math.sin(a),2.5*k,0,TAU);g.fill();}
  sphereDraw(g,M,k);
  if(mouse){
   var f=g.createRadialGradient(mouse.x,mouse.y,0,mouse.x,mouse.y,190);
   f.addColorStop(0,'rgba(255,255,255,.95)');f.addColorStop(.35,'rgba(80,240,255,.8)');f.addColorStop(1,'rgba(80,240,255,0)');
   g.globalCompositeOperation='source-atop';g.fillStyle=f;g.fillRect(0,0,1000,1000);
   g.globalCompositeOperation='source-over';
  }
  pulses.forEach(function(p){
   g.strokeStyle='rgba(150,245,255,'+(1-p.t)+')';g.lineWidth=(1+6*(1-p.t))*k;
   g.beginPath();g.arc(p.x,p.y,15+p.t*230,0,TAU);g.stroke();
  });
 }
 function tick(t){
  raf=requestAnimationFrame(tick);
  var dt=Math.min((t-(last||t))/1000,.05);last=t;
  if(!drag){
   rotate(spin[0]*dt,spin[1]*dt,spin[2]*dt);
   var keep=Math.pow(.45,dt);                        /* coast, then settle to a slow drift */
   spin=spin.map(function(v,i){return DRIFT[i]+(v-DRIFT[i])*keep;});
  }
  /* the halo turns slowly on its own and races when the sphere does */
  if(!calm)ringA+=(.05+(drag?0:Math.hypot(spin[0],spin[1])-Math.hypot(DRIFT[0],DRIFT[1]))*.25+(drag?.6:0))*(spin[1]<0?-1:1)*dt;
  pulses=pulses.filter(function(p){p.t+=dt*1.4;return p.t<1;});
  draw();
 }
 function run(){
  var go=seen&&!document.hidden;
  if(go&&!raf){last=0;raf=requestAnimationFrame(tick);}
  if(!go&&raf){cancelAnimationFrame(raf);raf=0;}
 }
 function resize(){
  var w=box.clientWidth,n=Math.round(w*Math.min(window.devicePixelRatio||1,2));
  if(!n||n===size)return;
  size=cv.width=cv.height=n;k=Math.max(1,460/w);draw();box.classList.add('is-live');
 }
 function at(e){var r=box.getBoundingClientRect();return {x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height};}

 box.addEventListener('pointerdown',function(e){
  if(e.button)return;
  drag={x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,t:e.timeStamp,moved:false};spin=[0,0,0];
  box.setPointerCapture(e.pointerId);
 });
 box.addEventListener('pointermove',function(e){
  var p=at(e);
  if(e.pointerType==='mouse')mouse={x:p.x*1000,y:p.y*1000};
  if(!drag)return;
  var r=box.offsetWidth*.364,dx=(e.clientX-drag.x)/r,dy=(e.clientY-drag.y)/r,dt=Math.max(e.timeStamp-drag.t,8)/1000;
  if(Math.hypot(e.clientX-drag.x0,e.clientY-drag.y0)>5)drag.moved=true;
  if(drag.moved){
   rotate(dy,dx,0);
   var v=[dy/dt,dx/dt,0],m=Math.hypot(v[0],v[1]),cap=Math.min(1,14/(m||1));
   spin=spin.map(function(o,i){return o*.4+v[i]*cap*.6;});
  }
  drag.x=e.clientX;drag.y=e.clientY;drag.t=e.timeStamp;
 });
 function release(e){
  if(!drag)return;var d=drag;drag=null;
  if(e.type==='pointerup'&&!d.moved){
   var p=at(e);pulses.push({x:p.x*1000,y:p.y*1000,t:0});
   spin=calm?[0,0,0]:[(p.y-.5)*9,(p.x-.5)*9,0];
  }else if(calm||e.timeStamp-d.t>90)spin=DRIFT.slice();
 }
 box.addEventListener('pointerup',release);
 box.addEventListener('pointercancel',release);
 box.addEventListener('pointerleave',function(){mouse=null;});

 cv.className='v2-sphere__canvas';cv.setAttribute('aria-hidden','true');box.appendChild(cv);
 resize();window.addEventListener('resize',resize);
 document.addEventListener('visibilitychange',run);
 if(window.IntersectionObserver)new IntersectionObserver(function(e){seen=e[0].isIntersecting;resize();run();}).observe(box);
 run();
})();
