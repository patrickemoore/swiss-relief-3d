# Changelog

Newest first.

## Unreleased
- Licence is now Apache-2.0 (was MIT)
- Clippy pedantic on every crate; ESLint strict-type-checked, Prettier and `noUncheckedIndexedAccess` in the web package
- CI holds files to 100 lines and functions to 20 against a shrink-only baseline, keeps Rust line coverage above a floor, and lints workflows and shell scripts
- README cut to the essentials; the detail moved to docs/
- CI runs on every branch, behind one `All checks` job; adds macOS, a commit-author check and pinned actions
- Dependabot, CODEOWNERS and issue forms
- Disclaimer section in the README and docs/disclaimer.md
- README: region datasets need `--data` for the web build; the cone command is a full `cargo run`

## 2026-11
- Hiking trails from swissTLM3D, draped on the terrain
- README explains Swiss relief, cites prior work and adds diagrams
- Reusable renderer and React component separated from the demos
- First release: Swiss-style shaded relief of the whole country at 10 m, desktop viewer and browser component
