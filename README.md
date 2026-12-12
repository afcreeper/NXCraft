# NXCraft

A Minecraft Bedrock Edition add-on project.

> **Project status:** Initial scaffold. Gameplay features, custom content, and supported Minecraft versions are not yet defined.

## Repository layout

- `behavior_packs/nxlcraft_bp/` — gameplay logic and data (entities, items, blocks, recipes, loot tables, functions, and scripts).
- `resource_packs/nxlcraft_rp/` — textures, models, animations, sounds, and language files.
- `docs/` — project notes and development roadmap.

## Getting started

1. Open the behavior and resource pack folders in your preferred editor.
2. Keep the UUID in the behavior pack manifest unchanged when making updates.
3. When the resource pack is linked to the behavior pack, set its dependency UUID to the behavior pack header UUID.
4. Test changes in a separate Minecraft Bedrock development world before release.

## Current scope

This repository currently contains a clean starter structure only. No gameplay features or Minecraft version compatibility are promised yet.
