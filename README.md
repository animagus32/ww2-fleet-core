# WWII Fleets · Shared Kernel

The browser kernel shared by the WWII fleet and land exhibitions: i18n, the Three.js runtime, model and sea loading, audio and projection helpers, shared sea textures and the modelling method.

**English** | [中文](README.zh-CN.md)

[![Play Now](https://img.shields.io/badge/Open_Live_Site-2ea44f?style=for-the-badge)](https://animagus32.github.io/ww2-fleet-core/) [![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

[![WWII Fleets · Shared Kernel](docs/media/core-collage.webp)](https://animagus32.github.io/ww2-fleet-core/)

This repository holds the browser kernel, shared sea textures, archival index, and project hub for the WWII Fleets & Tank Battle series.

## Highlights

- Zero-build browser architecture: plain HTML, CSS, ES Modules, WebGL 2, and Web Audio
- Shared Three.js + Meshopt + i18n (Chinese/English) runtime across four playable WWII scenes
- Single-file offline HTML bundler (`tools/export_core.py`) packing code, GLB models, textures, and audio
- Rebuildable Blender sources paired with bilingual archival notes

## Repositories in the series

| Repository | Contents | Live site |
| --- | --- | --- |
| [**ww2-fleet-midway**](https://github.com/animagus32/ww2-fleet-midway) | Midway, June 1942: a three-dimensional exhibit of Akagi and Yorktown, carrier aircraft and flight deck operations, plus a replayable single-player fleet duel. | [Live Site](https://animagus32.github.io/ww2-fleet-midway/) |
| [**ww2-fleet-denmark**](https://github.com/animagus32/ww2-fleet-denmark) | The Denmark Strait, 24 May 1941: a model exhibit of Hood, Prince of Wales, Prinz Eugen and Bismarck, plus a battle replay that follows the historical timeline. | [Live Site](https://animagus32.github.io/ww2-fleet-denmark/) |
| [**ww2-fleet-yamato**](https://github.com/animagus32/ww2-fleet-yamato) | Yamato as she was in April 1945: close views of the bridge, forward deck, stern and waterline, a side-by-side comparison with Haruna at the same scale, and a version merged from two source models. | [Live Site](https://animagus32.github.io/ww2-fleet-yamato/) |
| [**ww2-tank-battle**](https://github.com/animagus32/ww2-tank-battle) | Playable 3D WWII tank battle in the browser: 10 tanks across 4 nations (US/DE/SU/IT), 2 switchable Normandy battlefields, real-engine Web Audio synthesis, a 10-tank 3D exhibit, and a 54-second orchard encounter. | [Live Site](https://animagus32.github.io/ww2-tank-battle/) |

## Running locally

Requires Python 3.13, `make` and a modern browser with WebGL 2 and JSON module imports. The front end uses plain HTML, CSS and JavaScript modules, so there is no build step.

```sh
make setup
make run
```

Open <http://127.0.0.1:8023/>. The server only listens on the loopback interface; run `make run PORT=8024` to use another port.

This repository does not provide a large-model decision endpoint; the pages only need the local static server.

## Development and modelling

```sh
make check
```

This runs the Python and Node.js tests and checks the working diff for whitespace problems.

- Page logic, exhibits and replays, the WebGL scenes and the bilingual interface: [lib/](lib/)
- The GLB models, textures, audio and third-party runtime libraries the pages read: [runtime/](runtime/)
- The offline export scripts, the Blender sources and the modelling notes: [tools/](tools/)
- The Node tests for battles, scenes and replays, and the Python service and export checks: [tests/](tests/)

The modelling notes record the archival basis, the reconstruction choices and the rebuild commands. Native Blender projects (`.blend`) are large and are not published with the repository; they can be rebuilt from the sources. Running the pages and exporting the offline exhibits uses the assets under `runtime/`.

## Modelling notes

| Document | English | 中文 |
| --- | --- | --- |
| Scene selection and archival index | [English](海战场景选题.md) | [中文](海战场景选题.zh-CN.md) |
| Naval scene archive notes | [English](tools/blender/ww2-naval-scenes.md) | [中文](tools/blender/ww2-naval-scenes.zh-CN.md) |

## Task skills

Two skills ship with this repository. They are written in Chinese, because they address collaborators and agents working in the project workspace. They record the modelling method and the release pipeline so that a new contributor or an agent can pick up the same procedure.

- [WWII naval modelling](skills/ww2-naval-modeling/SKILL.md) — Create or refine the exterior models of Second World War warships and carrier aircraft: check the period, the subtype and the archival photographs, then deliver a rebuildable asset with a before-and-after comparison from the same camera.
- [WWII fleet release](skills/ww2-fleet-release/SKILL.md) — Publish the five public repositories: the split manifest, the kernel snapshot, the offline exhibits, the Pages site and the Release assets, plus the bilingual documentation rules and the verification gates.

## Sources, credits and licence

The exhibit pages and the matching Blender notes list the photographs, models and reference material they rely on. When reusing third-party assets, follow the licence and attribution of the original work. The original code in this repository is MIT licensed — see [LICENSE](LICENSE); third-party assets keep their own terms.

- The browser runtime licences ship with the library files: [Three.js](runtime/vendor/three.LICENSE) · [meshoptimizer](runtime/vendor/meshoptimizer.LICENSE) · [Yuka](runtime/vendor/yuka.LICENSE)
