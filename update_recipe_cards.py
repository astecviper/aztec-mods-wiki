"""Regenerate the affected recipe sections without touching unrelated curated pages."""
from recipe_cards import *
import re
from html import unescape
def read(p):return p.read_text(encoding='utf8')
def write(p,s):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(s,encoding='utf8')
def div_span(s,start):
    level=0
    for m in re.finditer(r'</?div\b[^>]*>',s[start:]):
        level+=-1 if m.group().startswith('</') else 1
        if level==0:return start,start+m.end()
    raise ValueError('unclosed div')
def change_guide(slug,section,titles):
    p=ROOT/'mods'/slug/'index.html'; s=read(p); a=s.index(f'<h2 id="{section}">'); b=s.index('</section>',a)
    old=s.find('<div class="recipe-list">',a,b)
    new=s.find('<div class="mc-recipes">',a,b)
    if old!=-1 or new!=-1:
        x,y=div_span(s,old if old!=-1 else new)
    else:x=y=b
    s=s[:x]+guide_cards([RECIPES[t] for t in titles])+s[y:]
    write(p,s)
change_guide('core','dimension-upgrades',['Overworld Dimension Upgrade','Nether Upgrade','End Dimension Upgrade'])
change_guide('void-miner','crafting',['Void Miner Core','Void Miner'])
change_guide('void-miner','dimension-workers',['Void Miner II','Void Miner III'])
if 'Oak Bookshelf' in RECIPES: change_guide('wood-variants','bookshelves',['Oak Bookshelf'])
prefix='../../../../../'
new_ids={'aztecs_core:overworld_upgrade','aztecs_core:end_upgrade','aztecs_void_miner:void_miner_2','aztecs_void_miner:void_miner_3'}
descs={
 'aztecs_core:overworld_upgrade':'Selects the Overworld resources for one Void Miner worker. Every active worker requires a dimension card.',
 'aztecs_core:end_upgrade':'Selects End resources for one Void Miner worker, including eligible modded End ores.',
 'aztecs_void_miner:void_miner_2':'Tier II Void Miner runs up to two independent dimension workers simultaneously with two dimension card slots and shared fuel and upgrades.',
 'aztecs_void_miner:void_miner_3':'Tier III Void Miner runs up to three independent dimension workers simultaneously with three dimension card slots and shared fuel and upgrades.'}
for r in DATA['recipes']:
    if r['slug']=='wood-variants':
        new_ids.add(r['id']); descs[r['id']]=f'{r["title"]} is a decorative wooden bookshelf that supplies one enchanting power like a vanilla bookshelf.'
def relative(r):return Path(item_url(r,'').rstrip('/'))/'index.html'
def update_item(r):
    p=ROOT/relative(r); existing=r['id'] not in new_ids
    if existing:
        s=read(p); x=s.index('<div class="mc-recipes">'); a,b=div_span(s,x)
        s=s[:a]+'<div class="mc-recipes">'+render(r,prefix)+'</div>'+s[b:]
        marker='<p class="verified-recipe-release">'
        note=f'{marker}Recipe also verified across all {r["checked_targets"]} exact published release JARs for mod {h(r["version"])}. <a href="{h(r["file"])}" target="_blank" rel="noopener noreferrer">Verified current CurseForge file (26.3 NeoForge)</a>.</p>'
        if marker in s:
            s=re.sub(r'<p class="verified-recipe-release">.*?</p>',lambda m:note,s)
        else:
            x=s.index('</section>',s.index('<h2 id="sources">'))
            s=s[:x]+note+s[x:]
        write(p,s)
        return
    template={'id':'aztecs_wood_variants:acacia_barrel','slug':'wood-variants','title':'Acacia Barrel'} if r['slug']=='wood-variants' else BY_ID['aztecs_core:nether_upgrade' if r['slug']=='core' else 'aztecs_void_miner:void_miner']
    s=read(ROOT/relative(template)); old=template['title']; title=r['title']; desc=descs[r['id']]
    start=s.index('<article class="article item-detail">'); end=s.index('</article>',start)
    first=s[:start]
    first=re.sub(r'<title>.*?</title>',f'<title>{h(title)}: Aztec Wiki</title>',first)
    first=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+h(title)+': Aztec Wiki',first)
    first=first.replace(f'<span>{h(old)}</span></div>',f'<span>{h(title)}</span></div>')
    first=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{h(desc)}">',first)
    first=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{h(desc)}">',first)
    original=ROOT/relative(template)
    t=read(original); header=t[t.index('<article class="article item-detail">'):t.index('</header>',t.index('<article class="article item-detail">'))+len('</header>')]
    header=header.replace(old,title).replace(template['id'],r['id'])
    header=re.sub(r'<p class="lead">.*?</p>',f'<p class="lead">{h(desc)}</p>',header)
    header=re.sub(r'<div class="item-render">.*?</div>',f'<div class="item-render">{icon(r["id"],prefix)}</div>',header,flags=re.S)
    guide_anchor='dimension-upgrades' if r['slug']=='core' else 'bookshelves' if r['slug']=='wood-variants' else 'dimension-workers'
    mc_range=h(r.get('minecraft_range','26.1 to 26.4.1'))
    body=f'<section><h2 id="obtaining">Obtaining</h2><div class="acquisition-card"><h3>Crafting</h3><p>See verified crafting recipe below.</p></div></section><section><h2 id="recipes">Crafting &amp; Recipes</h2><div class="mc-recipes">{render(r,prefix)}</div></section><section><h2 id="mechanics">Mechanics &amp; Usage</h2><p>{h(desc)} <a href="{prefix}mods/{r["slug"]}/#{guide_anchor}">Read the mechanic guide.</a></p></section><section><h2 id="versions">Versions</h2><ul class="version-list"><li><span>{mc_range} · {h(r["version"])}</span><span class="status-tag">Published</span></li></ul></section><section><h2 id="sources">Reference</h2><p>Recipe checked against all {r["checked_targets"]} exact published release JARs. <a href="{h(r["file"])}" target="_blank" rel="noopener noreferrer">Verified CurseForge file (26.3 NeoForge)</a>. Check the matching file for other Minecraft and loader versions.</p></section>'
    write(p,first+header+body+s[end:])
for r in DATA['recipes']:update_item(r)
def catalog_card(r,prefix):
    kind='Upgrade' if r['slug']=='core' else 'Block'; names=' '.join(NAMES[x]+' '+x for x in r['cells'] if x)
    text=f'{r["title"]} {r["id"]} {kind} {descs[r["id"]]} Published Build {r["version"]} {names} {r["recipe_id"]}'
    return f'<a class="item-card" data-item-card data-kind="{kind}" data-mod="{r["slug"]}" data-search="{h(text)}" href="{h(item_url(r,prefix))}"><span class="item-card-icon">{icon(r["id"],prefix)}</span><span class="item-card-text"><strong>{h(r["title"])}</strong><small>{kind}</small><span class="item-card-status ">Published Build</span></span><span class="item-card-arrow" aria-hidden="true">›</span></a>'
for path,slug,p in [(ROOT/'items/index.html',None,'../'),(ROOT/'mods/core/items/index.html','core','../../../'),(ROOT/'mods/void-miner/items/index.html','void-miner','../../../'),(ROOT/'mods/wood-variants/items/index.html','wood-variants','../../../')]:
    s=read(path); start=s.index('<div class="item-cards">')+len('<div class="item-cards">')
    rs=[r for r in DATA['recipes'] if r['id'] in new_ids and (not slug or r['slug']==slug)]
    cards=[]
    for r in rs:
        if item_url(r,p) not in s:cards.append(catalog_card(r,p))
    s=s[:start]+''.join(cards)+s[start:]
    count=s.count('data-item-card data-kind=')
    aliases=s.count('>Legacy Alias</span>')
    label=f'{count-aliases} items' if aliases else f'{count} entries'
    s=re.sub(r'(id="item-count"[^>]*>)[^<]+',lambda m:m.group(1)+label,s)
    write(path,s)
# Regenerate only changed search entries using the same visible HTML content pattern.
search=ROOT/'assets/search-index.json'; index=json.loads(read(search)); by_url={e['url']:e for e in index}
def plain(s):
    return ' '.join(unescape(re.sub(r'<[^>]*>',' ',s)).split())
affected=[ROOT/'mods/core/index.html',ROOT/'mods/void-miner/index.html',ROOT/'mods/wood-variants/index.html',ROOT/'mods/wood-variants/items/index.html',ROOT/'items/index.html',ROOT/'mods/core/items/index.html',ROOT/'mods/void-miner/items/index.html']+[ROOT/relative(r) for r in DATA['recipes']]
for p in affected:
    s=read(p); url=p.relative_to(ROOT).as_posix().removesuffix('index.html')
    title=unescape(re.search(r'<title>(.*?)</title>',s).group(1))
    entry={'title':title,'url':url,'text':plain(s[:s.index('</body>')])}
    if url in by_url:by_url[url].update(entry)
    else:index.append(entry)
write(search,json.dumps(index,ensure_ascii=False,separators=(',',':'))+'\n')
print(f'Regenerated 8 guide cards and {len(DATA["recipes"])} item cards, including {len(new_ids)} new item pages.')
