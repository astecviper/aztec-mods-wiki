"""Minecraft-style crafting arrow, based on the native 22 x 15 pixel silhouette."""
# Each horizontal run is aligned to whole source pixels. The single flat fill
# removes the legacy white outline and avoids diagonal anti-aliasing.
RUNS=[(14,1),(14,2),(14,3),(14,4),(14,5),(14,6),(0,21),(0,22),(0,21),(14,6),(14,5),(14,4),(14,3),(14,2),(14,1)]
PATH=''.join(f'M{x} {y}h{width}v1h-{width}z' for y,(x,width) in enumerate(RUNS))
ARROW=f'<svg class="mc-arrow" viewBox="0 0 22 15" role="presentation" aria-hidden="true" shape-rendering="crispEdges"><path fill="#8b8b8b" d="{PATH}"/></svg>'
