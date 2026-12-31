# Upholstery fabric

Hard-wearing woven seat fabric for Blender and Cycles in six colours, with stains, fading and pilling.

This repository has materials only, with no models.

![Six pads in green, navy, burgundy, charcoal, grey and brown woven fabric](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Upholstery fabric.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Green**, **Navy** and **Burgundy woven fabric** | Office, school and waiting-room seats |
| **Charcoal**, **Grey** and **Brown woven fabric** | The same, in quieter colours |

2. Your model needs a UV map called `UVMap`, where 1 unit is 1 metre.

Each object gets different stains and faded places. For wipe-clean covers, use [Coated fabric](https://github.com/StoryUniverseStudio/coated-fabric).

![Close-up of the grey weave](images/close-up.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them.

| Attribute | Shows |
|---|---|
| `wear` | Flatter, paler threads and more pilling |
| `cavity`, `grime` | Dirt in hollows, or spread out |
| `damp` | Wet surfaces |

**To change it,** append the material and change the settings on its **Upholstery fabric** node: yarn colours, flecks, fuzz, pilling, stains and fading.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Where the look comes from

It was made by eye, from general knowledge of this kind of seat fabric. It isn't a copy of any maker's cloth.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

The pads in the pictures are [Seat pad](https://github.com/StoryUniverseStudio/seat-pad).

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
