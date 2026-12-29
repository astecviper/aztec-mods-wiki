# Aztec Mods Wiki

A static documentation website for the AztecViper Minecraft mod collection. This repository contains public-facing documentation, assets and the website generator only. It does **not** contain Minecraft mod source code or build artifacts.

## Preview

Run `python3 -m http.server 8000` in this directory and open `http://localhost:8000`.

## Maintain

- Update `catalog.json` for each mod's copy and feature documentation.
- Run `python3 build.py` to regenerate basic static pages. Curated item and guide content includes additional verified details; use the targeted generator below for recipe-card maintenance.
- `recipe-cards.json` records the release-verified Core dimension cards, Void Miner tiers, and wooden bookshelf recipe inputs, output and texture references. Run `python3 update_recipe_cards.py` to refresh only their recipe sections, catalog entries and search records. Run `python3 test_recipe_cards.py` to validate the results.
- Run `python3 normalize_recipe_arrows.py` after generating other static recipe pages to retain the shared native-style arrow.
- Site styles, search and approved artwork live under `assets/`.
- Per-mod URLs are `mods/<slug>/` and player guides are in `guides/`.
- Install and release availability must be checked against the actual corresponding CurseForge file. Change the upcoming/standalone status only after the corresponding publication has been verified.

GitHub Pages can serve the repository root directly. The site does not require a JavaScript build step, a backend, a paid hosting subscription, private API tokens or access to the mod repositories. Image assets are used only for the Aztec portfolio's public documentation.
