# Evaluation

The viewer doubles as a test bench:

```sh
# one frame, no window
cargo run --release -p relief-viewer -- snapshot --view oblique_north --condition D --compare A --out compare.png

# any viewpoint: LV95 east, north, heading, distance, pitch
cargo run --release -p relief-viewer -- snapshot --orbit 2676000,1207000,170,30000,32 --preset presets/showcase.json

# every condition over 12 viewpoints and the recorded flights; writes stills and CSVs
cargo run --release -p relief-viewer -- evaluate --out evaluation
```

| Condition | |
| --- | --- |
| A | realistic sun, shadows and haze |
| B | a 2D Swiss relief draped over the terrain |
| C | this method with a world-fixed light |
| D | this method |
| E | this method with a headlight that follows the camera exactly |

The metrics per condition: lost relief (steep slopes rendered at flat-ground
brightness), vanished ridges (ridgelines whose flanks have the same tone),
flicker along the flights (separated from intended relighting by a
half-second low-pass on tracked terrain points), and GPU time per pass.

A few choices worth knowing about: tone mapping has a soft shoulder rather
than a clamp, because flat ground is already light and a clamp turns every
lit slope the same white; the generalization bias is 1.5; the local light's
sign softness is 4°, since a hard sign shows seams between landforms; and
the viewer opens with the light 60° left of screen-up and 30° above the
image plane rather than 45°/45°, which sits behind your shoulder at low
pitch and lights most slopes frontally. There is no temporal anti-aliasing
yet, and the conditions have been measured but not put in front of people.
