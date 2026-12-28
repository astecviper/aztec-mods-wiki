from pathlib import Path
from html import escape
import json

ROOT=Path(__file__).resolve().parent
MODS=json.loads((ROOT/'catalog.json').read_text(encoding='utf-8'))
MOD_BY_SLUG={m['slug']:m for m in MODS}
GROUPS=['Foundation','Automation','Botanical','Building','Adventure']
GROUP_DESCRIPTIONS={
 'Foundation':'Shared systems and compatibility',
 'Automation':'Machines, storage and resource processing',
 'Botanical':'Plants, pots and botanical artwork',
 'Building':'Vanilla-inspired furnishings and decoration',
 'Adventure':'Magic, exploration and protection'
}
GUIDES=[('getting-started','Getting Started'),('compatibility','Compatibility & Updates'),('troubleshooting','Troubleshooting')]
AUTHOR='https://www.curseforge.com/members/aztecviper/projects'
ART_COLORS={'Foundation':'#9bcab0','Automation':'#d5ac70','Botanical':'#91bd87','Building':'#c0a27e','Adventure':'#ad99c7'}
def h(s):return escape(str(s),quote=True)
def rootpath(prefix,path):return prefix+path
def modlink(prefix,slug):return prefix+'mods/'+slug+'/'
def guidelink(prefix,slug):return prefix+'guides/'+slug+'/'
def cf(m):return 'https://www.curseforge.com/minecraft/mc-mods/'+m['cf']
def external(url,label,cls=''):
    return f'<a href="{h(url)}" class="{h(cls)}" target="_blank" rel="noopener noreferrer">{h(label)} <span aria-hidden="true">↗</span></a>'
def emblem():
    return '''<svg width="42" height="42" viewBox="0 0 42 42" aria-hidden="true"><rect x="1" y="1" width="40" height="40" rx="4" fill="#6a5038" stroke="#b99a67" stroke-width="2"/><path fill="#243c31" d="M6 6h30v30H6z"/><path fill="#b6d4a5" d="M16 10h10v5h5v17h-7v-7h-6v7h-7V15h5zm2 8v3h6v-3z"/><path fill="#d5bd8a" d="M6 6h5v3H9v2H6zm25 0h5v5h-3V9h-2zM6 31h3v2h2v3H6zm27 0h3v5h-5v-3h2z"/></svg>'''
def hero_art():
    # Decorative isometric block-stack, not an in-game screenshot.
    return '''<svg viewBox="0 0 270 232" class="hero-art" role="img" aria-label="Decorative isometric illustration of wooden books and a glowing mineral block" shape-rendering="crispEdges">
      <path fill="#162d24" opacity=".6" d="M19 181l116-55 118 56-116 40z"/>
      <path fill="#543f2f" stroke="#201f1b" stroke-width="3" d="M29 160l103-49 104 49-103 49z"/>
      <path fill="#70543a" stroke="#25231d" stroke-width="3" d="M29 160l104 49v14L29 174z"/>
      <path fill="#3f3227" stroke="#25231d" stroke-width="3" d="M133 209l103-49v14l-103 49z"/>
      <path fill="#7c9a69" stroke="#182c25" stroke-width="3" d="M47 122l83-40 81 39-83 40z"/>
      <path fill="#4c7052" stroke="#182c25" stroke-width="3" d="M47 122l81 39v29l-81-39z"/>
      <path fill="#2f4e3d" stroke="#182c25" stroke-width="3" d="M128 161l83-40v29l-83 40z"/>
      <path fill="#c7be90" d="M52 132l70 33v12l-70-32z"/>
      <path fill="#95a47a" d="M57 138l57 27v2l-57-27zm0 5l57 27v2l-57-27z"/>
      <path fill="#75543a" stroke="#222f26" stroke-width="3" d="M48 97l81-39 78 38-80 39z"/>
      <path fill="#a27d51" stroke="#222f26" stroke-width="3" d="M48 97l79 38v23l-79-38z"/>
      <path fill="#5b4230" stroke="#222f26" stroke-width="3" d="M127 135l80-39v23l-80 39z"/>
      <path fill="#e0c8a0" d="M54 104l68 33v11l-68-33z"/>
      <path fill="#ae9878" d="M59 109l55 27v2l-55-27zm0 5l55 27v2l-55-27z"/>
      <g transform="translate(0 -8)">
      <path fill="#635a51" stroke="#172923" stroke-width="3" d="M88 45l49-24 51 25-51 25z"/>
      <path fill="#484a42" stroke="#172923" stroke-width="3" d="M88 45l49 26v66l-49-25z"/>
      <path fill="#303b33" stroke="#172923" stroke-width="3" d="M137 71l51-25v66l-51 25z"/>
      <path fill="#a4c68a" d="M102 45l34-17 36 18-35 17z"/>
      <path fill="#4a674c" d="M109 45l27-13 27 14-26 13z"/>
      <path fill="#8dddb1" d="M116 45l20-9 20 10-20 9z"/>
      <path fill="#75b893" d="M99 57l10 5v14l-10-5zm19 31l8 4v16l-8-4zm35-8l11-6v16l-11 6zm21 12l6-3v12l-6 3z"/>
      <path fill="#c9edb9" d="M104 60l3 2v5l-3-2zm60 16l5-2v6l-5 2z"/>
      <g fill="#d4b780"><path d="M88 45l49 26v5L88 50z"/><path d="M137 71l51-25v5l-51 25z"/><path d="M88 106l49 25v6l-49-25z"/><path d="M137 131l51-25v6l-51 25z"/></g>
      </g><g fill="#b0ddaf"><path d="M199 28h3v13h-3zm-5 5h13v3h-13z"/><path d="M57 53h3v9h-3zm-3 3h9v3h-9z"/><path d="M221 83h3v7h-3zm-2 2h7v3h-7z"/></g>
      </svg>'''
def icon(kind):
    paths={
      'book':'<path d="M3 5h8a3 3 0 0 1 3 3v14a3 3 0 0 0-3-3H3zM25 5h-8a3 3 0 0 0-3 3v14a3 3 0 0 1 3-3h8z"/><path d="M7 9h4m-4 4h4m6-4h4m-4 4h4"/>',
      'shield':'<path d="M14 3 24 7v8c0 4-4 8-10 11C8 23 4 19 4 15V7z"/><path d="m9 14 3 3 7-7"/>',
      'tools':'<path d="m5 4 5 5-2 5 10 10 5-5-10-10 5-2-5-5"/><path d="m8 14-4 4 5 5 4-4"/>',
      'search':'<circle cx="12" cy="12" r="7"/><path d="m17 17 6 6"/>',
    }
    return f'<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{paths[kind]}</svg>'
def fallback_art(m):
    clr=h(m['color'])
    return f'''<svg class="fallback-art" viewBox="0 0 300 100" aria-hidden="true" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges"><rect width="300" height="100" fill="#3e4e3d"/><path fill="#493826" d="M0 0h300v8H0zm0 92h300v8H0zM0 8h10v84H0zm290 0h10v84h-10z"/><path fill="#9a7950" d="M0 0h12v12H0zM288 0h12v12h-12zM0 88h12v12H0zm288 0h12v12h-12z"/><path fill="#25382e" d="M85 50 150 16l65 34-65 34z"/><path fill="{clr}" d="M125 33l25-13 25 13-25 13z"/><path fill="#b09b67" d="M125 33l25 13v19l-25-13z"/><path fill="#6c654d" d="M150 46l25-13v19l-25 13z"/><path fill="{clr}" d="M150 67l28-14 9 5-37 19-37-19 9-5z"/><g fill="#b6c4a9"><path d="M99 29h4v4h-4zm99 9h4v4h-4z"/></g></svg>'''
def art(m,prefix):
    src=m.get('art')
    if not src: return f'<div class="art">{fallback_art(m)}</div>'
    remote=src.startswith('https://')
    url=src if remote else prefix+src
    reduced=''
    if m.get('still'):reduced=f'<source srcset="{h(prefix+m["still"])}" media="(prefers-reduced-motion: reduce)">'
    return f'<div class="art {"remote-art" if remote else ""}">{fallback_art(m)}<picture>{reduced}<img src="{h(url)}" width="849" height="283" alt="" loading="lazy" decoding="async"></picture></div>'
def nav(prefix,active,is_mobile=False):
    rows=[]
    def link(url,title,key,color=None):
        current=' class="active" aria-current="page"' if active==key else ''
        dot=f'<span class="nav-dot" style="--navdot:{color}" aria-hidden="true"></span>' if color and not is_mobile else ''
        return f'<a href="{h(url)}"{current}>{dot}{h(title)}</a>'
    rows.append('<p class="sidebar-label">Wiki</p>')
    rows.append(link(prefix or './','All Mods','home'))
    for slug,title in GUIDES:rows.append(link(guidelink(prefix,slug),title,slug))
    for group in GROUPS:
        rows.append(f'<p class="sidebar-label">{h(group)}</p>')
        for m in MODS:
            if m['category']==group:rows.append(link(modlink(prefix,m['slug']),m['name'],m['slug'],ART_COLORS[group]))
    return ''.join(rows)
def shell(title,description,prefix,active,main):
    hd=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{h(title)}</title><meta name="description" content="{h(description)}"><meta name="theme-color" content="#27221e"><meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(description)}"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/site.css"><script src="{prefix}assets/site.js" defer></script></head><body>
    <a href="#main" class="skip-link">Skip to content</a>
    <header class="topbar"><a href="{prefix or './'}" class="brand">{emblem()}<span><span class="brand-title">AZTEC WIKI</span><span class="brand-sub">Minecraft Mod Collection</span></span></a><nav class="nav-top" aria-label="Main Navigation"><a href="{prefix or './'}">All Mods</a><a href="{guidelink(prefix,'getting-started')}">Getting Started</a>{external(AUTHOR,'CurseForge','external')}</nav></header>
    <details class="mobile-nav"><summary>Browse the Wiki</summary><nav aria-label="Mobile Navigation">{nav(prefix,active,True)}</nav></details>
    <div class="main-wrap"><aside class="sidebar"><nav aria-label="Documentation Navigation">{nav(prefix,active)}</nav><p class="aside-note">AztecViper's Minecraft collection.<br>Find the files that match your game version and loader.</p></aside><main class="main-content" id="main">'''
    ft=f'''<footer class="footer"><span>Aztec Mods Wiki · Created for players and modpack builders.</span><span>{external(AUTHOR,'AztecViper on CurseForge')} &nbsp; <a href="{guidelink(prefix,'compatibility')}">Compatibility</a></span></footer></main></div></body></html>'''
    return hd+main+ft
def breadcrumb(prefix,last,mid=None):
    content=f'<a href="{prefix or "./"}">Wiki</a><span aria-hidden="true">›</span>'
    if mid:content+=f'<a href="{prefix or "./"}#catalog">{h(mid)}</a><span aria-hidden="true">›</span>'
    return f'<div class="breadcrumb" aria-label="Breadcrumb">{content}<span>{h(last)}</span></div>'
def status(m):
    return '<span class="status-tag upcoming">Upcoming Release</span>' if m['status']=='upcoming' else ('<span class="status-tag">Core 1.1.0 Available</span>' if m['status']=='released' else '<span class="status-tag">Core-based Update Available</span>')
def modcard(m,prefix=''):
    query=' '.join([m['name'],m['summary'],m['category'],m['overview']]+[x['title']+' '+x.get('paragraph','') for x in m['sections']+m.get('next_release',{}).get('sections',[])])
    return f'''<a class="mod-card" href="{modlink(prefix,m['slug'])}" data-mod-card data-group="{h(m['category'])}" data-search="{h(query)}">{art(m,prefix)}<div class="card-body"><div class="card-meta"><span class="category-tag">{h(m['category'])}</span>{status(m)}</div><h3>Aztec's {h(m['name'])}</h3><p>{h(m['summary'])}</p><div class="card-link"><span>Read Documentation</span><span aria-hidden="true">→</span></div></div></a>'''
def homepage():
    tiles=[('getting-started','book','Getting Started','Install and explore your first mod.'),('compatibility','shield','Updating Safely','Versions, Core and world backups.'),('troubleshooting','tools','Need Help?','Common issues and quick checks.')]
    ts=''.join(f'<a class="guide-tile" href="{guidelink("",slug)}">{icon(svg)}<span><strong>{h(title)}</strong><small>{h(desc)}</small></span><span class="tile-arrow" aria-hidden="true">→</span></a>' for slug,svg,title,desc in tiles)
    btns='<button class="filter-btn" type="button" data-category="all" aria-pressed="true">All</button>'+''.join(f'<button class="filter-btn" type="button" data-category="{h(g)}" aria-pressed="false">{h(g)}</button>' for g in GROUPS)
    cards=''.join(modcard(m) for m in MODS)
    return shell('Aztec Mods Wiki: Minecraft Mod Collection','Official documentation for the Aztec Minecraft mod collection. Explore machine automation, botanical collections, building variants and adventure mods.','','home',f'''
    <section class="hero"><div><p class="eyebrow">The Aztec Minecraft Collection</p><h1>Build. Explore.<br><span>Discover More.</span></h1><p>Everything you need to get started with Aztec's Minecraft mods, from compact automation and botanical collections to powerful rings and rare encounters.</p><div class="hero-actions"><a class="btn primary" href="#catalog">Explore All Mods <span class="arrow" aria-hidden="true">↓</span></a><a class="btn outline" href="{guidelink("",'getting-started')}">Start Here <span class="arrow" aria-hidden="true">→</span></a></div></div>{hero_art()}</section>
    <div class="guide-strip" aria-label="Helpful guides">{ts}</div>
    <section id="catalog" aria-labelledby="mods-heading"><div class="section-heading"><h2 id="mods-heading">Explore The Mods</h2><span id="result-count" role="status" aria-live="polite">All {len(MODS)} mods</span></div>
    <div class="filters"><div class="search-wrap">{icon('search')}<input id="mod-search" type="search" placeholder="Search mods, items or features…" aria-label="Search mods, items or features" autocomplete="off"><kbd>/</kbd></div><div class="category-filters" aria-label="Filter by category">{btns}</div></div>
    <div id="mod-cards" class="cards">{cards}</div><div id="empty-state" hidden class="empty"><strong>No matching mods</strong><p>Try a different keyword or choose All categories.</p></div>
    </section><div class="notice portfolio-note"><strong>Portfolio Update:</strong> Core 1.3.0, Sorting System 1.1.3, Botanical Paintings 1.3.2, Decorative Pots 1.3.3, Keepsake Totems 1.0.5, Wild World 1.3.2, Runebands 1.2.3, Upgraded Furnaces 1.0.2, and Void Miner 1.0.1 are public. The five new bridge versions support compatible Core 1.x releases starting at 1.1.0. Core 1.1.0 and 1.2.0 are public; Core 1.3.0 is public for all 21 verified files: Fabric, Forge and NeoForge for Minecraft 26.1 through 26.4.1; Quilt shares Fabric files through 26.3 only. Upgraded Furnaces 1.0.2 accepts Aztec's Core 1.1.0 or later, below 2.0.0. Void Miner 1.0.1 is public and supports shared Refined Carbon fuel with Core 1.2.0. Always match file requirements and back up your world before updating. <a href="{guidelink('', 'compatibility')}">Read the update guide →</a></div>''')
def render_table(t):
    head=''.join(f'<th scope="col">{h(x)}</th>' for x in t['head'])
    rows=''.join('<tr>'+''.join(f'<td>{h(x)}</td>' for x in row)+'</tr>' for row in t['rows'])
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
def recipe(r):
    labels=dict(r['legend'])
    cells=''.join(f'<span class="slot" title="{h(labels.get(c,"Empty"))}" aria-label="{h(labels.get(c,"Empty"))}">{h(c)}</span>' for c in r['cells'])
    legend=''.join(f'<div><b>{h(k)}</b><span>{h(v)}</span></div>' for k,v in r['legend'])
    return f'<div class="recipe"><h3>{h(r["title"])}</h3><div class="recipe-content"><div class="recipe-grid" role="img" aria-label="{h("Crafting grid for "+r["title"])}">{cells}</div><div class="recipe-legend">{legend}</div></div></div>'
def section(s):
    out=f'<section><h2 id="{h(s["id"])}">{h(s["title"])}</h2>'
    if s.get('paragraph'):out+=f'<p>{h(s["paragraph"])}</p>'
    if s.get('table'):out+=render_table(s['table'])
    if s.get('recipes'):out+='<div class="recipe-list">'+''.join(recipe(r) for r in s['recipes'])+'</div>'
    if s.get('bullets'):out+='<ul>'+''.join(f'<li>{h(x)}</li>' for x in s['bullets'])+'</ul>'
    if s.get('links'):
        def section_link(link):
            url=modlink('../../',link['slug'])
            if link.get('item'):
                url+='items/'+link['namespace']+'/'+link['item']+'/'
            if link.get('anchor'):
                url+='#'+link['anchor']
            return f'<li><a href="{h(url)}">{h(link["label"])}</a></li>'
        out+='<ul>'+''.join(section_link(link) for link in s['links'])+'</ul>'
    return out+'</section>'
def modpage(m):
    p='../../'
    current=m['status'] in ('released','core-released')
    avail=('Core 1.1.0, 1.2.0 and 1.3.0 are available on CurseForge. Core 1.2.0 includes Carbon Kilns and Refined Carbon. The five public bridge releases support compatible Core 1.x starting at 1.1.0. Core 1.3.0 is public for all 21 verified files: Fabric, Forge and NeoForge for Minecraft 26.1 through 26.4.1; Quilt shares Fabric files through 26.3 only.' if m['status']=='released' else 'Core-dependent releases are available on CurseForge. Older standalone releases remain separate; check the requirements on the specific file.' if current else 'This project is being prepared for its first public release. The documentation describes the upcoming release and the download may not yet be available.')
    published=m.get('published_release')
    if published:avail=f"Public release {published['version']}. {published['target_scope']} {published['core_requirement']}"
    action=external(cf(m)+('/files' if current else ''),'View on CurseForge','btn') if current else external(cf(m),'View Project When Available','btn')
    steps=''.join(f'<li>{h(x)}</li>' for x in m['start'])
    next_release=m.get('next_release',{})
    release_sections=next_release.get('sections',[])
    version=next_release.get('version','')
    next_notice=(f'<div class="notice"><strong>Release {h(version)} Guide:</strong> This guide includes the full {h(version)} update below. It is undergoing final compatibility validation and is not yet publicly released; check the current file requirements.</div>' if next_release.get('availability')=='under-final-validation' else '')
    if next_release.get('availability')=='rolling-out':
        public_targets=next_release.get('public_targets',[])
        links=', '.join(external(x['url'],f"Minecraft {x['minecraft']} ({'/'.join(x['loaders'])})") for x in public_targets)
        next_notice=f'<div class="notice"><strong>Release {h(version)} Rolling Out:</strong> {links} is public and verified. {h(next_release.get("remaining",""))}</div>'
    sections=''.join(section(s) for s in m['sections']+release_sections)
    related=''.join(f'<a href="{modlink(p,s)}" class="related-card">Aztec’s {h(MOD_BY_SLUG[s]["name"])} <span>{h(MOD_BY_SLUG[s]["category"])} →</span></a>' for s in m['related'])
    contents=[('overview','Overview'),('getting-started','Getting Started')]+[(x['id'],x['title']) for x in m['sections']+release_sections]+[('installation-compatibility','Installation & Compatibility'),('related','Related Mods')]
    toc=''.join(f'<a href="#{h(id)}">{h(title)}</a>' for id,title in contents)
    return shell(f'Aztec’s {m["name"]}: Aztec Wiki',m['summary'],p,m['slug'],f'''
    {breadcrumb(p,m['name'],m['category'])}<div class="article-grid"><article class="article"><header class="article-header"><p class="eyebrow">{h(m['category'])} &nbsp;·&nbsp; Mod Documentation</p><h1>Aztec’s {h(m['name'])}</h1><p class="lead">{h(m['summary'])}</p><div class="article-actions">{action}<a href="{guidelink(p,'compatibility')}" class="btn light">Installation Guide →</a></div>{art(m,p)}</header>
    <div class="notice {'upcoming' if not current else ''}"><strong>{'Release Status:' if current else 'Upcoming Release:'}</strong> {h(avail)}</div>
    {next_notice}<section><h2 id="overview">Overview</h2><p>{h(m['overview'])}</p></section>
    <section><h2 id="getting-started">Getting Started</h2><ol class="steps">{steps}</ol></section>{sections}
    <section><h2 id="installation-compatibility">Installation And Compatibility</h2><p>Use a mod file matching your Minecraft version, mod loader and server/client setup. Earlier standalone files can have different dependencies from the current Core-required releases.</p><p>Before migrating an existing world to the Core-based portfolio, create a backup and update all installed Aztec mods together to a matching release. See our <a href="{guidelink(p,'compatibility')}">compatibility guide</a> for details.</p></section>
    <section><h2 id="related">Related Mods</h2><div class="related-list">{related}</div></section></article><aside class="toc" aria-label="On this page"><h2>On This Page</h2>{toc}</aside></div>''')
def guidepage(slug,title,description,body):
    p='../../'
    return shell(f'{title}: Aztec Wiki',description,p,slug,f'{breadcrumb(p,title)}<article class="guide"><header class="guide-header"><p class="eyebrow">Player Guides</p><h1>{h(title)}</h1><p class="lead">{h(description)}</p></header>{body}</article>')
def make_guides():
    p='../../'
    d={}
    d['getting-started']=guidepage('getting-started','Getting Started','Everything you need to choose, install and start exploring an Aztec mod.',f'''
    <h2>1. Choose Your Mod</h2><p>Browse the <a href="{p}#catalog">mod catalog</a> for the features you want. Each documentation page links to the matching CurseForge project and introduces the first steps in game.</p>
    <h2>2. Find A Compatible File</h2><p>Match Minecraft version and mod loader exactly. Fabric, Forge, NeoForge and Quilt builds are not interchangeable. If you're using a launcher such as CurseForge, use the profile's Minecraft and mod-loader version as your starting point.</p>
    <h2>3. Read Dependencies</h2><p>Look at the selected file’s dependencies before installation. Older standalone versions do not necessarily need Core. Current Core-dependent releases require the correctly matched <a href="{modlink(p,'core')}">Aztec’s Core</a>; additional optional integration mods may unlock features.</p>
    <h2>4. Get In Game</h2><ol class="steps"><li>Back up important worlds and settings before changing an existing modpack.</li><li>With the game closed, place compatible mod files in the correct profile’s mods folder or let your launcher install the required files.</li><li>Start the matching profile and create a disposable test world if you want to learn the mod first.</li><li>Check the selected mod’s wiki page for setup steps, then use the in-game tooltips or a compatible recipe viewer for recipes present in your version.</li></ol>
    <div class="notice"><strong>Next:</strong> If you are upgrading a saved world rather than creating a new one, read <a href="{guidelink(p,'compatibility')}">Compatibility &amp; Updates</a> first.</div>
    ''')
    d['compatibility']=guidepage('compatibility','Compatibility & Updates','Install matching releases and protect your existing worlds before moving to the Core-based collection.',f'''
    <div class="notice"><strong>Core-based update:</strong> Core 1.3.0, Sorting System 1.1.3, Botanical Paintings 1.3.2, Decorative Pots 1.3.3, Keepsake Totems 1.0.5, Wild World 1.3.2, Runebands 1.2.3, Upgraded Furnaces 1.0.2, and Void Miner 1.0.1 are public. The five new bridge versions support compatible Core 1.x releases starting at 1.1.0. Core 1.1.0 and 1.2.0 are public; Core 1.3.0 is public for all 21 verified files: Fabric, Forge and NeoForge for Minecraft 26.1 through 26.4.1; Quilt shares Fabric files through 26.3 only. Earlier pinned versions of Botanical Paintings, Decorative Pots, Keepsake Totems, and Wild World remain restricted to their declared exact Core versions. Upgraded Furnaces 1.0.2 accepts Aztec's Core 1.1.0 or later, below 2.0.0, and its changelog says it supports shared Refined Carbon fuel from Core 1.2.0. Companion mods are optional. Void Miner 1.0.1 is public and supports shared Refined Carbon fuel with Core 1.2.0. Check exact CurseForge files.</div>
    <h2>Minecraft And Mod Loaders</h2><p>Choose the exact build for the game version and installed mod loader. Released Core-dependent versions cover supported 26.x combinations; not every loader has a supported build for every Minecraft version.</p>{render_table({'head':['Loader','Released 26.x Coverage'],'rows':[['Fabric','26.1–26.4.1 supported target releases'],['Forge','26.1–26.4.1 supported target releases'],['NeoForge','26.1–26.4.1 supported target releases'],['Quilt','Supported earlier 26.x releases through 26.3; 26.4 and 26.4.1 are not supported in this release matrix']]})}
    <p>Read the exact version requirements and any extra Fabric API instructions in the individual file's dependencies and changelog. Some Quilt builds require a specifically compatible Fabric API version.</p>
    <h2>Updating An Existing World</h2><ol class="steps"><li>Exit the game or stop the server, and make a backup of the world and configuration.</li><li>Confirm that the matching new Aztec mod files and matching Core file are available.</li><li>Upgrade all installed Aztec mods together. Do not mix the new Core-required set with old standalone mods unless the release explicitly supports the combination.</li><li>Load a copy of the world first. Check inventory contents, machine configurations, and the blocks and entities you use.</li><li>Keep the original backup and old compatible files until you are confident the migration is working.</li></ol>
    <h2>Optional Integrations</h2><p>Features connecting different mods depend on their compatible versions. For example, XP-linked furnaces require the Nexus network from <a href="{modlink(p,'xp-storage')}">XP Storage</a>, and the four Monstera frames require <a href="{modlink(p,'wild-world')}">Wild World</a> in the new conditional registration.</p>
    <h2>When A Mod Provider Is Missing</h2><p>If the upgraded game stops while loading older content because a required provider or migration path is absent, do not force it to continue. Restore the matching required mod or use your pre-update backup and compatible old files.</p>
    ''')
    d['troubleshooting']=guidepage('troubleshooting','Troubleshooting','A short set of practical checks before reporting a problem.',f'''
    <h2>Game Crashes On Startup</h2><ol class="steps"><li>Check every file's Minecraft version and loader. Remove accidental duplicate versions of the same mod from a test copy of the profile.</li><li>Check the selected file's dependencies, especially Core if the file requires it.</li><li>If moving to the new Core-based set, confirm that all installed Aztec mods are compatible with that generation.</li><li>Try a disposable fresh-world copy with only the affected mod and required dependencies. Do not use your main world for experiments.</li></ol>
    <h2>Machines Stop Processing</h2><p>Check input validity, fuel availability, a compatible receiving inventory with free space, upgrade placement, and network filters. Review the relevant mod page for the machine's expected setup.</p>
    <h2>Items Or Plants Are Not Available</h2><p>Check the loaded mods and current Minecraft version. Conditional content may belong to a companion mod, and not all game versions contain every wood type. A recipe viewer such as JEI, when installed and compatible, can help show available recipes.</p>
    <h2>XP Network Will Not Link</h2><p>Verify that XP Storage is installed at a compatible version and that the selected Nexus network exists. For a private network, enter its correct password. Check that the relevant machine is eligible to link.</p>
    <h2>Reporting A Problem</h2><p>Use the affected mod's <a href="{p}#catalog">CurseForge project</a> to find its available issue reporting or comments. Include your Minecraft version, mod loader and version, exact mod versions, a short description of what you expected, and simple reproduction steps. If a crash is involved, include the relevant latest log or crash report after removing sensitive information.</p>
    <div class="notice"><strong>Protect your save:</strong> Always preserve your backup before troubleshooting an existing world. Never repeatedly force a failed migration past a missing-provider warning.</div>
    ''')
    return d

def write(path,text):
    target=ROOT/path
    target.parent.mkdir(exist_ok=True,parents=True)
    target.write_text(text.strip()+'\n',encoding='utf-8')

assert len(MODS)==14 and len(MOD_BY_SLUG)==14
write(Path('index.html'),homepage())
for mod in MODS:write(Path('mods')/mod['slug']/'index.html',modpage(mod))
for slug,page in make_guides().items():write(Path('guides')/slug/'index.html',page)
write(Path('assets/favicon.svg'),emblem().replace('<svg width','<svg xmlns="http://www.w3.org/2000/svg" width',1))
write(Path('404.html'),shell('Page Not Found: Aztec Wiki','Return to the Aztec Mods Wiki.','./','none','<section class="guide"><h1>Page Not Found</h1><p>This page may have moved. <a href="./">Browse the mod catalog</a>.</p></section>'))
write(Path('.nojekyll'),'')
print('Built',len(list(ROOT.glob('**/index.html'))),'pages plus 404')
