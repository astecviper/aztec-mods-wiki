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

  function optionId(selectId,value){return selectId+'-opt-'+value;}
  function enhanceNativeSelect(select){
    if(!select||select.dataset.enhanced==='true')return;
    const wrap=select.closest('.select-filter')||select.parentElement;
    const selectId=select.id;
    if(!selectId||!wrap)return;
    const labelText=(wrap.childNodes[0]&&wrap.childNodes[0].textContent||select.getAttribute('aria-label')||'Filter').trim();
    const labelId=selectId+'-label';
    const buttonId=selectId+'-button';
    const listId=selectId+'-list';
    const selected=select.selectedOptions[0]||select.options[0];
    const holder=document.createElement('div');
    holder.className=wrap.classList.contains('select-filter')?'select-filter':'select-filter';
    const label=document.createElement('span');
    label.className='select-filter-label';
    label.id=labelId;
    label.textContent=labelText.replace(selected?selected.textContent:'','').trim()||labelText;
    const menu=document.createElement('div');
    menu.className='menu-select';
    const input=document.createElement('input');
    input.type='hidden';
    input.id=selectId;
    input.value=select.value;
    const button=document.createElement('button');
    button.type='button';
    button.className='menu-select-button';
    button.id=buttonId;
    button.setAttribute('aria-haspopup','listbox');
    button.setAttribute('aria-expanded','false');
    button.setAttribute('aria-controls',listId);
    button.setAttribute('aria-labelledby',labelId+' '+buttonId+'-value');
    const valueEl=document.createElement('span');
    valueEl.className='menu-select-value';
    valueEl.id=buttonId+'-value';
    valueEl.textContent=selected?selected.textContent:'';
    button.append(valueEl);
    const list=document.createElement('ul');
    list.className='menu-select-list';
    list.id=listId;
    list.setAttribute('role','listbox');
    list.hidden=true;
    list.tabIndex=-1;
    list.setAttribute('aria-labelledby',labelId);
    for(const option of select.options){
      const item=document.createElement('li');
      item.setAttribute('role','option');
      item.id=optionId(selectId,option.value);
      item.dataset.value=option.value;
      item.setAttribute('aria-selected',String(option.value===select.value));
      item.textContent=option.textContent;
      list.append(item);
    }
    menu.append(input,button,list);
    holder.append(label,menu);
    wrap.replaceWith(holder);
    select.dataset.enhanced='true';
  }
  for(const select of document.querySelectorAll('.select-filter select, select#item-status, select#item-mod, select#item-kind'))enhanceNativeSelect(select);

  const menuSelects=[...document.querySelectorAll('.menu-select')];
  let openMenu=null;
  function menuParts(menu){
    return {
      input:menu.querySelector('input[type="hidden"]'),
      button:menu.querySelector('.menu-select-button'),
      list:menu.querySelector('.menu-select-list'),
      valueEl:menu.querySelector('.menu-select-value'),
      options:[...menu.querySelectorAll('[role="option"]')]
    };
  }
  function setActive(menu,option){
    const {list,options}=menuParts(menu);
    for(const item of options)item.classList.toggle('is-active',item===option);
    if(option){
      list.setAttribute('aria-activedescendant',option.id);
      option.scrollIntoView({block:'nearest'});
    }else list.removeAttribute('aria-activedescendant');
  }
  function closeMenu(menu,restoreFocus){
    if(!menu)return;
    const {button,list}=menuParts(menu);
    list.hidden=true;
    button.setAttribute('aria-expanded','false');
    menu.classList.remove('is-open');
    if(openMenu===menu)openMenu=null;
    if(restoreFocus)button.focus();
  }
  function openMenuSelect(menu,prefer){
    if(openMenu&&openMenu!==menu)closeMenu(openMenu,false);
    const {button,list,input,options}=menuParts(menu);
    list.hidden=false;
    button.setAttribute('aria-expanded','true');
    menu.classList.add('is-open');
    openMenu=menu;
    const current=options.find(option=>option.dataset.value===input.value)||options[0];
    setActive(menu,prefer||current);
    list.focus();
  }
  function chooseOption(menu,option){
    if(!option)return;
    const {input,valueEl,options}=menuParts(menu);
    const next=option.dataset.value;
    const changed=input.value!==next;
    input.value=next;
    valueEl.textContent=option.textContent;
    for(const item of options)item.setAttribute('aria-selected',String(item===option));
    closeMenu(menu,true);
    if(changed)input.dispatchEvent(new Event('change',{bubbles:true}));
  }
  function moveActive(menu,delta){
    const {list,options}=menuParts(menu);
    const current=options.find(option=>option.id===list.getAttribute('aria-activedescendant'))||options.find(option=>option.getAttribute('aria-selected')==='true')||options[0];
    const index=Math.max(0,options.indexOf(current));
    const next=options[Math.min(options.length-1,Math.max(0,index+delta))];
    setActive(menu,next);
  }
  for(const menu of menuSelects){
    const {button,list,options,input}=menuParts(menu);
    if(!button||!list||!input)continue;
    const longest=Math.max(0,...options.map(option=>option.textContent.length));
    button.style.minWidth=(longest+4)+'ch';
    button.addEventListener('click',()=>{
      if(openMenu===menu)closeMenu(menu,true);
      else openMenuSelect(menu);
    });
    button.addEventListener('keydown',e=>{
      if(e.key==='ArrowDown'||e.key==='ArrowUp'||e.key==='Enter'||e.key===' '){
        e.preventDefault();
        openMenuSelect(menu);
        if(e.key==='ArrowUp')moveActive(menu,-1);
        if(e.key==='ArrowDown')moveActive(menu,1);
      }
    });
    list.addEventListener('keydown',e=>{
      if(e.key==='Escape'){e.preventDefault();closeMenu(menu,true);return;}
      if(e.key==='Tab'){closeMenu(menu,false);return;}
      if(e.key==='ArrowDown'){e.preventDefault();moveActive(menu,1);return;}
      if(e.key==='ArrowUp'){e.preventDefault();moveActive(menu,-1);return;}
      if(e.key==='Home'){e.preventDefault();setActive(menu,options[0]);return;}
      if(e.key==='End'){e.preventDefault();setActive(menu,options[options.length-1]);return;}
      if(e.key==='Enter'||e.key===' '){
        e.preventDefault();
        const active=options.find(option=>option.id===list.getAttribute('aria-activedescendant'));
        chooseOption(menu,active);
        return;
      }
      if(e.key.length===1&&!e.ctrlKey&&!e.metaKey&&!e.altKey){
        const needle=e.key.toLowerCase();
        const start=options.findIndex(option=>option.id===list.getAttribute('aria-activedescendant'));
        const ordered=options.slice(start+1).concat(options.slice(0,start+1));
        const match=ordered.find(option=>option.textContent.toLowerCase().startsWith(needle));
        if(match){e.preventDefault();setActive(menu,match);}
      }
    });
    list.addEventListener('click',e=>{
      const option=e.target.closest('[role="option"]');
      if(option)chooseOption(menu,option);
    });
    list.addEventListener('mousemove',e=>{
      const option=e.target.closest('[role="option"]');
      if(option)setActive(menu,option);
    });
  }
  document.addEventListener('click',e=>{
    if(openMenu&&!openMenu.contains(e.target))closeMenu(openMenu,false);
  });
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&openMenu){e.preventDefault();closeMenu(openMenu,true);}
  });

  function typingTarget(el){
    if(!el)return false;
    if(['INPUT','TEXTAREA','SELECT'].includes(el.tagName))return true;
    return Boolean(el.closest&&el.closest('.menu-select'));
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
      const isAlias=card=>(((card.querySelector('.item-card-status')||{}).textContent||'').includes('Legacy Alias'));
      const itemTotal=itemCards.filter(card=>!isAlias(card)).length;
      const visibleItems=itemCards.filter(card=>!card.hidden&&!isAlias(card)).length;
      const visibleAliases=itemCards.filter(card=>!card.hidden&&isAlias(card)).length;
      itemCount.textContent=visibleItems+' of '+itemTotal+' items'+(visibleAliases?' · '+visibleAliases+' legacy alias page'+(visibleAliases===1?'':'s'):'');
      itemEmpty.hidden=visible!==0;
    }
    const statusField=document.getElementById('item-status');function statusOk(card){if(!statusField||statusField.value==='all')return true;const label=(card.querySelector('.item-card-status')||{}).textContent||card.dataset.search||'';if(statusField.value==='legacy')return label.includes('Legacy');if(statusField.value==='upcoming')return label.includes('Upcoming');return label.includes('Published');}itemField.addEventListener('input',filterItems);kindField?.addEventListener('change',filterItems);modField?.addEventListener('change',filterItems);statusField?.addEventListener('change',filterItems);
    document.addEventListener('keydown',e=>{if(e.key==='/'&&!typingTarget(document.activeElement)&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();itemField.focus();}if(e.key==='Escape'&&document.activeElement===itemField){itemField.value='';filterItems();}});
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
      document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==wikiField&&!typingTarget(document.activeElement)){e.preventDefault();wikiField.focus();}});
    }).catch(()=>{count.textContent='Search index could not be loaded. Open this preview through a local web server.';});
  }
})();
