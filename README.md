# NXCraft

NXCraft is a Minecraft Bedrock Edition add-on built around new gameplay content and **The Rift**, a custom dimension with a vanilla-inspired visual style.

## Project structure

- `behavior_packs/nxlcraft_bp/` — gameplay data, custom dimensions, blocks, entities, items, recipes, and scripts.
- `resource_packs/nxlcraft_rp/` — textures, models, animations, sounds, and language files.
- `docs/` — design notes, roadmap, and development guidance.
- `tools/` — small development and validation utilities.

## The Rift

- **Identifier:** `nxcraft:the_rift`
- **Current terrain baseline:** the Bedrock overworld generator with the vanilla plains biome.
- **Planned direction:** rolling hills, plains, mountains, valleys, cliffs, lakes, rivers, forests, caves, and underground resources.
- **Planned biomes:** Rift Plains, Rift Forest, Rift Highlands, and Rift Barrens.

The current generator is an early playable baseline, not the final custom terrain or biome system. See [The Rift design notes](docs/THE_RIFT.md).

## Development

1. Open the repository in your editor.
2. Import both pack folders into a Bedrock development environment.
3. Activate the NXCraft Behavior Pack and Resource Pack in a **test world**.
4. Check the Minecraft content log if a pack or dimension fails to load.
5. Run the repository validator before committing:

   ```bash
   python tools/validate_packs.py
   ```

The GitHub Actions workflow runs the same validation when changes are pushed or a pull request is opened.

## Compatibility

The Behavior Pack currently declares Minecraft Bedrock **1.26.50** as its minimum engine version. Check the manifests before changing the supported version.

## Safety while testing

The Rift is under development. Test dimension travel and world-generation changes in a new world or a disposable copy, not in a valuable Survival world.
