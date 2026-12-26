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
  const allowMotion=()=>typeof window.matchMedia==='function'&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function showCard(card,visible){
    const wasHidden=card.hidden;
    card.hidden=!visible;
    if(!visible){card.classList?.remove('is-appearing');return;}
    if(wasHidden&&allowMotion()){
      card.classList?.add('is-appearing');
      card.addEventListener('animationend',()=>card.classList?.remove('is-appearing'),{once:true});
    }
  }

  function filter(){
    if(!field)return;
    const terms=normalize(field.value).trim().split(/\s+/).filter(Boolean);
    let shown=0;
    for(const card of cards){
      const query=normalize(card.dataset.search||'');
      const visible=(selected==='all'||selected===card.dataset.group)&&terms.every(term=>query.includes(term));
      showCard(card,visible);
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
  // Registry index: searchable by display name, full registry ID, mod, and type.
  const itemField=document.getElementById('item-search');
  if(itemField){
    const itemCards=[...document.querySelectorAll('[data-item-card]')];
    const kindField=document.getElementById('item-kind');
    const modField=document.getElementById('item-mod');
    const itemCount=document.getElementById('item-count');
    const itemEmpty=document.getElementById('item-empty');
    function filterItems(){
      const terms=normalize(itemField.value).trim().split(/\s+/).filter(Boolean);
      let visible=0;
      for(const card of itemCards){
        const ok=(!kindField||kindField.value==='all'||kindField.value===card.dataset.kind)&&(!modField||modField.value==='all'||modField.value===card.dataset.mod)&&statusOk(card)&&terms.every(t=>normalize(card.dataset.search||'').includes(t));
        showCard(card,ok);if(ok)visible++;
      }
      itemCount.textContent=visible+' of '+itemCards.length+' entries';
      itemEmpty.hidden=visible!==0;
    }
    const statusField=document.getElementById('item-status');function statusOk(card){if(!statusField||statusField.value==='all')return true;const label=(card.querySelector('.item-card-status')||{}).textContent||card.dataset.search||'';if(statusField.value==='legacy')return label.includes('Legacy');if(statusField.value==='upcoming')return label.includes('Upcoming');return label.includes('Published');}itemField.addEventListener('input',filterItems);kindField?.addEventListener('change',filterItems);modField?.addEventListener('change',filterItems);statusField?.addEventListener('change',filterItems);
    document.addEventListener('keydown',e=>{if(e.key==='/'&&!['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName)&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();itemField.focus();}if(e.key==='Escape'&&document.activeElement===itemField){itemField.value='';filterItems();}});
    filterItems();
  }
  for(const img of document.querySelectorAll('.pixel-item')){
    const fail=()=>{img.replaceWith(Object.assign(document.createElement('span'),{className:'item-art-missing',textContent:'?'}));};
    img.addEventListener('error',fail,{once:true});if(img.complete&&img.naturalWidth===0)fail();
  }
  // If a CDN asset becomes unavailable, retain its non-deceptive illustrated fallback.
  for(const img of document.querySelectorAll('.art img')){
    const fail=()=>{img.style.display='none';img.closest('.art')?.classList.add('art-failed');};
    img.addEventListener('error',fail);if(img.complete&&img.naturalWidth===0)fail();
  }
  const sections=[...document.querySelectorAll('article h2[id]')];
  const links=[...document.querySelectorAll('.toc a')];
  if('IntersectionObserver'in window&&sections.length){
    const update=()=>{let current=sections[0].id;for(const s of sections)if(s.getBoundingClientRect().top<=120)current=s.id;for(const a of links){if(a.hash==='#'+current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');}};
    document.addEventListener('scroll',update,{passive:true});update();
  }

  const wikiField=document.getElementById('wiki-search');
  if(wikiField){
    const results=document.getElementById('wiki-search-results');
    const count=document.getElementById('wiki-search-count');
    const prefix=wikiField.closest('main')? '../' : '';
    fetch(prefix+'assets/search-index.json').then(r=>r.json()).then(index=>{
      function run(){
        const terms=normalize(wikiField.value).trim().split(/\s+/).filter(Boolean);
        if(!terms.length){results.innerHTML='';count.textContent='Type to search.';return;}
        const hits=index.filter(item=>terms.every(t=>normalize(item.title+' '+item.text).includes(t))).slice(0,80);
        count.textContent=hits.length+' result'+(hits.length===1?'':'s');
        results.innerHTML=hits.map(item=>'<a href="'+prefix+item.url+'"><strong>'+item.title+'</strong><small>'+item.url+'</small></a>').join('');
      }
      wikiField.addEventListener('input',run);
      document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==wikiField&&!['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName)){e.preventDefault();wikiField.focus();}});
    }).catch(()=>{count.textContent='Search index could not be loaded. Open this preview through a local web server.';});
  }
})();

