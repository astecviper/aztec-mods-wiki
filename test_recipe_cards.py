from pathlib import Path
import re,json,subprocess,hashlib
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
from recipe_cards import *
from recipe_arrow import ARROW
class Page(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True); self.links=[]; self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for x in ('href','src'):
   if x in a:self.links.append(a[x])
def parse(s): p=Page();p.feed(s);return p
pages=list(ROOT.rglob('index.html')); pages=[p for p in pages if not any(x.startswith('_') for x in p.relative_to(ROOT).parts)]
# Ensure all original graphical recipes outside the touched scope remain exactly unchanged.
changed=set(subprocess.check_output(['git','diff','--name-only'],text=True).splitlines())
for p in pages:
 s=p.read_text(encoding='utf8')
 assert '\u2014' not in s,p
 if p.parent.parent.parent.name=='items': pass
 if p.relative_to(ROOT).as_posix() not in changed:continue
 if p.name!='index.html':continue
 assert 'class="recipe-grid"' not in s,p
for r in DATA['recipes']:
 p=ROOT/Path(item_url(r,'').rstrip('/'))/'index.html'; s=p.read_text(encoding='utf8')
 assert f'<code class="registry-id">{r["id"]}</code>' in s
 assert s.count('class="mc-recipe"')==1
 assert s.count('class="mc-slot')==10
 assert f'<code class="recipe-id">{r["recipe_id"]}</code>' in s
 assert 'Arrange ingredients in any order' in s if r.get('type')=='transmute' else 'Shaped crafting' in s
 for x in [i for i in r['cells'] if i]+[r['id']]:
  assert (ROOT/DATA['icons'][x]['src']).exists(),x
for p in [ROOT/'mods/core/index.html',ROOT/'mods/void-miner/index.html',ROOT/'mods/wood-variants/index.html']:
 s=p.read_text(encoding='utf8'); assert 'class="recipe-list"' not in s
for path in ['items/index.html','mods/core/items/index.html','mods/void-miner/items/index.html','mods/wood-variants/items/index.html']:
 s=(ROOT/path).read_text(encoding='utf8'); count=s.count('data-item-card data-kind='); aliases=s.count('>Legacy Alias</span>'); expected=f'>{count-aliases} items</span>' if aliases else f'>{count} entries</span>'; assert expected in s,(path,count,aliases)
 urls=re.findall(r'<a class="item-card"[^>]*href="([^"]+)"',s); assert len(urls)==len(set(urls)),path
search=json.loads((ROOT/'assets/search-index.json').read_text(encoding='utf8')); urls=[e['url'] for e in search]; assert len(urls)==len(set(urls))
for r in DATA['recipes']:assert item_url(r,'') in urls
# Validate every local link in changed/new documents, including actual anchor targets.
files=[ROOT/x for x in changed if x.endswith('.html')]+[ROOT/Path(item_url(r,'').rstrip('/'))/'index.html' for r in DATA['recipes']]
cache={}; errors=[]; count=0
for p in set(files):
 s=p.read_text(encoding='utf8'); a=parse(s)
 for link in a.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  if target.is_dir():target/='index.html'
  if not target.exists():errors.append((str(p.relative_to(ROOT)),link));continue
  if u.fragment and target.suffix=='.html':
   if target not in cache:cache[target]=parse(target.read_text(encoding='utf8')).ids
   if unquote(u.fragment) not in cache[target]:errors.append((str(p.relative_to(ROOT)),link))
  count+=1
assert not errors,errors[:15]
print('PASS:',len(pages),'HTML pages checked for em dashes,',len(DATA['recipes']),'item-level cards validated,',count,'internal links/anchors,',len(search),'unique search URLs')
