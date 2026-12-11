# Setup

You need stable Rust and a GPU. Elevation data comes from swisstopo and is
downloaded on first use.

**A region** (1.9 GB download, a few minutes):

```sh
cargo run --release -p relief-prep -- build --region jungfrau
cargo run --release -p relief-viewer -- --data data/jungfrau
```

That is a 41 km square of the Bernese Oberland. Any square inside
Switzerland works: `build --region glarus --origin-e 2700000 --origin-n 1190000`.

**The whole country** (10 GB download, resumable, a few hours; the build
itself takes two minutes and 6.5 GB of memory):

```sh
cargo run --release -p relief-prep -- country
cargo run --release -p relief-viewer
```

**In the browser**: pack the dataset into static files (520 MB) and start
the demo page at <http://localhost:5173>:

```sh
cargo run --release -p relief-prep -- web
cd web && npm install && npm run dev
```

For a region instead of the country, point it at that dataset:
`relief-prep -- web --data data/jungfrau`.

**Hiking trails** (optional, 0.5 GB download of which 17 MB is kept): adds
the signposted network from swissTLM3D to a dataset, in the viewer's `T`
and the component's layers menu.

```sh
cargo run --release -p relief-prep -- trails --data data/switzerland
```

**No data at all**: `cargo run --release -p relief-viewer -- --cone` renders a synthetic cone. Its
north-west flank should be the bright one.

## Building

Stable Rust on Linux, macOS and Windows. On Windows it also builds with the
`stable-x86_64-pc-windows-gnullvm` toolchain and no Visual Studio:
`.cargo/config.toml` links with Rust's own LLD, and the build scripts of
`relief-render` and `relief-viewer` handle the few system DLLs that
toolchain lacks import libraries for.

The browser build needs the `wasm32-unknown-unknown` target, `wasm-bindgen`
at the version in `Cargo.lock`, and Node; see [web/README.md](../web/README.md).
The generated bindings in `web/src/wasm` are checked in, so the web package
builds without Rust.
