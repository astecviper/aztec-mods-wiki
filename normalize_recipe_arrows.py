"""Normalize only crafting-arrow SVGs in tracked static wiki HTML."""
import re, subprocess
from pathlib import Path
from recipe_arrow import ARROW
ROOT=Path(__file__).resolve().parent
LEGACY=re.compile(r'<svg class="mc-arrow"[^>]*>.*?</svg>',re.S)
def normalize():
    pages=0
    changed=0
    paths=subprocess.check_output(['git','ls-files','*.html'],cwd=ROOT,text=True).splitlines()
    for name in paths:
        p=ROOT/name
        original=p.read_bytes()
        text=original.decode('utf8')
        new,n=LEGACY.subn(lambda _:ARROW,text)
        if new!=text:
            p.write_bytes(new.encode('utf8'))
            pages+=1
            changed+=n
    return pages,changed
if __name__=='__main__':
    pages,changed=normalize()
    print(f'Normalized {changed} arrow(s) on {pages} page(s).')
