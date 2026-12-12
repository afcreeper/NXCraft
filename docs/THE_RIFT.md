# The Rift

NXCraft's first custom dimension is **The Rift**.

- Identifier: `nxcraft:the_rift`
- Definition: `behavior_packs/nxlcraft_bp/dimensions/the_rift.json`
- Required Bedrock version: **1.26.50 or later**
- Generator: `void`
- Vertical range: Y = -64 through 319
- Default biome: `minecraft:plains`

## Important

The current dimension is an empty void space. The biome setting does not generate terrain, vegetation, or structures. A safe platform, environment, portal/travel system, and custom terrain generation still need to be implemented.

The JSON definition makes the dimension available to an activated Behavior Pack. It does not automatically add a portal or move players there.

## Testing

1. Use a compatible Bedrock version (1.26.50 or later).
2. Activate the NXCraft Behavior Pack in a test world.
3. Check the content log if the dimension does not load.
4. Do not send Survival players into the dimension until a safe arrival platform and return route are implemented.
