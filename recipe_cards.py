"""Render verified crafting cards using the existing Minecraft-styled item recipe layout."""
import json
from pathlib import Path
from html import escape
from collections import Counter
ROOT=Path(__file__).resolve().parent
DATA=json.loads((ROOT/'recipe-cards.json').read_text(encoding='utf8'))
RECIPES={r['title']:r for r in DATA['recipes']}
BY_ID={r['id']:r for r in DATA['recipes']}
NAMES=DATA['names']
def h(value): return escape(str(value),quote=True)
def icon(item,prefix):
    i=DATA['icons'][item]
    return f'<svg class="pixel-item" viewBox="0 0 128 128" aria-hidden="true" preserveAspectRatio="xMidYMid meet"><image href="{h(prefix+i["src"])}" x="{i["x"]}" y="{i["y"]}" width="{i["width"]}" height="{i["height"]}" preserveAspectRatio="none"/></svg>'
def slot(item,prefix,count=1):
    if not item:return '<span class="mc-slot empty-slot" aria-label="Empty slot"></span>'
    name=h(NAMES[item]); stack=f'<span class="stack-count" aria-hidden="true">{count}</span>' if count>1 else ''
    return f'<span class="mc-slot" role="img" aria-label="{count} × {name}" title="{name}">{icon(item,prefix)}{stack}</span>'
def item_url(r,prefix):
    ns,key=r['id'].split(':')
    return prefix+f'mods/{r["slug"]}/items/{ns}/{key}/'
ARROW='<svg class="mc-arrow" viewBox="0 0 27 18" role="presentation" aria-hidden="true" shape-rendering="crispEdges"><path fill="#757575" d="M0 6h15V0h3v3h3v3h3v3h3v3h-3v3h-3v3h-3v-6H0z"/><path fill="#fff" d="M1 7h15V1h2v3h3v3h3v3h2v1h-3v3h-3v3h-2v-6H1z"/></svg>'
def render(r,prefix,guide=False):
    count=r['count']; title=h(r['title']); arrange='Arrange ingredients in any order' if r.get('type')=='transmute' else 'Shaped crafting'; mc_range=h(r.get('minecraft_range','26.1 to 26.4.1'))
    heading=title if guide else 'Crafting Table'
    eyebrow='Crafting Table' if guide else 'Recipe'
    ingredient_list=''.join(f'<li class="ingredient-row"><span class="ingredient-icon">{icon(item,prefix)}</span><div><strong>{n} × {h(NAMES[item])}</strong></div></li>' for item,n in Counter(filter(None,r['cells'])).items())
    note=f'<p class="recipe-note">{h(r["condition"])}</p>' if r['condition'] else ''
    return f'<section class="mc-recipe"><header><div><p class="eyebrow">{eyebrow}</p><h3>{heading}</h3></div><span class="output-count">Makes {count}</span></header><div class="mc-crafting"><div class="mc-in"><div class="mc-label">Crafting</div><div class="mc-grid">{"".join(slot(x,prefix) for x in r["cells"])}</div></div>{ARROW}<div class="mc-result"><div class="mc-label">Result</div>{slot(r["id"],prefix,count)}</div></div><div class="recipe-info"><h4>Ingredients</h4><ul class="ingredient-list">{ingredient_list}</ul><div class="recipe-output"><strong>Result:</strong> {count} × <a href="{h(item_url(r,prefix))}">{title}</a></div><div class="recipe-meta"><span>{arrange}</span><span>{mc_range} · {h(r["version"])}</span></div>{note}<code class="recipe-id">{h(r["recipe_id"])}</code></div></section>'
def guide_cards(records,prefix='../../'):
    return '<div class="mc-recipes">'+''.join(render(r,prefix,guide=True) for r in records)+'</div>'
