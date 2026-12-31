# Upholstery fabric: notes for AI agents

Hard-wearing woven seat fabric for Blender and Cycles in six colours, with stains, fading and pilling. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Upholstery fabric.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Green woven fabric', 'Navy woven fabric', 'Burgundy woven fabric', 'Charcoal woven fabric', 'Grey woven fabric', 'Brown woven fabric']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Green woven fabric**, **Navy woven fabric**, **Burgundy woven fabric**, **Charcoal woven fabric**, **Grey woven fabric**, **Brown woven fabric**.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **The threads follow U and V,** 1.3 mm apart, so the weave only shows close up.
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`, `damp`.
- **Each object gets its own marks,** from Object Info's Random value.

## Change it

The script is `upholstery-fabric/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
