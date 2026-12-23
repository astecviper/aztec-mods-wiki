(()=> {
  "use strict";
  // Static pages work without JavaScript. Search only enhances the catalog.
  const field=document.getElementById('mod-search');
  const cards=[...document.querySelectorAll('[data-mod-card]')];
  const buttons=[...document.querySelectorAll('[data-category]')];
  const status=document.getElementById('result-count');
  const empty=document.getElementById('empty-state');
  let selected='all';
  function normalize(s){return s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'');}
  function filter(){
    if(!field)return;
    const terms=normalize(field.value).trim().split(/\s+/).filter(Boolean);
    let shown=0;
    for(const card of cards){
      const query=normalize(card.dataset.search||'');
      const visible=(selected==='all'||selected===card.dataset.group)&&terms.every(term=>query.includes(term));
      card.hidden=!visible;
      if(visible) shown++;
    }
    if(status) status.textContent=shown===cards.length?'All '+shown+' mods':shown+' of '+cards.length+' mods';
    if(empty) empty.hidden=shown!==0;
  }
  for(const button of buttons)button.addEventListener('click',()=>{
    selected=button.dataset.category;
    for(const b of buttons)b.setAttribute('aria-pressed',String(b===button));
    filter();
  });
  if(field){
    field.addEventListener('input',filter);
    document.addEventListener('keydown',e=>{
      if(e.key==='/'&&!['INPUT','TEXTAREA'].includes(document.activeElement.tagName)&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();field.focus();}
      if(e.key==='Escape'&&document.activeElement===field){field.value='';filter();}
    });
    filter();
  }
  // If a CDN asset becomes unavailable, retain its non-deceptive illustrated fallback.
  for(const img of document.querySelectorAll('.art img')){
    const fail=()=>{img.style.display='none';};
    img.addEventListener('error',fail);if(img.complete&&img.naturalWidth===0)fail();
  }
  const sections=[...document.querySelectorAll('article h2[id]')];
  const links=[...document.querySelectorAll('.toc a')];
  if('IntersectionObserver'in window&&sections.length){
    const update=()=>{let current=sections[0].id;for(const s of sections)if(s.getBoundingClientRect().top<=120)current=s.id;for(const a of links){if(a.hash==='#'+current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');}};
    document.addEventListener('scroll',update,{passive:true});update();
  }
})();
