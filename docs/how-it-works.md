# How it works

![From swissALTI3D through relief-prep to the renderer and its two hosts](pipeline.svg)

## Data

swissALTI3D is 43,627 Cloud Optimized GeoTIFFs at 2 m. For the country,
`relief-prep` fetches only the 4 m overview inside each file (a range request
per tile, 10 GB instead of 49 GB) and block-averages it to 10 m. From the
heights it derives a generalized pyramid, gradients per level, a landform
orientation field, a lake mask, elevation statistics and an OKLab colour
table.

| | |
| --- | --- |
| Terrain square | 655 km, 10 m cells |
| Finest tiled levels | 5 (10 m to 160 m), 256-texel tiles |
| Tiles with data | 7,021 at 10 m, 9,578 in all |
| Dataset on disk | 3.7 GB |
| Packed for the web | 520 MB |

## Streaming

Each fine level keeps an 8×8-tile window around the camera that wraps
around its texture, so moving costs a row or column of tiles, never a copy.
A level is loaded only once the camera is close enough for its cells to
reach pixel size, and used only where its window is complete; elsewhere the
shader falls back to the next coarser level, so nothing pops. Flights load
for their destination, not for what passes underneath.

![Nested windows around the camera, and a window wrapping around its texture](windows.svg)

## Shading

Heights are sampled from the pyramid rather than baked into the mesh, so mesh
resolution never changes the look. Per frame:

1. A base light fixed to the screen, rotating towards new camera headings
   with a lag and a clamp so it never swims.
2. A local light field around the camera (a 164 km square at 160 m) that
   turns the light a few degrees per landform, keeping both flanks of every
   ridge apart, with hysteresis across frames.
3. Multi-scale exaggerated shading at a scale chosen per pixel from its
   footprint on the ground.
4. Elevation contrast, height fog in closed form, hypsometric tint, lakes.
5. A post pass that turns log depth into halos along depth edges.

## Browser

The same renderer compiled to wasm, drawing with WebGPU. The dataset is
repacked (heights quantized to 5 cm, predicted from neighbours, deflated):
a visitor fetches 2.6 MB up front and 8–15 MB per close-up. Phones skip the
10 m level and use smaller windows; GPUs without `float32-filterable`, which
is most phones, get a shader that filters by hand. Frames are drawn only
when something changed.

## Names

About 1,000 peaks, lakes, glaciers and towns from Wikidata, built by
[tools/labels.mjs](../tools/labels.mjs) and embedded in the renderer. Each
frame, [labels.rs](../crates/render/src/labels.rs) projects them, keeps those
the view is close enough for, drops those the terrain hides (a ray marched
through the CPU-side heights), places the rest by priority without overlaps,
and fades them in and out. The browser draws them as HTML text over the
canvas; the desktop viewer paints them with egui.

## Trails

swissTLM3D, swisstopo's landscape model, classifies every path in the
country the way the signposts do: hiking (yellow), mountain (white-red-white)
and alpine (white-blue-white). `relief-prep trails` pulls the road layer out
of swisstopo's 3.6 GB zip with range requests, keeps the 67,000 km that are
classified, and writes them as tiles on the same grid as the heights, one set
per level, simplified to the level's cells and cut so no segment is longer
than two of them. The whole country is 17 MB.

The renderer drapes them live: each segment is an instanced quad expanded in
screen space into a capsule of constant width, with its ends set on the
height pyramid at the level the mesh uses at that distance, so lines sit on
the surface that is drawn and a ridge hides what lies behind it. Casings go
down before cores, so joints stay clean. Yellow trails come in at about
10 m per pixel, the mountain and alpine ones from 45 m. The tiles follow the
terrain's streaming windows, and a tile is drawn only where no finer tile
covers its ground.
