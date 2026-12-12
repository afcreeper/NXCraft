# The Rift

The Rift is NXCraft's first custom dimension.

| Property | Current value |
|---|---|
| Identifier | `nxcraft:the_rift` |
| Definition | `behavior_packs/nxlcraft_bp/dimensions/the_rift.json` |
| Minimum declared Bedrock version | 1.26.50 |
| Generator | `overworld` (first-pass baseline) |
| Vertical range | Y = -64 through 319 |
| Default biome | `minecraft:plains` |

## Terrain direction

The Rift should be a land-based dimension with a readable, natural Minecraft silhouette:

- Rolling hills, broad plains, mountains, valleys, and cliffs.
- Lakes and rivers that connect naturally to the surrounding terrain.
- Forests and open areas with room to explore.
- Caves and underground resources.
- Vanilla-style Rift Grass, Dirt, Stone, Gravel, and Sand.

Planned biomes:

1. **Rift Plains** — open grassland and gentle hills.
2. **Rift Forest** — wooded areas with a distinct Rift atmosphere.
3. **Rift Highlands** — elevated terrain, ridges, and cliffs.
4. **Rift Barrens** — sparse, exposed landscapes.

## Current implementation

The dimension currently uses Bedrock's overworld generator and the vanilla plains biome as a first playable terrain baseline. This is intentionally a starting point: it does **not** yet implement the custom Rift biome set, custom block palette, structures, or final terrain distribution.

A custom dimension definition does not automatically create a portal or a return route. Do not treat travel as Survival-ready until a safe arrival platform and reliable way home have been implemented and tested.

## Testing

1. Use a Bedrock version that meets the Behavior Pack's declared minimum.
2. Activate the NXCraft Behavior Pack in a new test world.
3. Confirm that `nxcraft:the_rift` loads and generates land.
4. Inspect the content log if the dimension fails to load.
5. Test world-generation changes in disposable worlds; generator changes do not retrofit already-generated chunks.
