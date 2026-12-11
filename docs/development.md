# Development

## Repository layout

The reusable parts and the demos around them are kept apart.

```
Reusable
  crates/terrain     dataset formats, pyramid, orientation field, lakes, colour table, trails, web packing
  crates/render      renderer, camera, shading parameters, places, labels (desktop and wasm)
  crates/web         relief-render behind a JavaScript API (wasm-bindgen)
  web/src            the React component, published as the `swiss-relief` package
  tools/             builds the gazetteer that relief-render embeds

Tools and demos
  crates/preprocess  relief-prep: swisstopo download, mosaic, build, country, trails, web packing
  crates/viewer      relief-viewer: the desktop window, lab panel, frame dumps, evaluation
  web/demo           the demo page around the component, with its static files
  web/scripts        screenshot and recording scripts for the demo
  presets/           shading presets for the desktop lab
  docs/              detail behind the README, and its images
```

Conventions: rasters are stored south row first; positions are local metres
from the south-west corner of the terrain, z up.

## Checks

CI runs on every push and gates main behind one `All checks` job:

- `cargo fmt --check` and Clippy with `clippy::pedantic`, warnings as errors, on Linux, macOS and Windows, plus the wasm crate. The few lints switched off are listed with their reasons in `Cargo.toml`.
- `cargo test --release`, and line coverage that may not fall below `scripts/coverage_floor.txt`.
- The web package: `tsc` with `noUncheckedIndexedAccess`, ESLint (typescript-eslint strict-type-checked), Prettier and a library build.
- `scripts/check_length.py`: files up to 100 lines and functions up to 20. Code that was already longer is listed in `scripts/length_baseline.txt`; it may shrink, not grow. After shrinking something, refresh the list with `python3 scripts/check_length.py --write`.
- actionlint, shellcheck and shfmt, and a check that every commit is authored by Patrick or a bot with no AI credit.
