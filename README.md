# Swiss relief, in 3D, in real time

[![CI](https://github.com/patrickemoore/swiss-relief-3d/actions/workflows/ci.yml/badge.svg)](https://github.com/patrickemoore/swiss-relief-3d/actions/workflows/ci.yml)
[![Licence](https://img.shields.io/badge/licence-Apache--2.0-blue)](LICENSE)

A 3D map of Switzerland shaded the way Swiss maps are painted, rendered live
at 10 m resolution. Rust and wgpu on the desktop; WebAssembly and WebGPU in
the browser, as a React component.

![Flying from the whole country to Lake Lucerne and on to the Matterhorn](docs/flight.webp)

<table>
  <tr>
    <td><img src="docs/compare.png" alt="Swiss shading on the left, conventional lighting on the right, over the Aletsch glacier"></td>
    <td><img src="docs/switzerland.png" alt="The whole country from above, with names"></td>
  </tr>
  <tr>
    <td><img src="docs/matterhorn.png" alt="The Matterhorn"></td>
    <td><img src="docs/lauterbrunnen.png" alt="The Lauterbrunnen valley"></td>
  </tr>
</table>

The split image shows the point of the project. On the right, a sun-lit
renderer: burnt-out faces, black shadows, the shape of the glacier basin
lost. On the left, the same terrain shaded by the rules of Swiss relief.

## How it works

![From swissALTI3D through relief-prep to the renderer and its two hosts](docs/pipeline.svg)

`relief-prep` downloads swisstopo's height model and turns it into a
generalized pyramid with gradients, a landform orientation field, lakes and
a colour table. The renderer streams that pyramid around the camera and
shades it per frame. The same code runs in a desktop window and, compiled to
WebAssembly, in the browser.

## What it does

Swiss relief maps are lit from the top left of the *sheet*, a direction
relative to the reader rather than a compass bearing. Here the light is
tied to the screen in the same way, so:

- looking straight down gives the classic map;
- tilting and turning carries the light along, so slopes never go flat or
  fall into silhouette;
- local light adjustments, generalization and haze follow the view as well;
- names from Wikidata and the signposted hiking network from swissTLM3D are
  draped on the terrain.

The background is in [docs/swiss-relief.md](docs/swiss-relief.md).

## Quick start

You need stable Rust and a GPU. A region of the Bernese Oberland (1.9 GB
download, a few minutes):

```sh
cargo run --release -p relief-prep -- build --region jungfrau
cargo run --release -p relief-viewer -- --data data/jungfrau
```

The whole country, the browser build and the trails are in
[docs/setup.md](docs/setup.md); the viewer's controls in
[docs/viewer.md](docs/viewer.md).

## Checking it works

- No data at all: `cargo run --release -p relief-viewer -- --cone` renders a
  synthetic cone. Its north-west flank should be the bright one.
- `cargo test --release` runs the unit tests; CI runs them on Linux, macOS
  and Windows with the checks listed in
  [docs/development.md](docs/development.md).
- `relief-viewer evaluate` renders every lighting condition over 12
  viewpoints and writes the metrics; see [docs/evaluation.md](docs/evaluation.md).

## Data and rules

- Elevation: [swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)
  and trails: [swissTLM3D](https://www.swisstopo.admin.ch/en/landscape-model-swisstlm3d),
  both © swisstopo, open data with attribution. Place names: Wikidata, CC0.
- None of the data is in the repository; it is downloaded on first use.
- The web component shows the swisstopo credit by default. Keep it visible.

## More

- [How it works](docs/how-it-works.md): data, streaming, shading, browser, names, trails
- [Evaluation](docs/evaluation.md) and [prior work](docs/prior-work.md)
- [Development](docs/development.md): layout and checks; [web package](web/README.md)

Code: Apache License 2.0.

## Disclaimer

This is an independent, personal project, not affiliated with or endorsed by
swisstopo or the Wikimedia Foundation. It is provided as is, without warranty,
under the Apache License 2.0. The trails and terrain are for looking at, not
for planning a route or judging whether a mountain is safe. More in
[docs/disclaimer.md](docs/disclaimer.md).
