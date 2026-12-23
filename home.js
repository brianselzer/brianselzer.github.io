(function(){
 if(/[?&]review/.test(location.search))document.documentElement.classList.add('review');
 var t=document.querySelector('.nav__toggle'),m=document.getElementById('menu');
 t.addEventListener('click',function(){var o=m.classList.toggle('is-open');t.setAttribute('aria-expanded',o)});
 m.addEventListener('click',function(e){if(e.target.tagName==='A'){m.classList.remove('is-open');t.setAttribute('aria-expanded',false)}});
 /* Event hooks. Every data-event name maps to one category so reports group by intent, not by button.
    Categories: project_inquiry, executive_inquiry, partnership_inquiry, advisory_inquiry, speaking_request, general_inquiry,
    calendar_booking, newsletter_subscription, portfolio_engagement, contact_start, social_profile, other.
    Real outcomes (qualified inquiries, booked calls, roles discussed) are tracked by hand; clicks only show intent. */
 var CAT=[[/^(contact_hire|leadership_email)/,'executive_inquiry'],[/^contact_rfp/,'partnership_inquiry'],[/^(contact_advisory|contact_pom|advisory_door_info)/,'advisory_inquiry'],[/^(contact_project|applied_storytelling)/,'project_inquiry'],[/^insights_speaking/,'speaking_request'],[/^contact_email/,'general_inquiry'],[/(_book_click|door_call)/,'calendar_booking'],[/^(insights_subscribe|insights_close_subscribe|insights_submit)/,'newsletter_subscription'],[/linkedin/,'social_profile'],[/lets_talk|hero_primary|nav_lets/,'contact_start'],[/^(hero_secondary|work_)/,'portfolio_engagement'],[/^insights_read/,'content_engagement'],[/^(lab_follow|home_lab_enter|lab_journal)/,'lab_follow'],[/^lab_inquiry/,'lab_inquiry'],[/^(lab_card|lab_other|home_lab|about_lab)/,'lab_engagement'],[/^lab_(close|collab)/,'contact_start']];
 function track(n){var c='other';for(var i=0;i<CAT.length;i++){if(CAT[i][0].test(n)){c=CAT[i][1];break}}window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:n,event_category:c,page:location.pathname})}
 document.addEventListener('click',function(e){var a=e.target.closest('[data-event]');if(a&&a.tagName!=='FORM')track(a.dataset.event)});
 document.addEventListener('submit',function(e){var f=e.target.closest('[data-event]');if(f)track(f.dataset.event)});
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||!matchMedia('(pointer:fine)').matches)return;
 var pl=document.querySelectorAll('.c-plane'),hz=document.querySelector('[data-parallax]');
 if(!hz)return;
 hz.addEventListener('pointermove',function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;pl.forEach(function(p){var d=+p.dataset.d;p.style.transform='translate('+(x*d).toFixed(1)+'px,'+(y*d).toFixed(1)+'px)'})});
})();
(function(){
 var f=document.querySelector('.c-dia__fig');if(!f)return;
 var bs=document.querySelectorAll('.c-dia__list button');
 function set(v){f.dataset.active=v||'';bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.layer===v?'true':'false')})}
 bs.forEach(function(b){b.setAttribute('aria-pressed','false');
  b.addEventListener('mouseenter',function(){set(b.dataset.layer)});b.addEventListener('focus',function(){set(b.dataset.layer)});
  b.addEventListener('click',function(){set(f.dataset.active===b.dataset.layer?'':b.dataset.layer)});});
 document.querySelector('.c-dia__list').addEventListener('mouseleave',function(){if(!document.activeElement||!document.activeElement.closest('.c-dia__list'))set('')});
})();

/* Pass 4: menu closes on Escape and on outside click; focus returns to the toggle */
(function(){
 var t=document.querySelector('.nav__toggle'),m=document.getElementById('menu');if(!t||!m)return;
 function close(f){if(!m.classList.contains('is-open'))return;m.classList.remove('is-open');t.setAttribute('aria-expanded','false');if(f)t.focus()}
 document.addEventListener('keydown',function(e){if(e.key==='Escape')close(true)});
 document.addEventListener('click',function(e){if(!e.target.closest('.nav'))close(false)});
 /* active state for in-page anchors on the homepage */
 var path=location.pathname.split('/').pop()||'index.html';
 m.querySelectorAll('a').forEach(function(a){var h=a.getAttribute('href');if(h===path||h==='work.html'&&path==='work')a.setAttribute('aria-current','page')});
})();

/* Pass 5: gentle pointer drift on the hero sphere (fine pointers only, skipped for reduced motion) */
(function(){
 var s=document.querySelector('[data-sphere]');if(!s)return;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches||!matchMedia('(pointer:fine)').matches)return;
 var h=s.closest('.v2-hero');if(!h)return;
 h.addEventListener('pointermove',function(e){var r=h.getBoundingClientRect();s.style.setProperty('--px',(((e.clientX-r.left)/r.width-.5)*14).toFixed(1)+'px')});
 h.addEventListener('pointerleave',function(){s.style.setProperty('--px','0px')});
})();
